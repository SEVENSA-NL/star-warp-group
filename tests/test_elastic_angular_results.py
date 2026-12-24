"""Audit the saved MAT-04 record without solving the equations again."""
import unittest
from unittest.mock import patch

from scripts import validate_program as v

OUTPUT = 'results/elastic-angular-20261224/angular.json'


class AngularResults(unittest.TestCase):
    def test_published(self):
        self.assertEqual(v.verify_angular(), {'rejected': 4})

    def test_table_matches_saved_output(self):
        table = (v.ROOT/'docs/ELASTIC_ANGULAR.md').read_text(encoding='utf-8')
        for wall in v.load(OUTPUT)['walls']:
            row = next(line for line in table.splitlines()
                       if line.startswith(f"| {wall['relaxed_ratio']} | {wall['poisson']:g} |"))
            cells = [cell.strip() for cell in row.strip('|').split('|')]
            orders = [r['l'] for r in wall['grids'][-1]['orders'] if r['zeros']]
            self.assertEqual(cells[3], f"{wall['first_zero']['compactness']:.3f}")
            self.assertEqual(int(cells[4]), wall['first_zero']['l'])
            self.assertEqual(cells[5], f'{orders[0]} to {orders[-1]}')
            self.assertEqual(orders, list(range(orders[0], orders[-1]+1)))

    def test_tampering_is_rejected(self):
        original, real = v.load, v.sha

        def change(key):
            def load(path):
                data = original(path)
                if path == OUTPUT:
                    wall = data['walls'][0]
                    row = wall['grids'][-1]['orders'][0]
                    if key == 'missing':
                        data['walls'].pop()
                    elif key == 'verdict':
                        data['verdicts']['H2'] = 'supported'
                    elif key == 'control':
                        data['controls']['energy']['passed'] = False
                    elif key == 'zero':
                        row['zeros'] = []
                    elif key == 'determinant':
                        row['determinant'] = [abs(x) for x in row['determinant']]
                    elif key == 'energy':
                        wall['start_energies']['2'] = -1
                    else:
                        wall['disposition'] = 'no_mode_found'
                return data
            return load
        for key in ('missing', 'verdict', 'control', 'zero', 'determinant', 'energy', 'disposition'):
            with self.subTest(key=key), patch.object(v, 'load', side_effect=change(key)), \
                    self.assertRaises(ValueError):
                v.verify_angular()
        for path in ('results/elastic-angular-20261224/reproduce.py.txt', 'experiments/elastic_angular/modes.py',
                     'scripts/reproduce.py', OUTPUT, 'docs/ELASTIC_ANGULAR.md',
                     'results/reservoir-20261224/attempts.json'):
            with self.subTest(path=path), self.assertRaises(ValueError), \
                    patch.object(v, 'sha', side_effect=lambda p, bad=path: 'bad' if p == bad else real(p)):
                v.verify_angular()


if __name__ == '__main__':
    unittest.main()
