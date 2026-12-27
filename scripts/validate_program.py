#!/usr/bin/env python3
"""Check catalogue/result/provenance consistency without rerunning research."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from validate_finding import validate_file, ValidationError
from validate_finding import _url as check_source_url
sys.path.insert(0, str(ROOT / 'scripts'))
from check_lean import check as check_lean
from check_english import violations as language_violations


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load(relative):
    path = (ROOT / relative).resolve(strict=True)
    path.relative_to(ROOT)
    require(path.stat().st_size <= 8 * 1024 * 1024, 'Oversized programme file')
    return json.loads(path.read_text(encoding='utf-8'), parse_constant=lambda _: (_ for _ in ()).throw(ValueError('Nonfinite JSON')))


def sha(relative):
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


# Reviewed active runner: the minimal child environment of #15 plus the reservoir and angular campaigns.
# Every earlier receipt is checked against its own archived runner.
CURRENT_WRAPPER = '99a43bf82924a985d0318e2649a5b45e53695430b4197aa0158e447d030ec2ea'


def check_current_wrapper():
    require(sha('scripts/reproduce.py') == CURRENT_WRAPPER,
            'Current wrapper changed; review its isolation before updating this pin')


def check_receipt_sources(receipt):
    """Match the initial run to 5098454 and check the hardened #15 wrapper separately."""
    require(sha('results/integration_run_receipt.json') ==
            'd644720e2989322c8697c0570341667877cd90bccf529d0c8905271efeb3325c',
            'Initial receipt changed')
    check_current_wrapper()
    for file in receipt['code_files']:
        path = file['path']
        if path == 'scripts/reproduce.py':
            # Inert historical evidence only. Never import or execute the archived runner.
            path = 'reviews/initial-wrapper.txt'
        require(file['sha256'] == sha(path), 'Receipt source hash mismatch: ' + path)


def verify_receipt(receipt, result_directory, historical_initial=False, historical_response=False, historical_vehicle=False, historical_shell=False, historical_collective=False, historical_six=False, historical_material=False, historical_reservoir=False, historical_angular=False):
    """Verify executed versions against explicitly pinned historical archives.

    Old results retain their original receipt and byte-identical wrapper.
    The active wrapper is pinned separately by check_current_wrapper().
    This is versioned provenance, never an exception to hash verification.
    """
    require(receipt['status'] == 'succeeded' and receipt['exit_code'] == 0,
            'Integration run did not succeed')
    require(sum((historical_initial, historical_response, historical_vehicle, historical_shell, historical_collective, historical_six, historical_material, historical_reservoir, historical_angular)) <= 1, 'Ambiguous historical identity')
    if historical_angular:
        require(receipt.get('campaign') == 'elastic-angular-20261224', 'Wrong historical angular campaign')
        require(sum(f['path'] == 'scripts/reproduce.py' for f in receipt['code_files']) == 1,
                'Missing or duplicate historical angular wrapper')
    if historical_reservoir:
        require(receipt.get('campaign') == 'reservoir-20261224', 'Wrong historical reservoir campaign')
        require(sum(f['path'] == 'scripts/reproduce.py' for f in receipt['code_files']) == 1,
                'Missing or duplicate historical reservoir wrapper')
    if historical_material:
        require(receipt.get('campaign') == 'material-20261223', 'Wrong historical material campaign')
        require(sum(f['path'] == 'scripts/reproduce.py' for f in receipt['code_files']) == 1,
                'Missing or duplicate historical material wrapper')
    if historical_six:
        require(receipt.get('campaign') == 'six-20261223', 'Wrong six campaign')
        require(sum(f['path'] == 'scripts/reproduce.py' for f in receipt['code_files']) == 1,
                'Missing or duplicate six wrapper')
    if historical_collective:
        require(receipt.get('campaign') == 'collective-100k-20261222', 'Wrong historical collective campaign')
        require(sum(f['path'] == 'scripts/reproduce.py' for f in receipt['code_files']) == 1,
                'Missing or duplicate historical collective wrapper')
    if historical_shell:
        require(receipt.get('campaign') == 'shell-slice-20261222', 'Wrong historical shell campaign')
        require(sum(f['path'] == 'scripts/reproduce.py' for f in receipt['code_files']) == 1,
                'Missing or duplicate historical shell wrapper')
    if historical_vehicle:
        require(receipt.get('campaign') == 'vehicle-v2-execution-20261213', 'Wrong historical vehicle campaign')
        require(sum(f['path'] == 'scripts/reproduce.py' for f in receipt['code_files']) == 1,
                'Missing or duplicate historical vehicle wrapper')
    if historical_response:
        require(receipt.get('campaign') == 'response-source-20261213', 'Wrong historical response campaign')
    for file in receipt['code_files']:
        path = file['path']
        if historical_angular and path == 'scripts/reproduce.py':
            require(file['sha256'] == '99a43bf82924a985d0318e2649a5b45e53695430b4197aa0158e447d030ec2ea',
                    'Unexpected historical angular wrapper identity')
            path = 'results/elastic-angular-20261224/reproduce.py.txt'
        if historical_reservoir and path == 'scripts/reproduce.py':
            require(file['sha256'] == 'a8ba79e0da9e8f02db81548e697f051132ce2baa4770f06315fdec55c33b7da3',
                    'Unexpected historical reservoir wrapper identity')
            path = 'results/reservoir-20261224/reproduce.py.txt'
        if historical_material and path == 'scripts/reproduce.py':
            require(file['sha256'] == 'c2fc7146b46117b86b534bdd8263a4f15bfb04df45e5cc6a8c102a599f938fe2',
                    'Unexpected historical material wrapper identity')
            path = 'results/material-20261223/reproduce.py.txt'
        if historical_six and path == 'scripts/reproduce.py':
            require(file['sha256'] == '686a2baa221cbb050950c7445185b8b1e6072f359b4ed6ff39dd3c5f191d596c', 'Wrong archive')
            path = 'results/six-20261223/reproduce.py.txt'
        if historical_collective and path == 'scripts/reproduce.py':
            require(file['sha256'] == '932e5acd1cad0411c1ebf225cc88bcfbdc543d8f9c2e2f651c7eaecf801d6ee5',
                    'Unexpected historical collective wrapper identity')
            path = 'results/collective-100k-20261222/reproduce.py.txt'
        if historical_shell and path == 'scripts/reproduce.py':
            require(file['sha256'] == 'bcebf782dd9666df6aa589b2d35b4e262241678f858e6c15ea1d2bba4c7c16b6',
                    'Unexpected historical shell wrapper identity')
            path = 'results/shell-slice-20261222/reproduce.py.txt'
        if historical_initial and path == 'scripts/reproduce.py':
            require(file['sha256'] == '23c6ff7ed7093d96da31651561a9471f7c3ea6bb3899e5806fc333ac877e17a8',
                    'Unexpected historical wrapper identity')
            path = 'results/initial-20261212/reproduce.py.txt'
        if historical_vehicle and path == 'scripts/reproduce.py':
            require(file['sha256'] == '45336ec600673591c10794bd70e0ebdc3cabe2308f30459af16994d3cdeaf341',
                    'Unexpected historical vehicle wrapper identity')
            path = 'results/vehicle-v2-execution-20261213/reproduce.py.txt'
        if historical_response and path == 'scripts/reproduce.py':
            require(file['sha256'] == 'ff945034c20575d1e5c53b6b7e2382574979595d11b76558a10ea1f0d9ff64de',
                    'Unexpected historical response wrapper identity')
            path = 'results/response-source-20261213/reproduce.py.txt'
        require(file['sha256'] == sha(path), 'Receipt source hash mismatch: ' + path)
    for suite in receipt['suites']:
        require(suite['status'] == 'succeeded', 'Suite did not succeed')
        require(suite['output_sha256'] == sha(result_directory + '/' + Path(suite['output']).name),
                'Published output differs from execution')



