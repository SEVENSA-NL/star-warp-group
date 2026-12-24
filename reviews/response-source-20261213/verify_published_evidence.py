#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Published-artifact consistency verifier; never invokes a research/model runner.

Verifies frozen file/output hashes and exact arithmetic of published tail
witnesses using published files only. It does not prove current live-ledger
state, create a new scientific review, or require ignored run-output files.
Scientific scope judgments below were inherited from the earlier static review.
"""
from fractions import Fraction as F
from datetime import datetime, timezone
from pathlib import Path
import argparse
import hashlib
import json
import math


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    root = args.repo
    result_dir = root/'results/response-source-20261213'
    receipt = read(result_dir/'run_receipt.json')
    prereg = read(result_dir/'PREREGISTRATION.json')
    response = read(result_dir/'response_audit.json')
    source = read(result_dir/'source_model.json')
    controls = read(result_dir/'independent_controls.json')
    checks = {}
    source_files = []
    for item in receipt['code_files']:
        actual = sha(root/item['path'])
        checks['receipt_sha:'+item['path']] = actual == item['sha256']
        source_files.append({'path': item['path'], 'sha256': actual})
    for item in prereg['files']:
        checks['prereg_sha:'+item['path']] = sha(root/item['path']) == item['sha256']
    checks['prereg_runner_sha'] = sha(root/'scripts/reproduce.py') == prereg['runner_sha256']
    checks['recorded_preregistration_precedes_recorded_execution'] = datetime.fromisoformat(prereg['registered_at']) < datetime.fromisoformat(receipt['started_at'].replace('Z','+00:00'))
    checks['published_initial_ledger_matches_preregistered_sha'] = sha(result_dir/'initial_attempts_preserved.json') == prereg['historical_initial_ledger_sha256']
    checks['old_preregistration_retained'] = sha(result_dir/'PREREGISTRATION_v1_retained.json') == prereg['supersedes_sha256']
    ledger = read(result_dir/'attempts.json')
    checks['published_campaign_ledger_records_one_completed_attempt'] = len(ledger['attempts']) == 1 and ledger['attempts'][0]['status'] == 'succeeded' and receipt['attempt'] == 1
    checks['published_campaign_ledger_matches_receipt'] = ledger['attempts'][0] == receipt
    output_files = []
    for suite in receipt['suites']:
        published = result_dir/Path(suite['output']).name
        checks['result_sha:'+suite['name']] = sha(published) == suite['output_sha256']
        checks['suite_status:'+suite['name']] = suite['status'] == 'succeeded' and suite['exit_code'] == 0
        output_files.append({'path': str(published.relative_to(root)), 'sha256': sha(published)})
    checks['controls_8_of_8'] = len(controls['assertions']) == 8 and all(controls['assertions'].values())
    checks['mechanical_18_of_18'] = source['passed'] == source['total'] == 18 and all(source['suite_checks'].values())
    checks['covariant_4_of_4'] = len(source['covariant_field_certificate']['checks']) == 4 and all(source['covariant_field_certificate']['checks'].values())
    checks['source_internal_hash_binding'] = source['source_sha256'] == sha(root/'experiments/source/causal_source.py') and source['protocol_sha256'] == sha(root/'experiments/source/source_protocol.json')
    checks['response_original_data_binding'] = response['input_sha256'] == sha(root/'experiments/response/data/r22_gamma_grids.npz')
    pi_lo = F(response['pi_certificate']['lower_exact'])
    pi_hi = F(response['pi_certificate']['upper_exact'])
    witness_count = 0
    tail_summaries = []
    for k_text, moment in response['moments'].items():
        k = int(k_text); p = 2*k+2
        records = moment['high_frequency_witnesses']
        checks[f'tail_channel_inventory_k{k}'] = [r['ell'] for r in records] == list(range(k+1, 51))
        sum_lo = sum_hi = F(0)
        for w in records:
            ell = w['ell']; b = F(w['xmax_exact']); q = F(ell*(ell+1),27)
            weight = (2*ell+1)*math.prod(ell*(ell+1)-j*(j+1) for j in range(2,k+1))
            unity = F(weight, p-1)*b**(1-p)
            remainder = weight*q*q*b**(-p-3)/((2-q/(b*b))**2*(p+3))
            lower = F(w['weighted_BV_lower_exact'])
            upper = F(w['weighted_upper_exact'])
            rounded_remainder = F(w['weighted_reflection_error_upper_exact'])
            checks[f'exact_tail_witness_k{k}_ell{ell}'] = (
                b*b > q and F(w['q_exact']) == q and
                upper >= unity and rounded_remainder >= remainder and
                F(0) <= lower <= max(F(0), unity-remainder) and lower <= upper)
            sum_lo += lower; sum_hi += upper; witness_count += 1
        bound = moment['BV_retained_channel_high_frequency_bound']
        lo, hi = F(bound['lower_exact']), F(bound['upper_exact'])
        factor = F(k*k, 2*4**k)
        checks[f'exact_normalized_tail_sum_k{k}'] = lo <= factor*sum_lo/pi_hi and hi >= factor*sum_hi/pi_lo and lo >= 0 and hi >= lo
        tail_summaries.append({'k':k, 'lower_display':float(lo), 'upper_display':float(hi), 'width_display':float(hi-lo)})
    checks['full_certificate_not_overstated'] = response['complete_integral_certificate'] is False and controls['schwarzschild_R2_independently_certified'] is False
    checks['no_new_scattering_solver_run'] = response['scattering_runs'] == 0
    checks['no_physical_ftl_claim'] = all(x['physical_ftl_demonstrated'] is False for x in (response, source, controls, source['covariant_field_certificate']))
    final_energy = source['energy_records'][-1]
    review = {
        'review_id':'SWG-PUBLISHED-EVIDENCE-PORTABILITY-20261213',
        'reviewed_at':datetime.now(timezone.utc).isoformat(),
        'reviewer':'Published artifact consistency checker; no new scientific review',
        'independence':'Published artifact consistency only. No current live-ledger proof, new independent scientific review, fresh scattering solve or model rerun. Earlier mathematical scope judgments are retained as context.',
        'reviewed_findings':['SWG-F-0005','SWG-F-0006'],
        'verdict':'PUBLISHED_ARTIFACT_CONSISTENCY_PASS_WITH_SCOPE_LIMITS' if all(checks.values()) else 'BLOCKED_REVIEW_CHECK_FAILURE',
        'blocking_defects':[] if all(checks.values()) else [k for k,v in checks.items() if not v],
        'source_files':source_files,
        'output_files':output_files,
        'verifier_source_sha256':sha(Path(__file__)),
        'checks':checks,
        'exact_tail_witnesses_verified':witness_count,
        'retained_channel_high_frequency_intervals':tail_summaries,
        'executed_model_assertions':{'controls':8, 'mechanical':18, 'covariant':4},
        'reviewer_additional_scattering_or_model_runs':0,
        'inherited_mathematical_review_scope':[
            'Linear interpolant integrals are exact rational integrals of the declared stored binary64 surrogate, with outward dyadic rounding; they do not enclose the unknown true response between samples.',
            'Boonserm-Visser v2 Eq15/24 applicability checked against the positive single-peak spin2 Schwarzschild potential. Q=ell(ell+1)/27 is a valid upper peak bound in x=GM*omega/c^3 units. The integrated high-frequency reflection bound has exponent -p-3 and denominator p+3.',
            'Normalized prefactor k^2/(2*pi*4^k), the channel weights and fitted Hurwitz-zeta exponents are consistent. The fitted infinite-channel tail is explicitly uncertified.',
            'Two independent ports prevent counting one-port reradiation as intrinsic absorption. The rational energy and transverse momentum identities retain both finite moving support and prepared source.',
            'Finite strings are used only before endpoint interaction; frequency-domain scattering uses a separately labeled ideal half-line model.',
            'The covariant four-scalar stress/divergence/null-energy identities have the correct signs for signature(-+++). Minimal canonical characteristics are metric-null; field role labels do not identify a real elastic material.',
            'The NEC exclusion is restricted to classical minimally coupled canonical scalar sources matched to a pointwise NEC-violating target under the same gravitational assumptions.'
        ],
        'required_limits':[
            'Only published record consistency is checked. Recorded timestamps and archived ledgers do not independently attest present live-machine state.',
            'The complete Schwarzschild integrals and R2>1 robustness remain UNCERTIFIED. Missing validated ODE, horizon/outer-boundary, interpolation, low-frequency and infinite partial-wave remainder bounds cannot be replaced with zero.',
            'The certified retained-channel high-frequency intervals are mathematically valid but broad; their width is not the measured actual error of the original quadrature.',
            'The conditional1% moment-error target is sufficient for a sign margin, but no1% error bound has been established for the actual integrals.',
            'Source energy closure is a reduced transverse-mechanical result; full3D longitudinal stresses, measured constitutive data, bounded actuator reachability, reset/shutdown, heat, nonlinear behavior and gravitational response remain open.',
            'At60s about39.29% of initial energy remains locally stored; conservation success is not a completed shutdown or cycle.',
            'Exact causal zeros follow an analytic retarded characteristic solution; they are not a physical transport measurement or a repair of the historical QNM failure.',
            'The complete covariant scalar field model is a separate theoretical class, not the mechanical apparatus stress tensor. It exchanges energy conservatively and is not an identified irreversible thermal bath.',
            'W1, LOCAL-PUMP and the original initial-suite attempt states are not advanced by these results.',
            'This review does not supply signed CI admission, GitHub merge evidence or a production deployment.'
        ],
        'source_energy_at_60s':{
            'local_J':final_energy['local_energy_J'],
            'outgoing_measurement_J':final_energy['outgoing_measurement_energy_J'],
            'reservoir_J':final_energy['reservoir_energy_J'],
            'local_fraction':final_energy['local_energy_J']/source['initial_energy_J']
        },
        'physical_ftl_demonstrated':False,
    }
    args.output.write_text(json.dumps(review,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'verdict':review['verdict'], 'checks':len(checks), 'all_pass':all(checks.values()), 'tail_witnesses':witness_count, 'sha256':sha(args.output)}))
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == '__main__':
    main()
