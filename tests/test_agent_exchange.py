"""Portable, inert entry points and publication checks."""
import copy
import hashlib
import unittest
from unittest.mock import patch
from scripts import validate_program as v
from tools import agent_tasks as a


class ExchangeTests(unittest.TestCase):
    def test_six_tasks_and_no_divergent_references(self):
        index = a.load_index()
        ids = a.validate(index)
        self.assertEqual(len(ids),6)
        guide = (a.ROOT/'docs/JOIN_RESEARCH.md').read_text(encoding='utf-8')
        for key in ids:
            self.assertIn(key,guide)

    def test_deny_task_drift(self):
        for field, new in [('input','../outside'),('input_url','https://example.org'),
                           ('input_sha256','0'*64),('reference_sha256','0'*64),
                           ('rejection',''),('owner_issue',7),('issue_url','unversioned')]:
            index = a.load_index()
            index['tasks'][0][field] = new
            with self.subTest(field=field), self.assertRaises(ValueError):
                a.validate(index)
        index = a.load_index()
        index['tasks'].append(copy.deepcopy(index['tasks'][0]))
        with self.assertRaises(ValueError):
            a.validate(index)

    def test_published_results_and_negative_outcome(self):
        self.assertEqual(v.verify_shell_studies(),({'shell':5,'slice':10,'cavity':6},6))

    def test_do_not_silently_change_evidence(self):
        real = v.load
        for suffix, edits in [('cavity.json', {'physical_ftl_demonstrated':True}),
                              ('SWG-F-0013.json', {'result_status':'positive'}),
                              ('shell.json', {'controls':{}}),
                              ('shell-slice-20261222/attempts.json', {'attempts':[]})]:
            def modified(path):
                record = real(path)
                if path.endswith(suffix):
                    record.update(edits)
                return record
            with self.subTest(path=suffix), patch.object(v,'load',side_effect=modified), self.assertRaises(ValueError):
                v.verify_shell_studies()

    def test_changed_wrapper_or_output_rejected(self):
        real = v.sha
        for path in ('results/shell-slice-20261222/reproduce.py.txt','results/shell-slice-20261222/slice.json',
                     'results/vehicle-v2-execution-20261213/attempts.json'):
            def changed(p):
                return hashlib.sha256(b'changed').hexdigest() if p==path else real(p)
            with self.subTest(path=path), patch.object(v,'sha',side_effect=changed), self.assertRaises(ValueError):
                v.verify_shell_studies()
