"""Re-read archived decimals as rationals. Never restart a closed study."""
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'results/acoustic-20261231/acoustic.json'
KEYS = ('51001', '51083', '51094', '50365', '50811', '51176', '51198')


def profiles():
    raw = ARCHIVE.read_bytes()
    if hashlib.sha256(raw).hexdigest() != '40b86e0aa922fb76a99c9af986c36f24e55618f4ae93555e8401fa1cf2ecf5a9':
        raise ValueError('Changed profile archive')
    for row in json.loads(raw, parse_float=Q)['cases']:
        ratio, nu, speed = row['case']
        if ratio == Q(13, 20) and nu == Q(1, 5):
            yield speed, row['target']


def diagnostics(rho, radial, hoop, u):
    if not rho or min(rho) <= 0:
        raise ValueError('Positive density required for this ratio')
    traces = [(p+2*q-d)/d for d, p, q in zip(rho, radial, hoop, strict=True)]
    compactness = [2*x for x in u]
    if len(traces) != len(u):
        raise ValueError('Incomplete radial data')
    return min(traces), max(traces), max(compactness), compactness[-1]


class January(unittest.TestCase):
    def test_trace_and_compactness(self):
        expected = {Q(1): ('-0.642060056', '0.618097113'),
                    Q(89, 100): ('-0.666488015', '0.612789080')}
        seen = []
        for speed, t in profiles():
            seen.append(speed)
            self.assertEqual(len(t['u']), 257)
            self.assertEqual(t['C'], Q(3, 8))
            low, high, peak, outer = diagnostics(t['rho'], t['pr'], t['pt'], t['u'])
            self.assertEqual(peak, outer)
            self.assertTrue(all(x < y for x, y in zip(t['u'], t['u'][1:])))
            self.assertEqual(low, (t['pr'][-1]+2*t['pt'][-1])/t['rho'][-1]-1)
            self.assertGreater(low, -Q(2, 3))
            self.assertLess(high, 0)
            self.assertLess(abs(outer-t['C']*(1+t['r'][0]/t['r'][-1])), Q(1, 10**12))
            self.assertTrue(Q(2, 5) < 2*(1+low)/(3+2*low) < outer < Q(2, 3))
            for val, reference in zip((low, outer), expected[speed], strict=True):
                self.assertLess(abs(val-Q(reference)), Q(1, 10**9))
        self.assertCountEqual(seen, expected.keys())

    def test_interior_controls(self):
        trace0, trace1, peak, outer = diagnostics([6]*3, [0]*3, [3, 0, 3], [0, Q(3, 8), Q(1, 4)])
        self.assertEqual((trace0, trace1, peak, outer), (-1, 0, Q(3, 4), Q(1, 2)))
        with self.assertRaises(ValueError):
            diagnostics([0], [1], [1], [0])
        with self.assertRaises(ValueError):
            diagnostics([1], [], [1], [0])

    def test_seven_sources(self):
        data = json.loads((ROOT / 'data/sources.json').read_text())
        rows = data['sources']
        self.assertEqual(len(rows), data['summary']['records'])
        for number in KEYS:
            name = '2612.' + number
            matches = [r for r in rows if any(name in s for s in
                       (r['url'], r.get('doi', ''), *r.get('aliases', [])))]
            self.assertEqual(len(matches), 1)
            row, = matches
            self.assertEqual(row['version'], 'arXiv:'+name+'v1')
            self.assertEqual(row['url'], 'https://arxiv.org/abs/'+name+'v1')
            self.assertEqual(row['doi'], '10.48550/arXiv.'+name)
            self.assertEqual(row['arxiv_submitted'], '2026-12-31')
            self.assertEqual(row['discovered_date'], '2027-01-01' if number in KEYS[:4] else '2027-01-02')
            self.assertEqual(row['accessed_date'], '2027-01-02')
            self.assertEqual(row['publication_status'], 'preprint')
            for field in ('locator', 'reading_depth', 'claim_summary', 'limitation', 'proposed_control'):
                self.assertTrue(row[field].strip())
