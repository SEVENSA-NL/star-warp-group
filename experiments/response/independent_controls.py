#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Exact analytic controls for SWG issue9; no scattering or integral rerun.

Root must invoke this only through the frozen single-run research protocol.
The printed-table ratio is an input to a conditional error-budget calculation,
not an independently certified numerical absorption integral.
"""
from fractions import Fraction as F
from math import factorial
import argparse
import json
from pathlib import Path


def pair(x):
    return [x.numerator, x.denominator]


def atan_alternating_bounds(x, terms=32):
    """For rational 0<x<1, adjacent sums bracket the alternating atan series."""
    if not F(0) < x < F(1) or terms < 1:
        raise ValueError("requires 0<x<1 and a positive term count")
    s = sum(((-1)**j * x**(2*j+1) / (2*j+1) for j in range(terms)), F(0))
    next_sum = s + (-1)**terms * x**(2*terms+1) / (2*terms+1)
    return min(s, next_sum), max(s, next_sum)


def pi_bounds():
    """Machin identity plus explicit alternating-series remainders."""
    a, b = atan_alternating_bounds(F(1, 5))
    c, d = atan_alternating_bounds(F(1, 239))
    return 16*a-4*d, 16*b-4*c


def odd_double_factorial(n):
    result = 1
    for j in range(1, n+1, 2):
        result *= j
    return result


def uniform_sphere_moment(k):
    """N_k/(M c^2 R^(2k)), homogeneous unstressed static sphere."""
    if type(k) is not int or k < 0:
        raise ValueError("k must be a nonnegative integer")
    return F(3 * 2**k * factorial(k), odd_double_factorial(2*k+3))


def channel_weight(k, ell):
    if type(k) is not int or k < 1 or type(ell) is not int or ell < k+1:
        raise ValueError("requires k>=1 and ell>=k+1")
    w = 2*ell+1
    for j in range(2, k+1):
        w *= ell*(ell+1)-j*(j+1)
    return w


def finite_channel_high_frequency_bound(k, ell_max, x_min):
    """Bound normalized moment tail x>=x_min, k+1<=ell<=ell_max.

    x=omega*r_s/c, n_k=N_k/(M*c^2*r_s^(2k)).
    Assumptions: Schwarzschild parity-averaged 0<=Gamma_ell(x)<=1.
    This does NOT cover ell>ell_max, and does NOT cover x<x_min.
    """
    x_min = F(x_min)
    if x_min <= 0 or ell_max < k+1:
        raise ValueError("positive cutoff and nonempty finite channel set required")
    pi_lo, _ = pi_bounds()
    weights = sum(channel_weight(k, ell) for ell in range(k+1, ell_max+1))
    return F(k*k*weights, 2*k+1) / (pi_lo * x_min**(2*k+1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    # These reproduce the already-published issue9 arithmetic inputs.
    # Exact intervals below are conditional only on the stated rounding rule.
    n = [F('2.8431'), F('20.022'), F('131.44')]
    half_last_digit = [F(1, 20000), F(1, 2000), F(1, 200)]
    n_lo = [a-b for a, b in zip(n, half_last_digit)]
    n_hi = [a+b for a, b in zip(n, half_last_digit)]
    r_mid = n[1]**2/(n[0]*n[2])
    r_round_lo = n_lo[1]**2/(n_hi[0]*n_hi[2])
    r_round_hi = n_hi[1]**2/(n_lo[0]*n_lo[2])
    epsilon = F(1, 100)
    conditional_lower = r_round_lo*((1-epsilon)/(1+epsilon))**2
    sphere = [uniform_sphere_moment(k) for k in range(4)]
    sphere_r2 = sphere[2]**2/(sphere[1]*sphere[3])
    assertions = {
        'sphere_N0_exact': sphere[0] == 1,
        'sphere_N1_exact': sphere[1] == F(2,5),
        'sphere_N2_exact': sphere[2] == F(8,35),
        'sphere_N3_exact': sphere[3] == F(16,105),
        'sphere_R2_exact_6_over_7': sphere_r2 == F(6,7),
        'one_percent_conditional_error_margin_positive': conditional_lower > 1,
        'pi_interval_ordered_positive': 3 < pi_bounds()[0] < pi_bounds()[1] < F(22,7),
        'high_frequency_bound_halving_cutoff_scaling':
            finite_channel_high_frequency_bound(2,10,20) * 2**5 ==
            finite_channel_high_frequency_bound(2,10,10),
    }
    output = {
        'scope': 'exact analytic controls and conditional arithmetic only',
        'source': 'https://arxiv.org/html/2612.16383v1',
        'formula_locations': ['Eq. (15)', 'Eq. (24)', 'Section 3.5'],
        'uniform_sphere_normalized_moments_exact': [pair(v) for v in sphere],
        'uniform_sphere_R2_exact': pair(sphere_r2),
        'table_R2_central_exact': pair(r_mid),
        'table_rounding_only_interval_exact': [pair(r_round_lo), pair(r_round_hi)],
        'conditional_extra_per_moment_relative_bound': pair(epsilon),
        'conditional_R2_lower_exact': pair(conditional_lower),
        'conditional_R2_lower_display_only': float(conditional_lower),
        'underlying_moment_error_bound_established': False,
        'all_infinite_frequency_and_channel_tails_enclosed': False,
        'schwarzschild_R2_independently_certified': False,
        'physical_ftl_demonstrated': False,
        'assertions': assertions,
    }
    with args.output.open('x', encoding='utf-8') as handle:
        json.dump(output, handle, indent=2, allow_nan=False)
        handle.write('\n')
    if not all(assertions.values()):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
