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

    def test_material_receipt_requires_its_own_archive(self):
        path = 'results/material-20261223'
        receipt = program.load(path + '/run_receipt.json')
        program.verify_receipt(receipt, path, historical_material=True)
        for changed in [dict(receipt, campaign='six-20261223'), dict(receipt, code_files=[]),
                        dict(receipt, code_files=receipt['code_files'] * 2)]:
            with self.assertRaises(ValueError):
                program.verify_receipt(changed, path, historical_material=True)
        with self.assertRaises(ValueError):
            program.verify_receipt(receipt, path)
        original = program.sha
        with patch.object(program, 'sha', lambda p: '0' * 64 if p == path + '/reproduce.py.txt' else original(p)):
            with self.assertRaises(ValueError):
                program.verify_receipt(receipt, path, historical_material=True)

    def test_unreviewed_active_wrapper_rejected_by_every_campaign(self):
        original = program.sha
        with patch.object(program, 'sha', lambda p: '0' * 64 if p == 'scripts/reproduce.py' else original(p)):
            for check in (program.check_current_wrapper, program.verify_collective, program.verify_six,
                          program.verify_material):
                with self.subTest(check=check.__name__), self.assertRaises(ValueError):
                    check()
