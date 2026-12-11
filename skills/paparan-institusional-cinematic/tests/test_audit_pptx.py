"""Regression tests for the XML inventory, not a PowerPoint renderer."""
import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'audit_pptx.py'
spec = importlib.util.spec_from_file_location('audit_pptx', SCRIPT)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def write_fixture(path, crop=None, image=b'fixture image bytes', x=0):
    """Two slide XML parts referencing one media part; only inventory fields."""
    ns = audit.NS
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr('ppt/presentation.xml', f'<p:presentation xmlns:p="{ns["p"]}" xmlns:r="{ns["r"]}"><p:sldIdLst><p:sldId id="256" r:id="rId1"/><p:sldId id="257" r:id="rId2"/></p:sldIdLst></p:presentation>')
        z.writestr('ppt/_rels/presentation.xml.rels', '<Relationships><Relationship Id="rId1" Target="slides/slide1.xml"/><Relationship Id="rId2" Target="slides/slide2.xml"/></Relationships>')
        for i in (1, 2):
            crop_xml = '' if crop is None or i == 2 else '<a:srcRect ' + ' '.join(f'{k}="{v}"' for k, v in crop.items()) + '/>'
            z.writestr(f'ppt/slides/slide{i}.xml', f'<p:sld xmlns:p="{ns["p"]}" xmlns:a="{ns["a"]}" xmlns:r="{ns["r"]}"><p:cSld><p:spTree><p:pic><p:blipFill><a:blip r:embed="rId1"/>{crop_xml}</p:blipFill><p:spPr><a:xfrm><a:off x="{x}" y="0"/><a:ext cx="100" cy="100"/></a:xfrm></p:spPr></p:pic></p:spTree></p:cSld></p:sld>')
            z.writestr(f'ppt/slides/_rels/slide{i}.xml.rels', '<Relationships><Relationship Id="rId1" Target="../media/image1.png"/></Relationships>')
        z.writestr('ppt/media/image1.png', image)


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.original = self.root / 'original.pptx'
        self.changed = self.root / 'changed.pptx'
        write_fixture(self.original)

    def compare(self):
        output = self.root / 'report.json'
        args = ['audit_pptx.py', str(self.changed), '--compare', str(self.original), '--preserve', '1-2', '--output', str(output)]
        with mock.patch.object(sys, 'argv', args), contextlib.redirect_stdout(io.StringIO()):
            code = audit.main()
        return code, json.loads(output.read_text(encoding='utf-8'))['preserved_media_comparison'][0]

    def test_shared_media_is_read_once_and_cache_is_per_inventory(self):
        reads = []
        original_read = zipfile.ZipFile.read

        def counted(z, name, *args, **kwargs):
            if str(name).startswith('ppt/media/'):
                reads.append(str(name))
            return original_read(z, name, *args, **kwargs)

        with mock.patch.object(zipfile.ZipFile, 'read', counted):
            a = audit.inventory(self.original)
            write_fixture(self.changed, image=b'different bytes')
            b = audit.inventory(self.changed)
        self.assertEqual(reads, ['ppt/media/image1.png', 'ppt/media/image1.png'])
        self.assertEqual(a['slides'][0]['images'][0]['sha256'], a['slides'][1]['images'][0]['sha256'])
        self.assertNotEqual(a['slides'][0]['images'][0]['sha256'], b['slides'][0]['images'][0]['sha256'])

    def test_unchanged_and_explicit_zero_crop_pass(self):
        for crop in (None, {'l': 0, 't': 0, 'r': 0, 'b': 0}):
            with self.subTest(crop=crop):
                write_fixture(self.changed, crop=crop)
                code, row = self.compare()
                self.assertEqual(code, 0)
                self.assertTrue(row['image_bytes_placement_and_crop_same'])

    def test_crop_change_fails_without_claiming_bytes_or_position_changed(self):
        for side in ('l', 't', 'r', 'b'):
            with self.subTest(side=side):
                write_fixture(self.changed, crop={side: 20000})
                code, row = self.compare()
                self.assertEqual(code, 1)
                self.assertTrue(row['image_bytes_and_placement_same'])
                self.assertFalse(row['image_bytes_placement_and_crop_same'])

    def test_changed_bytes_or_placement_fail(self):
        for kwargs in ({'image': b'changed image'}, {'x': 25}):
            with self.subTest(kwargs=kwargs):
                write_fixture(self.changed, **kwargs)
                code, row = self.compare()
                self.assertEqual(code, 1)
                self.assertFalse(row['image_bytes_and_placement_same'])
                self.assertFalse(row['image_bytes_placement_and_crop_same'])

    def test_range_parser(self):
        self.assertEqual(audit.parse_slides('2,5-7,6'), [2, 5, 6, 7])
        for value in ('0', '-1', '3-1', 'abc'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                audit.parse_slides(value)

    def test_output_cannot_overwrite_input(self):
        previous = self.original.read_bytes()
        with mock.patch.object(sys, 'argv', ['audit_pptx.py', str(self.original), '--output', str(self.original)]), contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exc:
            audit.main()
        self.assertEqual(exc.exception.code, 2)
        self.assertEqual(self.original.read_bytes(), previous)


if __name__ == '__main__':
    unittest.main()
