#!/usr/bin/env python3
"""Synthetic, interval-based mission acceptance controls. No physical data."""
from __future__ import annotations
import argparse
import hashlib
import json
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent

def interval(values):
    if not isinstance(values, list) or len(values) != 2:
        raise ValueError('Two interval endpoints required')
    a, b = [Decimal(x) for x in values]
    if not a.is_finite() or not b.is_finite() or not (0 < a <= b):
        raise ValueError('Positive ordered finite times required')
    return Fraction(a), Fraction(b)

def assess(case):
    reasons = []
    metrics = {}
    try:
        r0, r1 = interval(case['reference_seconds'])
        e0, e1 = interval(case['earth_seconds'])
        v0, v1 = interval(case['vehicle_seconds'])
        gain_lower = r0 / e1
        gain_upper = r1 / e0
        mismatch_upper = max(abs(e0-v1), abs(e1-v0))/e0
        with localcontext() as ctx:
            ctx.prec = 70
            def display(q):
                return str(Decimal(q.numerator) / Decimal(q.denominator))
            metrics = {'gain_lower': display(gain_lower), 'gain_upper': display(gain_upper),
                       'conservative_clock_mismatch_upper': display(mismatch_upper),
                       'gain_lower_exact': str(gain_lower), 'gain_upper_exact': str(gain_upper),
                       'conservative_clock_mismatch_upper_exact': str(mismatch_upper)}
        if gain_lower <= 1:
            reasons.append('no_strict_transport_margin')
        if mismatch_upper > Fraction(Decimal(case['max_clock_mismatch'])):
            reasons.append('clock_mismatch_exceeds_target')
        if e1 > Fraction(Decimal(case['max_earth_seconds'])):
            reasons.append('absolute_earth_duration_exceeded')
    except (ValueError, KeyError, TypeError, ArithmeticError):
        reasons.append('invalid_or_unknown_time_interval')
    if case.get('reference_kind') != 'matched_operational_vacuum':
        reasons.append('invalid_reference')
    if case.get('departure_reunion_matched') is not True:
        reasons.append('events_not_matched')
    if case.get('observable_kind') not in ('chosen_information', 'intact_payload'):
        reasons.append('observable_not_operational_transport')
    if case.get('postselection_key_required') is not False:
        reasons.append('postselection_or_unknown_key')
    if case.get('resources_accounted') is not True:
        reasons.append('hidden_or_unknown_resources')
    if case.get('architecture') not in ('self_contained', 'prepared_infrastructure'):
        reasons.append('unknown_architecture')
    if case.get('architecture') == 'self_contained' and case.get('prepositioned_endpoint') is not False:
        reasons.append('prepositioned_endpoint_is_infrastructure')
    if case.get('causal_operations_reviewed') is not True:
        reasons.append('causal_operating_domain_open')
    return {'id': case['id'], 'synthetic_specification_pass': not reasons,
            'rejection_reasons': reasons, 'metrics': metrics,
            'evidence_class': 'synthetic_fixture', 'physical_ftl_demonstrated': False}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    protocol_path = HERE/'MISSION_PROTOCOL.json'
    raw = protocol_path.read_bytes()
    protocol = json.loads(raw)
    common = protocol['common_fixture']
    records = []
    for spec in protocol['fixtures']:
        case = dict(common)
        case.update(spec['overrides'])
        case['id'] = spec['id']
        outcome = assess(case)
        outcome['expected_specification_pass'] = spec['expected_specification_pass']
        outcome['expected_rejection'] = spec.get('expected_rejection')
        outcome['check_passed'] = outcome['synthetic_specification_pass'] == spec['expected_specification_pass'] and (not spec.get('expected_rejection') or spec['expected_rejection'] in outcome['rejection_reasons'])
        records.append(outcome)
    result = {'study': 'VP00-VP02 interval mission and discrimination contract',
              'protocol_sha256': hashlib.sha256(raw).hexdigest(),
              'records': records, 'checks_passed': sum(r['check_passed'] for r in records),
              'checks_total': len(records), 'all_checks_passed': all(r['check_passed'] for r in records),
              'physical_measurements': 0, 'physical_ftl_demonstrated': False,
              'limitations': ['Synthetic times and evidence labels only; no physical arrival measurement.',
                              'Intervals are assumed supplied validly; this code does not calibrate instruments.',
                              'Clock bound is conservative and does not model correlated errors.',
                              'A specification pass is not source, causal-theory or vehicle validation.',
                              'Decision arithmetic is exact rational on the supplied decimal endpoints; displayed quotients are rounded.',
                              'Exact arithmetic does not certify that supplied physical error bounds would be valid.']}
    target = Path(args.output)
    with target.open('x', encoding='utf-8') as f:
        json.dump(result, f, indent=2, allow_nan=False)
        f.write('\n')
    return 0 if result['all_checks_passed'] else 1

if __name__ == '__main__':
    raise SystemExit(main())
