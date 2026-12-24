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

    def test_wave_speeds_from_the_energy_function(self):
        # Second derivative of energy density under a small shear, built without stress formulas.
        er, et, nu, h = 0.18, -0.24, 0.0, 1e-3
        stretch = np.diag(np.exp([er, et, et]))
        n, rho, pr, pt = s.matter(er, et, nu)
        K, mu = s.moduli(nu)

        def energy(gradient):
            e = np.log(np.linalg.eigvalsh((np.eye(3)+gradient)@stretch@stretch@(np.eye(3)+gradient).T))/2
            t = e.sum()
            return 1+K*t*t/2+mu*(np.sum(e*e)-t*t/3)

        def speed2(direction, polarization):
            step = h*np.outer(np.eye(3)[polarization], np.eye(3)[direction])
            return n*(energy(step)-2*energy(0*step)+energy(-step))/h**2/(rho+(pr, pt, pt)[polarization])
        saved = [speed2(0, 1), speed2(1, 0)]
        ar, at = np.exp(-2*er), np.exp(-2*et)
        self.assertAlmostEqual(saved[0], at*(pt-pr)/((rho+pt)*(at-ar)), places=5)
        self.assertAlmostEqual(saved[1], ar*(pt-pr)/((rho+pr)*(at-ar)), places=5)
        self.assertAlmostEqual(speed2(1, 2), n*mu/(rho+pt), places=5)
        self.assertAlmostEqual(speed2(0, 0), (n+pr)/(rho+pr), places=5)
        low, high = s.characteristic_speeds(er, et, nu)
        self.assertLessEqual(low, min(saved)+1e-5)
        self.assertGreaterEqual(high, (n+pr)/(rho+pr)-1e-12)

    def test_thin_limit_matches_published_radial_threshold(self):
        # Idrissov, arXiv:2610.17629, Eq. 19, with dP/dS of a wall whose faces are free.
        nu = 0.3

        def membrane(e):
            er = s.free_face(e, nu)
            _, rho, _, pt = s.matter(er, e, nu)
            return rho*np.exp(er), pt*np.exp(er)

        def excess(e):
            (S1, P1), (S2, P2), (S, P) = membrane(e-1e-6), membrane(e+1e-6), membrane(e)
            root = 1/(1+4*P/S)
            critical = (1+root+root**2-3*root**3)/(4*root**2*(1+3*root))
            return (P2-P1)/(S2-S1)-critical, (1-root**2)/2
        low, high = -0.5, -0.01
        for _ in range(60):
            middle = (low+high)/2
            low, high = (middle, high) if excess(middle)[0] < 0 else (low, middle)
        thin = excess(high)[1]
        self.assertAlmostEqual(thin, 0.3828, places=3)
        seq = s.sequence(0.99, nu, strains=np.linspace(-0.01, -0.4, 66))
        self.assertAlmostEqual(s.at_fold(seq, 'compactness'), thin, delta=0.003)

    def test_saved_target_walls(self):
        self.assertEqual(len(SAVED['walls']), 12)
        for wall in SAVED['walls']:
            saved = wall['at_target']
            self.assertAlmostEqual(saved['compactness'], s.TARGET, places=3)
            self.assertLess(saved['compactness'], wall['fold_compactness'])
            self.assertLess(saved['outer_radial_pressure'], 1e-10)
            self.assertLess(saved['largest_pressure_over_density'], 1)
            self.assertLess(saved['largest_speed2'], 1)
            self.assertGreater(saved['smallest_speed2'], 0)

    def test_one_wall_is_reproduced(self):
        saved = next(w for w in SAVED['walls'] if (w['poisson'], w['relaxed_ratio']) == (0.3, 0.8))
        strain = saved['at_target']['hoop_strain_inner']
        seq = s.sequence(0.8, 0.3, strains=np.array([strain]))
        fresh = s.profile(strain, 0.8, s.refine(strain, float(seq['B'][0]), 0.8, 0.3), 0.3)
        for key in ('compactness', 'thickness', 'hoop_strain_outer', 'largest_principal_shear_speed2', 'largest_speed2'):
            self.assertAlmostEqual(float(fresh[key]), saved['at_target'][key], places=7)


if __name__ == '__main__':
    unittest.main()