def verify_shell_studies():
    """Verify the published chain offline. Nothing from a submission is run."""
    from agent_tasks import load_index, validate
    folder = 'results/shell-slice-20261222'
    registration = folder + '/PREREGISTRATION.json'
    require(sha(registration) == '616b222010595dc9284526cb0d1fd36bbf06c21dca6c9438405398f2a83a96ed',
            'Registration differs from public freeze 42094d87')
    plan = load(registration)
    receipt = load(folder+'/run_receipt.json')
    require(sha(folder+'/run_receipt.json') == '056a044fadf0ecffde6f545f2424ab4051baf89a527ba4a370bf25f06c9a1935',
            'Run record differs from e84bb469')
    require(load(folder+'/attempts.json') == {'schema_version':1, 'attempts':[receipt]},
            'Ledger differs from single published attempt')
    require(receipt['campaign'] == plan['campaign'] == 'shell-slice-20261222'
            and receipt['attempt'] == 1 and receipt['repair_reason'] is None
            and plan['registered_at'] <= '2026-12-22T17:45:17Z' < receipt['started_at'] <= receipt['finished_at'],
            'Attempt identity or registration order')
    entries = receipt['code_files']
    digest = hashlib.sha256(json.dumps(entries,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    require(entries == plan['code_and_input_files'] and digest == plan['scientific_code_digest'] == receipt['code_digest'],
            'Registered code changed')
    verify_receipt(receipt,folder,historical_shell=True)
    for ledger, archive in [('run-output/attempts.json', 'results/response-source-20261213/initial_attempts_preserved.json'),
                            ('run-output/campaign-response-source-20261213/attempts.json', 'results/response-source-20261213/attempts.json'),
                            ('run-output/campaign-vehicle-v2-execution-20261213/attempts.json', 'results/vehicle-v2-execution-20261213/attempts.json')]:
        require(sha(archive) == plan['historical_ledgers'][ledger], 'Historical ledger drift')
    counts = {}
    for i, (spec, run, n) in enumerate(zip(plan['suites'], receipt['suites'], (5,10,6), strict=True), 11):
        name = spec['name']
        path = folder+'/'+spec['output']
        require(run['name'] == name and run['script'] == spec['script'] and run['exit_code'] == 0
                and run['timeout_seconds'] == spec['maximum_seconds'] == 30
                and run['output'] == receipt['output_dir']+'/'+spec['output'], 'Unexpected suite')
        item = load(path)
        require(item['study'] == name and item['campaign'] == plan['campaign']
                and item['protocol_sha256'] == sha(plan['protocol'])
                and item['physical_ftl_demonstrated'] is False and item['physical_measurements'] == 0,
                'Wrong protocol or claim')
        require(len(item['controls']) == n and all(x is True for x in item['controls'].values()), 'Control failure')
        counts[name] = n
        fid = f'SWG-F-{i:04d}'
        finding = load(f'findings/{fid}.json')
        require(finding['finding_id'] == fid and finding['method']['command'] == plan['command']
                and (path,run['output_sha256']) in {(o['path'],o['sha256']) for o in finding['outputs']},
                'Wrong finding linkage')
        require(finding['result_status'] == ('negative' if name == 'cavity' else 'replication'),
                'Wrong study disposition')
    return counts, len(validate(load_index()))



def verify_collective():
    """Bind all published pairs to the one pre-registered source and receipt."""
    import check_collective as c
    folder = c.FOLDER
    reg = folder + '/PREREGISTRATION.json'
    receipt = folder + '/run_receipt.json'
    require(sha(reg) == '8fb48428251e74e97e47ce400562eedcaa9ae956fbf56b75ed8bed7c1989a513',
            'Registration differs from 9c4d6bf0')
    require(sha(receipt) == 'af1cbe30ae571c0872b48eed84426342642863bde891a8041999355e5f1c0373',
            'Receipt differs from 970af3cd')
    plan, run = load(reg), load(receipt)
    require(plan['registered_at'] < '2026-12-22T18:09:07Z' < run['started_at'] <= run['finished_at']
            and run['attempt'] == 1 and run['repair_reason'] is None
            and load(folder+'/attempts.json') == {'schema_version':1,'attempts':[run]},
            'Registration order or ledger drift')
    entries = run['code_files']
    digest = hashlib.sha256(json.dumps(entries,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    require(entries == plan['code_and_input_files'] and digest == run['code_digest'] == plan['scientific_code_digest'],
            'Changed code')
    verify_receipt(run, folder, historical_collective=True)
    # Retain the active-wrapper integrity check as well as the historical one.
    check_current_wrapper()
    for path, target in plan['historical_ledgers'].items():
        archive = ('results/response-source-20261213/initial_attempts_preserved.json'
                   if path == 'run-output/attempts.json' else path.replace('run-output/campaign-', 'results/'))
        require(sha(archive) == target, 'Historical ledger drift')
    data = c.read()
    require(data['campaign'] == plan['campaign'] == run['campaign'] == 'collective-100k-20261222'
            and data['protocol_sha256'] == sha(plan['protocol'])
            and run['suites'][0]['output_sha256'] == c.SHA, 'Wrong study')
    for fid in ('0014','0015','0016'):
        finding = load('findings/SWG-F-'+fid+'.json')
        links = {item['path']:item['sha256'] for item in finding['outputs']}
        require(finding['finding_id'] == 'SWG-F-'+fid and finding['claim_level'] == 'toy_model'
                and finding['result_status'] == ('negative' if fid == '0016' else 'positive')
                and links.get('docs/COLLECTIVE_PROOFS.md') == sha('docs/COLLECTIVE_PROOFS.md'),
                'Wrong claim or proof')
        if fid != '0016':
            require(links.get(c.OUTPUT) == c.SHA and finding['method']['command'] == plan['command'],
                    'Missing transcript binding')
    return c.audit(data)


def verify_six():
    """No replay. Bind the release to the preregistered source, ledger and six dispositions."""
    folder = 'results/six-20261223/'
    reg, evidence = folder+'PREREGISTRATION.json', folder+'run_receipt.json'
    require(sha(reg)=='81d7b4858fd00fc0465a0f790a8d6222d072c0376967587af685a1d939676391'
            and sha(evidence)=='a4e1b85ce2b2c5146aabbfee71e08c05deff8878eb576a2aa90d6adf0cff2fb3',
            'Original registration or receipt differs')
    plan, receipt = load(reg), load(evidence)
    require(plan['registered_at'] < '2026-12-23T06:34:17Z' < receipt['started_at'] <= receipt['finished_at']
            and load(folder+'attempts.json') == {'schema_version':1,'attempts':[receipt]}
            and receipt['attempt']==1 and receipt['repair_reason'] is None, 'Six-priority history')
    entries = receipt['code_files']
    digest = hashlib.sha256(json.dumps(entries,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    require(entries == plan['code_and_input_files'] and digest == receipt['code_digest'] == plan['scientific_code_digest'],
            'Changed six-priority source')
    verify_receipt(receipt,folder[:-1],historical_six=True)
    check_current_wrapper()
    for key, target in plan['historical_ledgers'].items():
        archive = ('results/response-source-20261213/initial_attempts_preserved.json'
                   if key == 'run-output/attempts.json' else key.replace('run-output/campaign-', 'results/'))
        require(sha(archive)==target,'Earlier ledger changed')
    output = folder+'six.json'
    result = load(output)
    require(result['campaign']==receipt['campaign']==plan['campaign']=='six-20261223'
            and result['protocol_sha256']==sha(plan['protocol'])
            and result['new_laboratory_trials']==0 and result['physical_ftl_demonstrated'] is False,
            'Invalid scope or source')
    studies = result['studies']
    counts = dict(time=8,geometry=22,source=4,stability=7,replication=4,metrology=5)
    require(set(studies)==set(counts) and studies['replication']['independent_external_replication'] is False
            and studies['metrology']['new_measurements']==0, 'Scope drift')
    for num,(name,count) in enumerate(counts.items(),17):
        checks = studies[name]['controls']
        require(len(checks)==count and all(x is True for x in checks.values()),'Control failure '+name)
        fid = f'SWG-F-{num:04d}'
        item = load('findings/'+fid+'.json')
        links = {a['path']:a['sha256'] for a in item['outputs']}
        require(item['finding_id']==fid and item['method']['command']==plan['command']
                and links.get(output)==sha(output) and links.get('docs/SIX_METHODS.md')==sha('docs/SIX_METHODS.md')
                and item['result_status']=={21:'positive',22:'replication'}.get(num,'negative')
                and item['claim_level']==('numerical_replication' if num==22 else 'toy_model'),
                'Wrong evidence or disposition '+fid)
    return counts


def verify_material():
    """Verify recorded outputs and decisions without running a research script."""
    folder = 'results/material-20261223/'
    reg, evidence = folder+'PREREGISTRATION.json', folder+'run_receipt.json'
    require(sha(reg)=='508c13defbad2a32ce99930afe8288315f53be28ef8b961aba8b8cbb840c65e6'
            and sha(evidence)=='a927ee8091af3755eae5363106e58323a82f525767dcd72f3626d895ca1d9099',
            'Material registration or receipt differs')
    plan, receipt = load(reg), load(evidence)
    require(plan['registered_at'] < '2026-12-23T14:28:34Z' < receipt['started_at'] <= receipt['finished_at']
            and load(folder+'attempts.json') == {'schema_version':1,'attempts':[receipt]}
            and receipt['attempt']==1 and receipt['repair_reason'] is None, 'Material history')
    entries = receipt['code_files']
    digest = hashlib.sha256(json.dumps(entries,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    require(entries == plan['code_and_input_files'] and digest == receipt['code_digest'] == plan['scientific_code_digest'],
            'Material source changed')
    verify_receipt(receipt,folder[:-1],historical_material=True)
    check_current_wrapper()
    for key, target in plan['historical_ledgers'].items():
        archive = ('results/response-source-20261213/initial_attempts_preserved.json'
                   if key == 'run-output/attempts.json' else key.replace('run-output/campaign-', 'results/'))
        require(sha(archive)==target,'Earlier ledger changed')
    output = folder+'material.json'
    data, p = load(output), load(plan['protocol'])
    require(data['campaign']==receipt['campaign']==plan['campaign']=='material-20261223'
            and data['protocol_sha256']==sha(plan['protocol']) and data['measurements']==0
            and data['physical_ftl_demonstrated'] is False and data['nonspherical_modes'] is False,
            'Invalid scope or source')
    require(len(data['checks'])==len(data['controls'])==5 and all(v is True for v in data['checks'].values()),
            'Missing or failed controls')
    models = data['models']
    require([(r['eta'],r['e'],r['frequency']) for r in models] ==
            [(s,e,t) for s in p['eta'] for e in p['e'] for t in p['frequencies']], 'Missing parameter set')
    for row in models:
        cases = row['cases']
        require([case['kick'] for case in cases]==p['seeds'], 'Missing kick')
        for case in cases:
            grids = case['grids']
            require([g['n'] for g in grids]==p['steps_per_unit'] and case['resolved'] is True
                    and all(g['status']==case['status'] for g in grids), 'Grid mismatch')
            fine = grids[-1]
            require(max(fine[k] for k in ('mass_error','work_error','junction_error'))<1e-7
                    and case['grid_deltas'][1]<1e-5, 'Numerical uncertainty')
            for g in grids:
                done = g['status']=='finished'
                require(done == (g['max_abs_displacement']<0.05) and (not done or g['time']==p['end'])
                        and min(g['min_DEC'],g['min_SEC'])>=0, 'Wrong exit')
        ref = cases[0]['grids']
        require(row['starts'] is all(abs(g['acceleration0'])<1e-12 and g['samples']['1'][0]<1-1e-9 for g in ref)
                and row['bounded_triple'] is (row['starts'] and all(c['status']=='finished' for c in cases))
                and row['returns'] is all(g['status']=='finished' and abs(g['final_state'][0]-1)<1e-5
                                          and abs(g['final_state'][1])<1e-5 for g in ref), 'Decision drift')
    for num,status in [(23,'positive'),(24,'negative')]:
        finding = load(f'findings/SWG-F-{num:04d}.json')
        links = {a['path']:a['sha256'] for a in finding['outputs']}
        require(finding['result_status']==status and finding['claim_level']=='toy_model'
                and finding['method']['command']==plan['command'] and links.get(output)==sha(output)
                and links.get('docs/MATERIAL_DYNAMICS.md')==sha('docs/MATERIAL_DYNAMICS.md'), 'Material claim drift')
    return {k:sum(m[k] for m in models) for k in ('starts','bounded_triple','returns')}



def verify_reservoir():
    """Recompute the registered MAT-02 decisions from saved endpoints. Nothing is integrated."""
    folder = 'results/reservoir-20261224/'
    reg, evidence = folder+'PREREGISTRATION.json', folder+'run_receipt.json'
    require(sha(reg) == '6c34873b1728cff190f40a32add98ac8842d021aece573c27ae0b9184eb93841'
            and sha(evidence) == '22cd943cbd24c9d351ff487cbcf42f509fcb4df9933a1978ebf414b0e7148b00',
            'Reservoir registration or receipt differs')
    plan, receipt = load(reg), load(evidence)
    require(plan['registered_at'] < '2026-12-24T22:05:43Z' < receipt['started_at'] <= receipt['finished_at']
            and load(folder+'attempts.json') == {'schema_version': 1, 'attempts': [receipt]}
            and receipt['attempt'] == 1 and receipt['repair_reason'] is None, 'Reservoir history')
    entries = receipt['code_files']
    digest = hashlib.sha256(json.dumps(entries, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    require(entries == plan['code_and_input_files'] and digest == receipt['code_digest'] == plan['scientific_code_digest'],
            'Reservoir source changed')
    verify_receipt(receipt, folder[:-1], historical_reservoir=True)
    check_current_wrapper()
    for key, target in plan['historical_ledgers'].items():
        archive = ('results/response-source-20261213/initial_attempts_preserved.json'
                   if key == 'run-output/attempts.json' else key.replace('run-output/campaign-', 'results/'))
        require(sha(archive) == target, 'Earlier ledger changed')
    output = folder+'reservoir.json'
    data, p = load(output), load(plan['protocol'])
    require(data['campaign'] == receipt['campaign'] == plan['campaign'] == 'reservoir-20261224'
            and data['protocol_sha256'] == sha(plan['protocol']) and data['measurements'] == 0
            and data['physical_ftl_demonstrated'] is False and data['nonspherical_modes'] is False,
            'Invalid scope or source')
    require(set(data['checks']) == set(p['controls']) == set(data['controls'])
            and all(value is True for value in data['checks'].values()), 'Missing or failed controls')
    rows = data['models']
    expected = [(eta, e, chi, kick) for eta in p['eta'] for e in p['e'] for _ in p['frequencies']
                for chi in p['chi'] for kick in p['seeds'][str(chi)]]
    require([tuple(r['parameters'][k] for k in ('eta', 'e', 'chi', 'kick')) for r in rows] == expected,
            'Missing trajectory')
    counts = dict(settled=0, returned=0, exits=0)
    for row in rows:
        grids, target = row['grids'], row['predicted_radius']
        require([g['n'] for g in grids] == p['steps_per_unit'] and row['valid'] is True
                and all(g['status'] == row['status'] for g in grids)
                and max(max(g['errors'].values()) for g in grids[-1:]) < 1e-7 and max(row['grid_deltas']) < 1e-6
                and grids[-1]['largest_heat_decrease'] <= 0, 'Numerical uncertainty')
        for g in grids:
            finished = g['status'] == 'finished'
            require(finished == (g['max_abs_displacement'] < p['band']) and (not finished or g['time'] == p['end'])
                    and min(g['min_DEC'], g['min_SEC']) >= 0, 'Wrong exit')

        def rests(radius, tolerance):
            return row['status'] == 'finished' and radius is not None and all(
                abs(g['final_state'][0]-radius) < tolerance and abs(g['final_state'][1]) < tolerance for g in grids)
        require(row['settled'] is rests(target, 1e-6) and row['returned'] is rests(1, 1e-5), 'Decision drift')
        require(row['settled'] is (row['status'] == 'finished')
                and row['returned'] is (row['settled'] and row['parameters']['chi'] == 1), 'Verdict drift')
        counts['settled'] += row['settled']
        counts['returned'] += row['returned']
        counts['exits'] += row['status'] == 'radius_exit'
    verdict = data['decision']
    require(verdict['H1'] == verdict['H2'] == 'supported' and verdict['unresolved'] == 0
            and all(verdict[k] == value for k, value in counts.items())
            and counts['settled']+counts['exits'] == len(rows), 'Registered verdict drift')
    for num, status in [(25, 'positive'), (26, 'negative')]:
        finding = load(f'findings/SWG-F-{num:04d}.json')
        links = {a['path']: a['sha256'] for a in finding['outputs']}
        require(finding['result_status'] == status and finding['claim_level'] == 'toy_model'
                and finding['method']['command'] == plan['command'] and links.get(output) == sha(output)
                and links.get('docs/RESERVOIR_DYNAMICS.md') == sha('docs/RESERVOIR_DYNAMICS.md'), 'Reservoir claim drift')
    return counts


def verify_angular():
    """Recompute the registered MAT-04 decisions from the saved determinants. No equation is integrated."""
    folder = 'results/elastic-angular-20261224/'
    reg, evidence = folder+'PREREGISTRATION.json', folder+'run_receipt.json'
    require(sha(reg) == 'd0c95c8a6eb99b083545614c0b3065d1ca7b3079661a8ee6f64756c10f852d97'
            and sha(evidence) == '74e7934def7c2340078ed273ce51ad6dcddc14b9b37f60c1a66e0a5ba1a46f48',
            'Angular registration or receipt differs')
    plan, receipt = load(reg), load(evidence)
    require(plan['registered_at'] < '2026-12-24T23:12:19Z' < receipt['started_at'] <= receipt['finished_at']
            and load(folder+'attempts.json') == {'schema_version': 1, 'attempts': [receipt]}
            and receipt['attempt'] == 1 and receipt['repair_reason'] is None, 'Angular history')
    entries = receipt['code_files']
    digest = hashlib.sha256(json.dumps(entries, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    require(entries == plan['code_and_input_files'] and digest == receipt['code_digest'] == plan['scientific_code_digest'],
            'Angular source changed')
    verify_receipt(receipt, folder[:-1], historical_angular=True)
    check_current_wrapper()
    for key, target in plan['historical_ledgers'].items():
        archive = ('results/response-source-20261213/initial_attempts_preserved.json'
                   if key == 'run-output/attempts.json' else key.replace('run-output/campaign-', 'results/'))
        require(sha(archive) == target, 'Earlier ledger changed')
    output = folder+'angular.json'
    data, p = load(output), load(plan['protocol'])
    require(data['campaign'] == receipt['campaign'] == plan['campaign'] == p['campaign']
            and data['physical_ftl_demonstrated'] is False, 'Invalid angular scope')
    require(set(data['controls']) == set(p['control_rules']) and data['controls_pass'] is True
            and all(c['passed'] is True for c in data['controls'].values()), 'Missing or failed angular controls')
    walls = data['walls']
    require([(w['relaxed_ratio'], w['poisson']) for w in walls] ==
            [(a, b) for a in p['ratios'] for b in p['poisson']], 'Missing wall')
    for wall in walls:
        grids = wall['grids']
        require([g['steps'] for g in grids] == p['steps'] and min(wall['start_energies'].values()) > 0
                and wall['slowest_wave_speed2'] > 0, 'Incomplete wall')
        for g in grids:
            require([row['l'] for row in g['orders']] == p['orders'] and len(g['compactness']) == p['points']
                    and abs(g['compactness'][-1]-p['end']) < 1e-4, 'Missing order or path')
            for row in g['orders']:
                D, C = row['determinant'], g['compactness']
                changes = [i for i in range(len(D)-1) if D[i]*D[i+1] < 0]
                require(len(D) == p['points'] and len(changes) == len(row['zeros']) and row['touches'] == []
                        and all(C[i] <= z <= C[i+1] for i, z in zip(changes, row['zeros'])), 'Zero mode drift')
        for rows in zip(*(g['orders'] for g in grids)):
            require(len({len(row['zeros']) for row in rows}) == 1 and
                    all(abs(a/b-1) < p['grid_tolerance'] for a, b in zip(rows[-2]['zeros'], rows[-1]['zeros'])),
                    'Grids disagree')
        first = [(row['zeros'][0], row['l']) for row in grids[-1]['orders'] if row['zeros']]
        require(wall['valid'] is True and wall['disposition'] == ('rejected' if first else 'no_mode_found')
                and (not first or (wall['first_zero']['compactness'], wall['first_zero']['l']) == min(first)),
                'Angular decision drift')
    require(all(w['disposition'] == 'rejected' for w in walls)
            and data['verdicts'] == {'H1': 'supported', 'H2': 'rejected'}, 'Registered angular verdict drift')
    finding = load('findings/SWG-F-0029.json')
    links = {a['path']: a['sha256'] for a in finding['outputs']}
    require(finding['result_status'] == 'negative' and finding['claim_level'] == 'toy_model'
            and finding['method']['command'] == plan['command'] and links.get(output) == sha(output)
            and links.get('docs/ELASTIC_ANGULAR.md') == sha('docs/ELASTIC_ANGULAR.md'), 'Angular claim drift')
    return {'rejected': len(walls)}


def verify_beyond_spacetime(plan, experiment_ids):
    """Check the daily allocation and public task references offline."""
    require(isinstance(plan, dict) and plan.get('schema_version') == '1.0'
            and plan.get('programme') == 'Beyond Spacetime', 'Unknown Beyond Spacetime plan')
    for field, expected in (('owner_issue', 5), ('daily_share_percent', 30),
                            ('existing_programme_share_percent', 70), ('daily_planning_units', 10)):
        require(type(plan.get(field)) is int and plan[field] == expected,
                f'Beyond Spacetime requires {field} = {expected}')

    issues = {f'BS-{i:02}': issue for i, issue in enumerate(range(29, 37), 1)}
    known_experiments = set(experiment_ids)
    tasks = plan.get('tasks')
    require(isinstance(tasks, list) and len(tasks) == len(issues), 'Expected eight Beyond Spacetime tasks')
    for task in tasks:
        require(isinstance(task, dict), 'Beyond Spacetime task must be an object')
        name = task.get('id')
        require(isinstance(name, str) and name in issues, 'Unknown or duplicate Beyond Spacetime task')
        require(type(task.get('issue')) is int and task['issue'] == issues.pop(name),
                f'{name}: wrong GitHub issue')
        require(task.get('priority') in ('P0', 'P1', 'P2'), f'{name}: invalid priority')
        for field in ('title', 'status', 'question', 'method', 'control', 'rejection', 'lean_target', 'limits'):
            require(isinstance(task.get(field), str) and task[field].strip(), f'{name}: missing {field}')
        for field in ('related_experiments', 'sources'):
            refs = task.get(field)
            require(isinstance(refs, list) and refs and all(isinstance(r, str) for r in refs)
                    and len(refs) == len(set(refs)), f'{name}: invalid or duplicate {field}')
        require(set(task['related_experiments']) <= known_experiments, f'{name}: unknown experiment')
        for source in task['sources']:
            check_source_url(source, f'{name} source')

    units = plan['daily_planning_units']
    return {'tasks': len(tasks), 'daily_planning_units': units,
            'beyond_spacetime_units': units * plan['daily_share_percent'] // 100,
            'existing_programme_units': units * plan['existing_programme_share_percent'] // 100}


def main():
    language_errors = list(language_violations(ROOT))
    require(not language_errors, 'English working language required. ' + ' | '.join(language_errors[:20]))
    register = load('data/experiments.json')
    entries = register['experiments']
    ids = [e['id'] for e in entries]
    require(ids == [f'E{i:03}' for i in range(1, 101)], 'Exactly E001..E100, ordered and unique, are required')
    beyond = verify_beyond_spacetime(load('data/beyond-spacetime.json'), ids)
    source_registry = load('data/sources.json')['sources']
    source_ids = {s['id'] for s in source_registry}
    require(len(source_ids) == len(source_registry), 'Duplicate source ID')
    graph = {e['id']: e['dependencies'] for e in entries}
    visited, active = set(), set()

    def visit(identifier):
        require(identifier in graph, 'Dependency references an absent experiment')
        require(identifier not in active, 'Cyclic dependency graph')
        if identifier in visited:
            return
        active.add(identifier)
        for dependency in graph[identifier]:
            visit(dependency)
        active.remove(identifier)
        visited.add(identifier)

    for identifier in ids:
        visit(identifier)
    executed = []
    for e in entries:
        for field in ('title_en', 'question', 'method', 'control', 'acceptance', 'stop_rule', 'kind', 'resource_class', 'priority'):
            require(isinstance(e[field], str) and bool(e[field].strip()), f'{e["id"]}: absent protocol field')
        require(e['track'] == (int(e['id'][1:]) - 1) // 10 + 1, 'Wrong track')
        require(e['status'] in {'executed_model', 'proposed'}, 'Unsupported v1 execution state')
        if e['status'] == 'proposed':
            require(e.get('result_ref') is None, 'Proposal has an executed-result binding')
            continue
        executed.append(e['id'])
        require(e['stage'] == 'model_only', 'Executed baseline must remain model only')
        ref = e['result_ref']
        payload = load(ref['path'])
        require(payload.get('physical_FTL_demonstrated') is False, 'Result must not claim physical FTL')
        if 'record_id' in ref:
            matches = [r for r in payload['records'] if r['id'] == ref['record_id']]
            require(len(matches) == 1 and matches[0]['status'] == 'PASS', 'Missing, duplicate or failed linked result')
            for source in matches[0].get('provenance', {}).get('source_ids', []):
                require(source in source_ids, 'Unknown result source ID')
        else:
            cursor = payload
            for token in ref['json_pointer'].strip('/').split('/'):
                cursor = cursor[token.replace('~1', '/').replace('~0', '~')]
            require(bool(cursor), 'Empty linked physics result')
            require(all(payload['checks'].values()), 'A physics assertion failed')
    summary = register['summary']
    require(summary['total'] == len(entries), 'Total summary mismatch')
    require(summary['executed_model'] == len(executed), 'Executed summary mismatch')
    require(summary['proposed'] == len(entries) - len(executed), 'Proposed summary mismatch')
    require(summary['laboratory_experiments'] == 0, 'No laboratory experiments were performed')
    require(register['physical_ftl_demonstrated'] is False and summary['physical_ftl_demonstrated'] is False, 'Invalid physical claim')

    for result, folder, frozen in (
        ('results/trace_results.json', 'experiments/trace', 'frozen_inputs.json'),
        ('results/quantum_baselines.json', 'experiments/quantum', 'frozen_parameters.json'),
    ):
        payload = load(result)
        require(payload['input_sha256'] == sha(f'{folder}/{frozen}'), 'Frozen input hash mismatch')
        for name, digest in payload['code_sha256'].items():
            require(digest == sha(f'{folder}/{name}'), 'Executed implementation hash mismatch')
    receipt = load('results/integration_run_receipt.json')
    check_receipt_sources(receipt)
    verify_receipt(receipt, 'results', historical_initial=True)
    campaign_dir = 'results/response-source-20261213'
    campaign_receipt = load(campaign_dir + '/run_receipt.json')
    require(campaign_receipt.get('campaign') == 'response-source-20261213', 'Wrong follow-up campaign identity')
    verify_receipt(campaign_receipt, campaign_dir, historical_response=True)
    require(load(campaign_dir + '/response_audit.json')['complete_integral_certificate'] is False,
            'Incomplete response certificate must remain explicit')
    tasks = load('data/workpackages/response-source-20261213.json')
    require(tasks['complete_integral_certificate'] is False and tasks['physical_ftl_demonstrated'] is False,
            'Task summary overstates scientific outcome')

    vehicle_dir = 'results/vehicle-v2-execution-20261213'
    vehicle_receipt = load(vehicle_dir + '/run_receipt.json')
    require(vehicle_receipt.get('campaign') == 'vehicle-v2-execution-20261213', 'Wrong vehicle campaign identity')
    verify_receipt(vehicle_receipt, vehicle_dir, historical_vehicle=True)
    expected_suites = ['mission', 'quantum_source', 'trace_latency', 'tail_refinement']
    require([s['name'] for s in vehicle_receipt['suites']] == expected_suites, 'Missing or reordered vehicle suite')
    mission = load(vehicle_dir + '/mission_contract.json')
    quantum = load(vehicle_dir + '/quantum_candidate.json')
    trace = load(vehicle_dir + '/trace_candidate.json')
    tail = load(vehicle_dir + '/tail_refinement.json')
    require(mission['all_checks_passed'] is True and mission['checks_passed'] == mission['checks_total'] == 15,
            'Mission fixture controls failed')
    require(all(r['physical_ftl_demonstrated'] is False for r in mission['records']), 'Synthetic mission promoted to physical evidence')
    require(mission['physical_ftl_demonstrated'] is False and mission['physical_measurements'] == 0, 'Invalid mission physical claim')
    require(quantum['checks_passed'] == quantum['checks_total'] and all(c['passed'] is True for c in quantum['checks']),
            'Quantum model controls failed')
    require(quantum['physical_FTL_demonstrated'] is False and quantum['complete_apparatus_source'] is False
            and quantum['physical_measurements_performed'] is False and quantum['new_anomaly_demonstrated'] is False,
            'Quantum source screen overstates physical result')
    require(trace['controls_passed'] == trace['control_count'] == 14 and trace['fixed_rate_time_records'] == 30
            and all(c['passed'] is True for c in trace['checks']), 'Trace latency controls failed')
    require(trace['physical_ftl_demonstrated'] is False and trace['laboratory_experiment'] is False
            and trace['physical_trace_clock_calibration'] is False, 'Trace screen overstates physical result')
    require(tail['checks_passed'] is True and all(c['passed'] is True for c in tail['checks'])
            and tail['retained_channel_cutoff_witnesses'] == 432, 'Tail refinement controls failed')
    require(tail['complete_integral_certificate'] is False and tail['physical_ftl_demonstrated'] is False
            and tail['scattering_runs'] == 0 and tail['cached_gamma_reintegrations'] == 0,
            'Tail refinement exceeds its proof scope')
    for k in ('1', '2', '3'):
        cases = tail['moments'][k]['cases']
        require([c['cutoff_multiplier'] for c in cases] == [1, 2, 4], 'Wrong tail cutoff scenarios')
        require(all(c['additional_band_integrated'] is False and c['full_current_moment_certified'] is False
                    for c in cases), 'Forecast or partial tail promoted to full integral')
    for payload, protocol in ((mission, 'MISSION_PROTOCOL.json'), (quantum, 'QUANTUM_PROTOCOL.json'),
                              (tail, 'TAIL_PROTOCOL.json')):
        require(payload['protocol_sha256'] == sha('experiments/vehicle_v2/' + protocol), 'Vehicle protocol hash mismatch')
    require(trace['provenance']['protocol_sha256'] == sha('experiments/vehicle_v2/TRACE_PROTOCOL.json'),
            'Trace protocol hash mismatch')

    lean_problems, _ = check_lean()
    require(not lean_problems, 'Lean register: ' + '; '.join(lean_problems))
    findings = sorted((ROOT / 'findings').glob('SWG-F-*.json'))
    require(len(findings) > 0, 'No public finding records')
    validated = [validate_file(path, ROOT)['finding_id'] for path in findings]
    require(len(set(validated)) == len(validated), 'Duplicate finding IDs')
    shell_counts, contributions = verify_shell_studies()
    report = {
        "simulated_pairs_verified": verify_collective(),
        "six_priority_controls": verify_six(),
        "material_models": verify_material(), "reservoir_models": verify_reservoir(),
        "elastic_walls": verify_angular(),
        "shell_slice_controls": shell_counts, "agent_tasks": contributions,
        "beyond_spacetime": beyond,
        'status': 'PASS', 'working_language': 'en', 'experiments': len(entries), 'executed_model': len(executed),
        'proposed': len(entries)-len(executed), 'laboratory_experiments': 0,
        'sources': len(source_registry), 'finding_ids': validated,
        'dependency_graph': 'acyclic', 'result_and_source_hashes': 'verified',
        'physical_ftl_demonstrated': False, 'scientific_truth_certified': False,
        'vehicle_campaign': 'validated_against_historical_wrapper_and_published_outputs',
        'mission_controls': mission['checks_total'], 'quantum_controls': quantum['checks_total'],
        'trace_controls': trace['control_count'], 'tail_controls': len(tail['checks']),
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, KeyError, ValueError, ValidationError) as error:
        print(json.dumps({'status': 'FAIL', 'reason': str(error)}), file=sys.stderr)
        raise SystemExit(1)
