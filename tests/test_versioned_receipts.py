"""Historical provenance stays exact while a new wrapper evolves."""
import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

PATH=Path(__file__).resolve().parents[1]/'scripts/validate_program.py'
spec=importlib.util.spec_from_file_location('programme_receipts',PATH)
v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
OLD='23c6ff7ed7093d96da31651561a9471f7c3ea6bb3899e5806fc333ac877e17a8'

def receipt(digest):
    return {'status':'succeeded','exit_code':0,'code_files':[{'path':'scripts/reproduce.py','sha256':digest}],
            'suites':[{'status':'succeeded','output':'run-output/old/result.json','output_sha256':'output-hash'}]}

class VersionedReceiptTests(unittest.TestCase):
    def test_old_wrapper_is_verified_against_explicit_preserved_bytes(self):
        values={'results/initial-20261212/reproduce.py.txt':OLD,'results/result.json':'output-hash'}
        with patch.object(v,'sha',side_effect=values.__getitem__):v.verify_receipt(receipt(OLD),'results',True)

    def test_changed_historical_bytes_or_identity_rejected(self):
        with patch.object(v,'sha',return_value='tampered'):
            with self.assertRaises(ValueError):v.verify_receipt(receipt(OLD),'results',True)
        with patch.object(v,'sha',return_value='tampered'):
            with self.assertRaises(ValueError):v.verify_receipt(receipt('different-authorized-looking-hash'),'results',True)

    def test_new_wrapper_does_not_inherit_historical_exception(self):
        values={'scripts/reproduce.py':'new-source','results/new/result.json':'output-hash'}
        with patch.object(v,'sha',side_effect=values.__getitem__):
            v.verify_receipt(receipt('new-source'),'results/new')
            with self.assertRaises(ValueError):v.verify_receipt(receipt(OLD),'results/new')

    def test_output_hash_still_required(self):
        with patch.object(v,'sha',side_effect=lambda p:OLD if p.endswith('.txt') else 'wrong-output'):
            with self.assertRaises(ValueError):v.verify_receipt(receipt(OLD),'results',True)

if __name__=='__main__':unittest.main()
