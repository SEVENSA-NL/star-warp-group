import unittest
from unittest.mock import patch

from scripts import validate_program as program


class ReceiptSources(unittest.TestCase):
    def test_published_sources(self):
        program.check_receipt_sources(program.load('results/integration_run_receipt.json'))

    def test_changed_evidence_rejected(self):
        receipt = program.load('results/integration_run_receipt.json')
        original = program.sha
        for path in ['results/integration_run_receipt.json', 'scripts/reproduce.py',
                     'reviews/initial-wrapper.txt'] + [f['path'] for f in receipt['code_files']]:
            with self.subTest(path=path), patch.object(
                    program, 'sha', lambda p: '0' * 64 if p == path else original(p)):
                with self.assertRaises(ValueError):
                    program.check_receipt_sources(receipt)
