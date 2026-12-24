"""Guard tests use fake children; they do not repeat scientific calculations."""
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

PATH = Path(__file__).resolve().parents[1] / 'scripts/reproduce.py'
spec = importlib.util.spec_from_file_location('campaign_runner', PATH)
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)
GOOD = '''import argparse,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--output');a=p.parse_args()
Path(a.output).write_text(json.dumps({'fixture_only':True})+'\\n')
'''

class CampaignTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.root = Path(self.t.name)
        (self.root/'scripts').mkdir()
        (self.root/'scripts/reproduce.py').write_bytes(PATH.read_bytes())
        for _, name, _ in runner.SUITES + runner.RESPONSE_SOURCE_SUITES:
            p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(GOOD)
        self.input=self.root/'experiments/response/protocol.json'
        self.input.write_text('{"fixture":1}')
        self.env=patch.dict(os.environ,{},clear=False);self.env.start();self.addCleanup(self.env.stop)
        os.environ.pop('SWG_STOP',None)

    def run_campaign(self,name='new',reason=None):
        return runner.reproduce(self.root,'run-output/'+name,reason,timeout_seconds=2,campaign=runner.NEW_CAMPAIGN)

    def test_preserves_completed_initial_budget(self):
        runner.reproduce(self.root,'run-output/old',timeout_seconds=2)
        p=self.root/'run-output/attempts.json';old=p.read_bytes()
        result=self.run_campaign()
        self.assertEqual(result['status'],'succeeded')
        self.assertEqual(p.read_bytes(),old)
        with self.assertRaises(runner.Rejected):
            runner.reproduce(self.root,'run-output/old-again',timeout_seconds=2)

    def test_completed_campaign_cannot_reset_by_output_or_input(self):
        self.run_campaign();self.input.write_text('{"fixture":2}')
        with self.assertRaises(runner.Rejected):self.run_campaign('renamed','Input changes cannot reopen success')

    def test_unknown_campaign_and_historical_timeout_remain_blocked(self):
        with self.assertRaises(runner.Rejected):runner.reproduce(self.root,'run-output/x',campaign='arbitrary-new-name')
        with self.assertRaises(runner.Rejected):runner.reproduce(self.root,'run-output/x',timeout_seconds=31)
        with self.assertRaises(runner.Rejected):runner.reproduce(self.root,'run-output/x',timeout_seconds=121,campaign=runner.NEW_CAMPAIGN)

    def test_stop_applies_to_new_campaign(self):
        (self.root/'STOP_RESEARCH').touch()
        with self.assertRaises(runner.Stopped):self.run_campaign()
        self.assertFalse((self.root/'run-output').exists())

    def test_changed_input_stops_mixed_version_run(self):
        p=self.root/runner.RESPONSE_SOURCE_SUITES[0][1]
        p.write_text(GOOD+"Path('experiments/response/protocol.json').write_text('{}')\n")
        receipt=self.run_campaign()
        self.assertEqual(receipt['status'],'failed')
        self.assertEqual(len(receipt['suites']),1)

    def test_no_symlink_campaign_ledger(self):
        run=self.root/'run-output';run.mkdir()
        with tempfile.TemporaryDirectory() as external:
            (run/('campaign-'+runner.NEW_CAMPAIGN)).symlink_to(external,target_is_directory=True)
            with self.assertRaises(runner.Rejected):self.run_campaign()
            self.assertEqual(list(Path(external).iterdir()),[])

if __name__=='__main__':unittest.main()
