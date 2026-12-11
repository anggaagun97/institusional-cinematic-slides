"""Read-only PPTX typography/media inventory. Uses the Python standard library."""
import argparse
import hashlib
import json
import posixpath
import re
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

NS = {
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
}


def resolve(part, target):
    if target.startswith('/'):
        return target.lstrip('/')
    return posixpath.normpath(posixpath.join(posixpath.dirname(part), target))


def relationships(z, part):
    name = posixpath.join(posixpath.dirname(part), '_rels', posixpath.basename(part) + '.rels')
    if name not in z.namelist():
        return {}
    return {e.get('Id'): e for e in ET.fromstring(z.read(name))}


def inventory(file):
    with zipfile.ZipFile(file) as z:
        media_hashes = {}
        root = ET.fromstring(z.read('ppt/presentation.xml'))
        rels = relationships(z, 'ppt/presentation.xml')
        slides = []
        for i, sid in enumerate(root.findall('p:sldIdLst/p:sldId', NS), 1):
            rid = sid.get('{' + NS['r'] + '}id')
            part = resolve('ppt/presentation.xml', rels[rid].get('Target'))
            tree = ET.fromstring(z.read(part))
            sr = relationships(z, part)
            fonts = Counter(e.get('typeface') for e in tree.findall('.//a:latin', NS) if e.get('typeface'))
            sizes = sorted({int(e.get('sz')) / 100 for e in tree.iter() if e.tag in {
                '{' + NS['a'] + '}rPr', '{' + NS['a'] + '}defRPr', '{' + NS['a'] + '}endParaRPr'
            } and e.get('sz') is not None})
            images = []
            for pic in tree.findall('.//p:pic', NS):
                blip = pic.find('.//a:blip', NS)
                if blip is None:
                    continue
                image_rid = blip.get('{' + NS['r'] + '}embed')
                rel = sr.get(image_rid)
                if rel is None or rel.get('TargetMode') == 'External':
                    images.append({'external_or_unresolved': True})
                    continue
                image_part = resolve(part, rel.get('Target'))
                if image_part not in media_hashes:
                    media_hashes[image_part] = hashlib.sha256(z.read(image_part)).hexdigest()
                xfrm = pic.find('p:spPr/a:xfrm', NS)
                transform = [] if xfrm is None else [(e.tag.rsplit('}', 1)[-1], dict(e.attrib)) for e in xfrm.iter()]
                src_rect = pic.find('p:blipFill/a:srcRect', NS)
                crop = {side: int(src_rect.get(side, '0')) if src_rect is not None else 0
                        for side in ('l', 't', 'r', 'b')}
                images.append({'sha256': media_hashes[image_part], 'transform': transform, 'crop': crop})
            text_shapes = tree.findall('.//p:sp[p:txBody]', NS)
            slides.append({
                'slide': i, 'part': part, 'native_text_shapes': len(text_shapes),
                'native_tables': len(tree.findall('.//a:tbl', NS)),
                'native_chart_frames': sum(1 for e in tree.iter() if e.tag.endswith('}chart')),
                'font_families_explicit_on_slide': dict(fonts), 'font_sizes_pt_explicit_on_slide': sizes,
                'text': [''.join(e.itertext()) for e in tree.findall('.//p:sp/p:txBody//a:t', NS)],
                'images': images,
            })
        return {'path': str(Path(file).resolve()), 'slide_count': len(slides), 'slides': slides,
                'limits': 'Explicit slide formatting and picture bytes, own transform, and source crop only. Inherited/theme fonts, picture effects, parent group transforms, masters, other slide content, and native application rendering require separate inspection.'}


def parse_slides(value):
    selected = set()
    for token in value.split(','):
        token = token.strip()
        if not re.fullmatch(r'[1-9]\d*(?:-[1-9]\d*)?', token):
            raise ValueError('Use positive slide numbers or ranges, for example 2,5-7.')
        bounds = [int(x) for x in token.split('-')]
        start, end = bounds[0], bounds[-1]
        if end < start:
            raise ValueError('Slide ranges must increase.')
        selected.update(range(start, end + 1))
    return sorted(selected)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('pptx', type=Path)
    ap.add_argument('--compare', type=Path)
    ap.add_argument('--preserve', help='1-based slide numbers/ranges, for example 18-20')
    ap.add_argument('--output', type=Path)
    args = ap.parse_args()
    if bool(args.compare) != bool(args.preserve):
        ap.error('--compare and --preserve must be supplied together.')
    if args.output and args.output.resolve() in {p.resolve() for p in (args.pptx, args.compare) if p}:
        ap.error('The report must not overwrite an input file.')
    report = inventory(args.pptx)
    failed = False
    if args.compare:
        before = inventory(args.compare)
        try:
            indices = parse_slides(args.preserve)
        except ValueError as exc:
            ap.error(str(exc))
        comparisons = []
        for n in indices:
            if n > min(before['slide_count'], report['slide_count']):
                ap.error(f'Slide {n} does not exist in both decks.')
            previous_images = before['slides'][n-1]['images']
            current_images = report['slides'][n-1]['images']
            bytes_and_placement_same = (
                [{k: v for k, v in image.items() if k != 'crop'} for image in previous_images] ==
                [{k: v for k, v in image.items() if k != 'crop'} for image in current_images]
            )
            same = previous_images == current_images
            comparisons.append({'slide': n,
                                'image_bytes_and_placement_same': bytes_and_placement_same,
                                'image_bytes_placement_and_crop_same': same})
            failed |= not same
        report['preserved_media_comparison'] = comparisons
    data = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(data + '\n', encoding='utf-8')
    else:
        print(data)
    print(f"Audited {report['slide_count']} slides; explicit native fonts: " + ', '.join(sorted({f for s in report['slides'] for f in s['font_families_explicit_on_slide']})))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
