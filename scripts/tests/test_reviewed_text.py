"""Portable reviewed-ledger bindings; standard library only, no output writes."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import unicodedata
import unittest
from unittest.mock import patch


SCRIPTS = Path(__file__).resolve().parents[1]
ROOT = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))

from reviewed_text import MODE, canonical_text_bytes, text_digest, verify_reviewed_ledger
from validate_hardware_catalog import Audit


class ReviewedTextTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger_path = ROOT / 'Resources/Research/Claims/legacy_images.json'
        cls.review = json.loads((ROOT / 'Resources/Data/Catalog/image_associations.json').read_bytes())
        cls.raw = cls.ledger_path.read_bytes()
        cls.lf = cls.raw.replace(b'\r\n', b'\n')
        cls.crlf = cls.lf.replace(b'\n', b'\r\n')
        cls.sample = b'{\n  "caption": "one",\n  "image_id": "SAMPLE"\n}\n'
        cls.sample_review = {'ledger_hash_mode': MODE, 'ledger_sha256': hashlib.sha256(cls.sample).hexdigest()}

    def test_actual_lf(self):
        self.assertEqual(verify_reviewed_ledger(self.lf, self.review), self.review['ledger_sha256'])

    def test_actual_crlf(self):
        self.assertEqual(verify_reviewed_ledger(self.crlf, self.review), self.review['ledger_sha256'])

    def test_actual_working_copy(self):
        self.assertEqual(verify_reviewed_ledger(self.raw, self.review), self.review['ledger_sha256'])

    def test_canonicalization_is_idempotent(self):
        self.assertEqual(canonical_text_bytes(canonical_text_bytes(self.crlf)), self.lf)

    def test_raw_binary_identities_remain_distinct(self):
        self.assertNotEqual(hashlib.sha256(self.lf).hexdigest(), hashlib.sha256(self.crlf).hexdigest())

    def test_mixed_lf_and_crlf(self):
        mixed = self.lf.replace(b'\n', b'\r\n', 1)
        self.assertEqual(verify_reviewed_ledger(mixed, self.review), self.review['ledger_sha256'])

    def test_digest_is_explicit_canonical_lf_bytes(self):
        self.assertEqual(text_digest(self.crlf, MODE), hashlib.sha256(self.lf).hexdigest())

    def test_content_and_format_mutations_fail(self):
        mutations = {
            'caption': self.sample.replace(b'one', b'two'),
            'identifier': self.sample.replace(b'SAMPLE', b'OTHER'),
            'indentation': self.sample.replace(b'  ', b' ', 1),
            'trailing whitespace': self.sample + b' ',
            'removed terminal newline': self.sample[:-1],
            'extra newline': self.sample + b'\n',
            'UTF8 BOM': b'\xef\xbb\xbf' + self.sample,
            'JSON serialization': json.dumps(json.loads(self.sample), separators=(',', ':')).encode(),
            'empty replacement': b'',
        }
        for label, raw in mutations.items():
            with self.subTest(mutation=label), self.assertRaises(ValueError):
                verify_reviewed_ledger(raw, self.sample_review)

    def test_only_utf8_lf_or_crlf_bytes(self):
        invalid = {
            'bare CR': self.sample.replace(b'\n', b'\r'),
            'CRCRLF': self.sample.replace(b'\n', b'\r\r\n'),
            'invalid UTF8': self.sample + b'\xff',
            'decoded string': self.sample.decode(),
        }
        for label, raw in invalid.items():
            with self.subTest(input=label), self.assertRaises((TypeError, ValueError)):
                text_digest(raw, MODE)

    def test_explicit_supported_mode_is_required(self):
        invalid = [
            {'ledger_sha256': self.sample_review['ledger_sha256']},
            {'ledger_hash_mode': 'raw-or-lf', 'ledger_sha256': self.sample_review['ledger_sha256']},
            {'ledger_hash_mode': MODE, 'ledger_sha256': 'g' * 64},
        ]
        for review in invalid:
            with self.subTest(review=review), self.assertRaises(ValueError):
                verify_reviewed_ledger(self.sample, review)

    def test_unicode_is_not_normalized(self):
        composed = '{"caption":"é"}\n'.encode()
        decomposed = unicodedata.normalize('NFD', composed.decode()).encode()
        review = {'ledger_hash_mode': MODE, 'ledger_sha256': text_digest(composed, MODE)}
        with self.assertRaises(ValueError):
            verify_reviewed_ledger(decomposed, review)

    def test_verification_does_not_rewrite_input(self):
        before = self.ledger_path.read_bytes()
        verify_reviewed_ledger(before, self.review)
        self.assertEqual(self.ledger_path.read_bytes(), before)

    def test_validator_direct_file_import_without_script_path(self):
        script = (
            "import importlib.util, sys; "
            "spec = importlib.util.spec_from_file_location('validator_under_test', sys.argv[1]); "
            "module = importlib.util.module_from_spec(spec); "
            "spec.loader.exec_module(module); "
            "assert callable(module.verify_reviewed_ledger)"
        )
        result = subprocess.run(
            [sys.executable, '-I', '-B', '-c', script, str(SCRIPTS / 'validate_hardware_catalog.py')],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def run_no_pillow_audit(self, supplied):
        audit = Audit(ROOT, pillow=False)
        ordinary_read = audit.read

        def supplied_read(path):
            if Path(path).resolve() == self.ledger_path.resolve():
                return supplied
            return ordinary_read(path)

        with patch.object(audit, 'read', side_effect=supplied_read):
            report = audit.run()
        self.assertIsNone(audit.pillow)
        return report

    def test_no_pillow_actual_lf_integration(self):
        report = self.run_no_pillow_audit(self.lf)
        self.assertEqual(report['errors'], [])
        self.assertEqual(report['status'], 'passed')
        self.assertEqual(report['source_checks']['reviewed_text_ledger_bindings'], 1)

    def test_no_pillow_actual_crlf_integration(self):
        report = self.run_no_pillow_audit(self.crlf)
        self.assertEqual(report['errors'], [])
        self.assertEqual(report['status'], 'passed')
        self.assertEqual(report['source_checks']['reviewed_text_ledger_bindings'], 1)

    def test_no_pillow_content_mutation_integration(self):
        supplied = self.lf.replace(b'GBASP', b'XBASP', 1)
        self.assertNotEqual(supplied, self.lf)
        report = self.run_no_pillow_audit(supplied)
        self.assertEqual(report['status'], 'failed')
        self.assertTrue(any(error['code'] == 'association_ledger_hash' for error in report['errors']))
        self.assertNotIn('reviewed_text_ledger_bindings', report['source_checks'])


if __name__ == '__main__':
    unittest.main()
