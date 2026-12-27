"""Tests of published witnesses and synthetic parser fixtures only."""
from fractions import Fraction as F
import unittest
from unittest.mock import patch

from scripts import validate_program as v
from tools import clock_control as clock

FOLDER = 'results/six-20261223/'


class SixEvidence(unittest.TestCase):
    def test_summary(self):
        self.assertEqual(sum(v.verify_six().values()),50)

    def test_results(self):
        s = v.load(FOLDER+'six.json')['studies']
        self.assertTrue(all(2 < F(case['gain_lower']) < F(case['gain_upper']) < F('3.05')
                            for case in s['time']['cases'].values()))
        self.assertEqual(len(s['geometry']['widths']),6)
        for row in s['geometry']['widths']:
            self.assertTrue(F(row['solenoidal_coefficient']) > F(row['axial_coefficient']) > 0)
        self.assertFalse(s['source']['maxwell_sign_compatible'])
        self.assertEqual(s['stability']['static_cases'][1]['modes']['1/4']['radial'],'unstable')
        lo, high = map(F,s['replication']['seconds_exact'])
        self.assertTrue(85273*10**123 < lo < high < 85383*10**123)
        self.assertGreater(F(49,100)*lo/(1+F(1,2*10**8)),417*10**125)
        self.assertEqual(len(s['metrology']['sr']),10)
        self.assertEqual(len(s['metrology']['loops']),10)
        self.assertTrue(s['metrology']['null_pass'] and s['metrology']['primary_pass'])

    def test_tampering(self):
        real = v.sha
        for path in ('scripts/reproduce.py', FOLDER+'six.json', FOLDER+'PREREGISTRATION.json',
                     FOLDER+'run_receipt.json','experiments/six/protocol.json','experiments/six/run.py',
                     'results/collective-100k-20261222/attempts.json'):
            with self.subTest(path=path), patch.object(v,'sha',side_effect=lambda x:'bad' if x==path else real(x)):
                with self.assertRaises(ValueError):
                    v.verify_six()

    def test_no_promotion(self):
        real = v.load
        for group,key in [('metrology','new_measurements'),('replication','independent_external_replication')]:
            def modified(path):
                data = real(path)
                if path == FOLDER+'six.json':
                    data['studies'][group][key]=True
                return data
            with patch.object(v,'load',side_effect=modified), self.assertRaises(ValueError):
                v.verify_six()


class ProspectiveClockData(unittest.TestCase):
    demo = (','.join(clock.HEADER)+'\nplus,0.01,0.0001,-9.8,0.001,-11,2\n'
            'zero,0,0.0001,-9.8,0.001,0,2\nminus,-0.01,0.0001,-9.8,0.001,11,2\n').encode()

    def test_simulated_sign_and_null(self):
        out = clock.screen(self.demo)
        self.assertTrue(out['screen_pass'])
        self.assertFalse(out['provenance_verified'] or out['physical_ftl_demonstrated'])
        self.assertFalse(clock.screen(self.demo.replace(b'-11,2',b'11,2'))['screen_pass'])
        self.assertFalse(clock.screen(self.demo.replace(b',0,2',b',10,2'))['screen_pass'])

    def test_bad_input(self):
        for raw in [self.demo.replace(b'minus',b'plus'),self.demo.replace(b'11,2',b'11,0'),
                    self.demo.replace(b'-11',b'NaN'),self.demo.replace(b'0.01,',b'0.02,'),
                    self.demo.replace(b'-11',b'=99'),self.demo*100,
                    (v.ROOT/'templates/clock-control.csv').read_bytes()]:
            with self.assertRaises(ValueError):
                clock.screen(raw)


class SixAssignments(unittest.TestCase):
    def test_pins(self):
        plan = v.load('data/six-replication.json')
        snapshot = 'dea0a0dc1f0ce42be96d89584339e5eec3a1a249'
        self.assertEqual(plan['original_snapshot'], 'fb26e3a89bd6f2f813a247e2a79264aed2b7b4a9')
        self.assertEqual(plan['snapshot'],snapshot)
        raw = 'https://raw.githubusercontent.com/SEVENSA-NL/star-warp-group/'+snapshot+'/'
        for item in plan['artifacts']:
            self.assertTrue(item['url'].startswith(raw))
            self.assertEqual(item['sha256'],v.sha(item['url'][len(raw):]))
        self.assertEqual(len(set(a['id'] for a in plan['assignments'])),6)
        for i,task in enumerate(plan['assignments'],17):
            self.assertEqual(task['finding'],raw+f'findings/SWG-F-{i:04d}.json')
            self.assertIn(task['id'],(v.ROOT/'docs/SIX_REPLICATION.md').read_text(encoding='utf-8'))
