"""Bounded execution contracts with fake child processes, never research reruns."""
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

PATH=Path(__file__).resolve().parents[1]/'scripts/reproduce.py'
spec=importlib.util.spec_from_file_location('vehicle_runner',PATH)
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
GOOD='''import argparse,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--output');a=p.parse_args()
Path(a.output).write_text(json.dumps({'fixture_only':True})+'\\n')
'''

class VehicleCampaignTests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup)
        self.root=Path(self.t.name)
        p=self.root/'scripts/reproduce.py';p.parent.mkdir();p.write_bytes(PATH.read_bytes())
        for _, name, _ in r.SUITES+r.RESPONSE_SOURCE_SUITES+r.VEHICLE_SUITES:
            p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(GOOD)
        self.input=self.root/r.VEHICLE_INPUT
        self.input.parent.mkdir(parents=True);self.input.write_text('{"fixture":1}')
        self.protocol=self.root/'experiments/vehicle_v2/PROTOCOL.json'
        self.protocol.write_text('{"fixture":1}')
        self.env=patch.dict(os.environ,{},clear=False);self.env.start();self.addCleanup(self.env.stop)
        os.environ.pop('SWG_STOP',None)

    def run_vehicle(self,name='vehicle',reason=None):
        return r.reproduce(self.root,'run-output/'+name,reason,timeout_seconds=2,campaign=r.VEHICLE_CAMPAIGN)

    def test_completed_historical_ledgers_preserved(self):
        r.reproduce(self.root,'run-output/old',timeout_seconds=2)
        r.reproduce(self.root,'run-output/response',timeout_seconds=2,campaign=r.NEW_CAMPAIGN)
        paths=[self.root/'run-output/attempts.json',self.root/('run-output/campaign-'+r.NEW_CAMPAIGN+'/attempts.json')]
        before=[p.read_bytes() for p in paths]
        receipt=self.run_vehicle()
        self.assertEqual(receipt['status'],'succeeded')
        self.assertEqual([p.read_bytes() for p in paths],before)
        self.protocol.write_text('{}')
        with self.assertRaises(r.Rejected):self.run_vehicle('renamed','A new name cannot reopen success')

    def test_all_new_inputs_in_identity(self):
        a,files=r.code_snapshot(self.root,r.VEHICLE_CAMPAIGN)
        paths={x['path'] for x in files}
        self.assertIn(r.VEHICLE_INPUT,paths)
        self.assertIn('experiments/vehicle_v2/PROTOCOL.json',paths)
        self.input.write_text('{"fixture":2}')
        self.assertNotEqual(a,r.code_snapshot(self.root,r.VEHICLE_CAMPAIGN)[0])

    def test_mixed_version_input_stops(self):
        p=self.root/r.VEHICLE_SUITES[0][1]
        p.write_text(GOOD+"Path('"+r.VEHICLE_INPUT+"').write_text('{}')\n")
        receipt=self.run_vehicle()
        self.assertEqual(receipt['status'],'failed')
        self.assertEqual(len(receipt['suites']),1)

    def test_one_corrective_attempt_requires_failure_and_changed_source(self):
        p=self.root/r.VEHICLE_SUITES[0][1];p.write_text('raise SystemExit(7)\n')
        self.assertEqual(self.run_vehicle()['exit_code'],7)
        with self.assertRaises(r.Rejected):self.run_vehicle('repair','No source change')
        p.write_text(GOOD)
        receipt=self.run_vehicle('repair','Corrected fake process exit in contract fixture')
        self.assertEqual(receipt['status'],'succeeded')
        with self.assertRaises(r.Rejected):self.run_vehicle('third','No third attempt')

    def test_fixed_suite_caps(self):
        def fake(root,destination,suite,seconds):
            return {'name':suite[0],'exit_code':0,'status':'succeeded','timeout_seconds':seconds}
        with patch.object(r,'execute_suite',side_effect=fake):
            receipt=r.reproduce(self.root,'run-output/caps',campaign=r.VEHICLE_CAMPAIGN)
        self.assertEqual([x['timeout_seconds'] for x in receipt['suites']],[30,30,30,120])
        with self.assertRaises(r.Rejected):r.reproduce(self.root,'run-output/excess',campaign=r.VEHICLE_CAMPAIGN,timeout_seconds=121)

    def test_stop_and_unknown_campaign_rejected(self):
        (self.root/'STOP_SWG').touch()
        with self.assertRaises(r.Stopped):self.run_vehicle()
        with self.assertRaises(r.Rejected):r.reproduce(self.root,'run-output/x',campaign='vehicle-restart')
        self.assertFalse((self.root/'run-output').exists())

if __name__=='__main__':unittest.main()
