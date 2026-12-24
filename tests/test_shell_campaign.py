"""Contract tests use temporary dummy children, never a scientific retry."""
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import reproduce as runner, validate_program as guard


class ShellCampaign(unittest.TestCase):
    name = runner.SHELL_CAMPAIGN
    folder = 'shell_slice'
    registration = runner.SHELL_REGISTRATION
    cap = 30

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        env = patch.dict(os.environ, {'SWG_STOP':'0'})
        env.start()
        self.addCleanup(env.stop)
        self.protocol = self.root/'experiments'/self.folder/'protocol.json'
        self.protocol.parent.mkdir(parents=True)
        self.protocol.write_text('{}')
        (self.root/'scripts').mkdir()
        (self.root/'scripts/reproduce.py').write_text('# dummy')
        for _, name, _ in runner.campaign_suites(self.name):
            (self.root/name).write_text("import sys, pathlib\npathlib.Path(sys.argv[2]).write_text('{}')\n")
        digest, files = runner.code_snapshot(self.root, self.name)
        p = self.root/self.registration
        p.parent.mkdir(parents=True)
        p.write_text(json.dumps(dict(campaign=self.name,scientific_code_digest=digest,code_and_input_files=files)))

    def invoke(self, name='test'):
        return runner.reproduce(self.root, 'run-output/'+name, campaign=self.name)

    def test_inherits_stop_controls(self):
        for name in runner.STOP_FILES:
            p = self.root/name
            p.touch()
            with self.assertRaises(runner.Stopped):
                self.invoke()
            p.unlink()
        with patch.dict(os.environ, {'SWG_STOP':'1'}), self.assertRaises(runner.Stopped):
            self.invoke()
        self.assertFalse((self.root/'run-output').exists())

    def test_changed_protocol_blocks_before_attempt(self):
        self.protocol.write_text('{"different":true}')
        with self.assertRaisesRegex(runner.Rejected, 'differs'):
            self.invoke()
        self.assertFalse(list(self.root.rglob('attempts.json')))

    def test_fixed_caps_and_single_ledger(self):
        (self.root/'run-output').mkdir()
        old = self.root/'run-output/attempts.json'
        old.write_text('unchanged')
        result = self.invoke()
        self.assertEqual(result['status'],'succeeded')
        self.assertEqual([x['timeout_seconds'] for x in result['suites']], [self.cap]*len(runner.campaign_suites(self.name)))
        with self.assertRaises(runner.Rejected):
            self.invoke('renamed')
        self.assertEqual(old.read_text(),'unchanged')

    def test_exact_archived_wrapper(self):
        path = 'results/vehicle-v2-execution-20261213'
        r = guard.load(path+'/run_receipt.json')
        guard.verify_receipt(r,path,historical_vehicle=True)
        with self.assertRaises(ValueError):
            guard.verify_receipt(r,path)
        with self.assertRaises(ValueError):
            guard.verify_receipt(dict(r, campaign=self.name),path,historical_vehicle=True)
        with self.assertRaises(ValueError):
            guard.verify_receipt(dict(r, code_files=[]),path,historical_vehicle=True)
        with patch.object(guard,'sha',return_value='altered'), self.assertRaises(ValueError):
            guard.verify_receipt(r,path,historical_vehicle=True)


class CollectiveCampaign(ShellCampaign):
    name = runner.COLLECTIVE_CAMPAIGN
    folder = 'collective'
    registration = runner.COLLECTIVE_REGISTRATION

    def test_exact_archived_wrapper(self):
        path = 'results/shell-slice-20261222'
        r = guard.load(path+'/run_receipt.json')
        guard.verify_receipt(r, path, historical_shell=True)
        for changed in [dict(r, campaign=self.name), dict(r, code_files=[]),
                        dict(r, code_files=r['code_files'] * 2)]:
            with self.assertRaises(ValueError):
                guard.verify_receipt(changed, path, historical_shell=True)
        with self.assertRaises(ValueError):
            guard.verify_receipt(r, path)


class SixCampaign(ShellCampaign):
    name = runner.SIX_CAMPAIGN
    folder = 'six'
    registration = runner.SIX_REGISTRATION

    def test_exact_archived_wrapper(self):
        path = 'results/collective-100k-20261222'
        r = guard.load(path+'/run_receipt.json')
        guard.verify_receipt(r, path, historical_collective=True)
        for changed in [dict(r, campaign=self.name), dict(r, code_files=[]),
                        dict(r, code_files=r['code_files'] * 2)]:
            with self.assertRaises(ValueError):
                guard.verify_receipt(changed, path, historical_collective=True)
        with self.assertRaises(ValueError):
            guard.verify_receipt(r, path)


class MatterCampaign(ShellCampaign):
    name = runner.MATTER_CAMPAIGN
    folder = 'material'
    registration = runner.MATTER_REGISTRATION

    def test_exact_archived_wrapper(self):
        path = 'results/six-20261223'
        r = guard.load(path+'/run_receipt.json')
        guard.verify_receipt(r, path, historical_six=True)
        for changed in [dict(r, campaign=self.name), dict(r, code_files=[]),
                        dict(r, code_files=r['code_files'] * 2)]:
            with self.assertRaises(ValueError):
                guard.verify_receipt(changed, path, historical_six=True)
        with self.assertRaises(ValueError):
            guard.verify_receipt(r, path)


class ReservoirCampaign(ShellCampaign):
    name = runner.RESERVOIR_CAMPAIGN
    folder = 'reservoir'
    registration = runner.RESERVOIR_REGISTRATION
    cap = 60
