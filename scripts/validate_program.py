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


def verify_receipt(receipt, result_directory, historical_initial=False):
    """Verify executed versions; only the dated original wrapper has an archive.

    Old results retain their original receipt and byte-identical wrapper.
    The current wrapper must separately match the new campaign receipt.
    This is versioned provenance, never an exception to hash verification.
    """
    require(receipt['status'] == 'succeeded' and receipt['exit_code'] == 0,
            'Integration run did not succeed')
    for file in receipt['code_files']:
        path = file['path']
        if historical_initial and path == 'scripts/reproduce.py':
            require(file['sha256'] == '23c6ff7ed7093d96da31651561a9471f7c3ea6bb3899e5806fc333ac877e17a8',
                    'Unexpected historical wrapper identity')
            path = 'results/initial-20261212/reproduce.py.txt'
        require(file['sha256'] == sha(path), 'Receipt source hash mismatch: ' + path)
    for suite in receipt['suites']:
        require(suite['status'] == 'succeeded', 'Suite did not succeed')
        require(suite['output_sha256'] == sha(result_directory + '/' + Path(suite['output']).name),
                'Published output differs from execution')


def main():
    register = load('data/experiments.json')
    entries = register['experiments']
    ids = [e['id'] for e in entries]
    require(ids == [f'E{i:03}' for i in range(1, 101)], 'Exactly E001..E100, ordered and unique, are required')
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
        for field in ('title_nl', 'question', 'method', 'control', 'acceptance', 'stop_rule', 'kind', 'resource_class', 'priority'):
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
    verify_receipt(receipt, 'results', historical_initial=True)
    campaign_dir = 'results/response-source-20261213'
    campaign_receipt = load(campaign_dir + '/run_receipt.json')
    require(campaign_receipt.get('campaign') == 'response-source-20261213', 'Wrong follow-up campaign identity')
    verify_receipt(campaign_receipt, campaign_dir)
    require(load(campaign_dir + '/response_audit.json')['complete_integral_certificate'] is False,
            'Incomplete response certificate must remain explicit')
    tasks = load('data/workpackages/response-source-20261213.json')
    require(tasks['complete_integral_certificate'] is False and tasks['physical_ftl_demonstrated'] is False,
            'Task summary overstates scientific outcome')

    findings = sorted((ROOT / 'findings').glob('SWG-F-*.json'))
    require(len(findings) > 0, 'No public finding records')
    validated = [validate_file(path, ROOT)['finding_id'] for path in findings]
    require(len(set(validated)) == len(validated), 'Duplicate finding IDs')
    report = {
        'status': 'PASS', 'experiments': len(entries), 'executed_model': len(executed),
        'proposed': len(entries)-len(executed), 'laboratory_experiments': 0,
        'sources': len(source_registry), 'finding_ids': validated,
        'dependency_graph': 'acyclic', 'result_and_source_hashes': 'verified',
        'physical_ftl_demonstrated': False, 'scientific_truth_certified': False,
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, KeyError, ValueError, ValidationError) as error:
        print(json.dumps({'status': 'FAIL', 'reason': str(error)}), file=sys.stderr)
        raise SystemExit(1)
