"""Check the elastic equilibria with limits and a separate variational method."""
import importlib.util
import json
from pathlib import Path
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('elastic_static', ROOT/'experiments/elastic/static.py')
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
SAVED = json.loads((ROOT/'results/elastic-20261224/static.json').read_text())


def total_mass(radii, A, B, nu):
    """Mass of a momentarily static configuration, from energy density alone."""
    cells = radii.shape[-1]-1
    X = np.linspace(A, B, cells+1)
    mass = 0
    for i in range(cells):
        width = radii[..., i+1]-radii[..., i]
        r, x = (radii[..., i+1]+radii[..., i])/2, (X[i]+X[i+1])/2
        slope = width/(X[i+1]-X[i])

        def added(m):
            return 4*np.pi*r*r*width*s.matter(np.log(slope/np.sqrt(1-2*m/r)), np.log(r/x), nu)[1]
        step = added(mass)
        for _ in range(8):
            step = added(mass+step/2)
        mass = mass+step
    return mass


def stationary_mass(strain, ratio, B, nu, cells=24):
    """Newton-correct the layer radii until M is stationary; return shift, mass and lowest mode."""
    A = ratio*B
    _, states = s.shoot(strain, ratio, B, nu, steps=cells, path=True)
    start = states[:, 0]
    radii, h = start.copy(), 1e-4*start.mean()*(1-ratio)
    unit = np.eye(cells+1)*h

    def variations(r):
        first = (total_mass(r+unit, A, B, nu)-total_mass(r-unit, A, B, nu))/(2*h)
        plus, mixed = r+unit[:, None]+unit[None], r+unit[:, None]-unit[None]
        second = (total_mass(plus, A, B, nu)-total_mass(mixed, A, B, nu)
                  - total_mass(2*r-mixed, A, B, nu)+total_mass(2*r-plus, A, B, nu))/(4*h*h)
        return first, second
    for _ in range(4):
        first, second = variations(radii)
        radii = radii-np.linalg.solve(second, first)
    weight = radii*radii
    lowest = np.linalg.eigvalsh(variations(radii)[1]/np.sqrt(np.outer(weight, weight)))[0]
    return np.max(np.abs(radii-start))/start.mean(), total_mass(radii, A, B, nu), states[-1, 1], lowest


class Elastic(unittest.TestCase):
    def test_pressures_follow_from_the_energy(self):
        er, et, nu, h = 0.07, -0.13, 0.3, 1e-5
        n, rho, pr, pt = s.matter(er, et, nu)
        def per_particle(a, b):
            density, energy, _, _ = s.matter(a, b, nu)
            return energy/density
        self.assertAlmostEqual(-n*(per_particle(er+h, et)-per_particle(er-h, et))/(2*h), pr, places=9)
        self.assertAlmostEqual(-n*(per_particle(er, et+h)-per_particle(er, et-h))/(4*h), pt, places=9)
        self.assertAlmostEqual(s.matter(s.free_face(et, nu), et, nu)[2], 0)

    def test_weak_thin_wall_matches_newtonian_support(self):
        ratio, nu, strain = 0.99, 0.3, -1e-4
        seq = s.sequence(ratio, nu, strains=np.array([strain]))
        B = s.refine(strain, float(seq['B'][0]), ratio, nu)
        _, (r, m, er) = s.shoot(strain, ratio, B, nu)
        _, rho, _, pt = s.matter(s.free_face(strain, nu), strain, nu)
        self.assertAlmostEqual((pt/rho)/(m/r/4), 1, delta=0.02)

    def test_mass_is_stationary_and_changes_character_at_the_fold(self):
        strains = np.linspace(-0.004, -0.4, 100)
        seq = s.sequence(0.9, 0.3, strains=strains)
        end = s.fold(seq)
        for index, sign in ((end-15, 1), (end-3, 1), (end+3, -1), (end+15, -1)):
            B = s.refine(strains[index], float(seq['B'][index]), 0.9, 0.3)
            shift, mass, shot, lowest = stationary_mass(strains[index], 0.9, B, 0.3)
            self.assertLess(shift, 0.005)
            self.assertAlmostEqual(mass/shot, 1, delta=2e-4)
            self.assertGreater(sign*lowest, 0)

    def test_saved_target_walls(self):
        self.assertEqual(len(SAVED['walls']), 12)
        for wall in SAVED['walls']:
            saved = wall['at_target']
            self.assertAlmostEqual(saved['compactness'], s.TARGET, places=3)
            self.assertLess(saved['compactness'], wall['fold_compactness'])
            self.assertLess(saved['outer_radial_pressure'], 1e-10)
            for key in ('largest_pressure_over_density', 'largest_longitudinal_speed2', 'largest_shear_speed2'):
                self.assertLess(saved[key], 1)

    def test_one_wall_is_reproduced(self):
        saved = next(w for w in SAVED['walls'] if (w['poisson'], w['relaxed_ratio']) == (0.3, 0.8))
        strain = saved['at_target']['hoop_strain_inner']
        seq = s.sequence(0.8, 0.3, strains=np.array([strain]))
        fresh = s.profile(strain, 0.8, s.refine(strain, float(seq['B'][0]), 0.8, 0.3), 0.3)
        for key in ('compactness', 'thickness', 'hoop_strain_outer', 'largest_shear_speed2'):
            self.assertAlmostEqual(float(fresh[key]), saved['at_target'][key], places=7)


if __name__ == '__main__':
    unittest.main()
