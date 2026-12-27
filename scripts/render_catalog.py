#!/usr/bin/env python3
"""Render human-readable catalogue and CSV from the canonical JSON register."""
import csv
import json
from pathlib import Path


def markdown_text(value):
    """Keep multiplication and adjoint symbols visible in Markdown formulas."""
    return value.replace('*', r'\*')


ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / 'data/experiments.json').read_text(encoding='utf-8'))
groups = [
    'Trace mathematics and reproducibility', 'Operational time and controllability',
    'Connections to quantum theory', 'Positive geometry and scattering amplitudes',
    'Alternatives to a classical spacetime description',
    'Warp geometry and energy conditions', 'Physical sources and quantum energy bounds',
    'Dynamics, stability and control', 'Metrology, calibration and falsification',
    'Mission design, two clocks and the vehicle',
]
lines = [
    '# 100 experiments — Star Warp Group', '',
    'As of 12 December 2026, **21 model studies have been run, 79 experiments remain proposals and 0 laboratory experiments have been conducted.**', '',
    'The catalogue covers calculations with a defined scope, proposed protocols and future measurement studies. A check can pass by reproducing a counterexample. Model studies do not establish physical faster-than-light (FTL) transport. The source data are in [experiments.json](../data/experiments.json).', '',
    'Each entry specifies a question, method, control, acceptance criterion and stopping rule. Execution status applies only to the stated test case. Running a standard quantum control leaves any unresolved theoretical dependencies open. Listing equipment or paid computing resources does not authorise purchases or execution.', '',
    '## Overview', '', '| Range | Research track | Model studies run |', '| --- | --- | ---: |',
]
for i, group in enumerate(groups, 1):
    number = sum(e['track'] == i and e['status'] == 'executed_model' for e in data['experiments'])
    lines.append(f'| E{(i-1)*10+1:03}–E{i*10:03} | {group} | {number}/10 |')
for e in data['experiments']:
    if (int(e['id'][1:]) - 1) % 10 == 0:
        lines += ['', f'## Research track {e["track"]} — {groups[e["track"]-1]}', '']
    status = 'EXECUTED — model only' if e['status'] == 'executed_model' else 'PROPOSED — not yet run'
    lines += [f'### {e["id"]} — {e["title_en"]}', '', f'**Status:** {status}. **Priority:** {e["priority"]}. **Resource class:** {e["resource_class"]}.', '',
              f'**Question:** {e["question"]}', '', f'**Method:** {markdown_text(e["method"])}', '',
              f'**Control:** {markdown_text(e["control"])}', '', f'**Acceptance criterion:** {markdown_text(e["acceptance"])}', '',
              f'**Stopping rule:** {e["stop_rule"]}', '',
              '**Dependencies:** ' + (', '.join(e['dependencies']) or 'No prior experiment required.')]
    if e.get('scope_note'):
        lines += ['', '**Scope limitation:** ' + e['scope_note']]
    if e.get('result_ref'):
        ref = e['result_ref']; locator = ref.get('record_id', ref.get('json_pointer'))
        lines += ['', f'**Output:** [{ref["path"]}](../{ref["path"]}), record `{locator}`.']
    lines += ['', '**Primary sources:** ' + ' · '.join(f'[source {j}]({u})' for j,u in enumerate(e['source_urls'],1)), '']
(ROOT / 'docs/EXPERIMENTS_100.md').write_text('\n'.join(lines)+'\n', encoding='utf-8', newline='\n')
with (ROOT / 'data/experiments.csv').open('w', newline='', encoding='utf-8') as h:
    fields = ['id','track','title_en','status','priority','resource_class','question','method','control','acceptance','stop_rule','dependencies','source_urls']
    w = csv.DictWriter(h,fieldnames=fields,lineterminator='\n');w.writeheader()
    for e in data['experiments']:
        w.writerow({k:'; '.join(e[k]) if isinstance(e[k],list) else e[k] for k in fields})

print("Rendered 100-entry catalogue and CSV from canonical JSON")
