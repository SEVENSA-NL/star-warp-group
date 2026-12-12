#!/usr/bin/env python3
"""Render human-readable catalogue and CSV from the canonical JSON register."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / 'data/experiments.json').read_text())
groups = [
    'Tracewiskunde en reproduceerbaarheid', 'Operationele tijd en bestuurbaarheid',
    'Brug naar quantumtheorie', 'Positieve geometrie en verstrooiingsamplitudes',
    'Alternatieven buiten een klassieke ruimtetijdbeschrijving',
    'Warpgeometrie en energievoorwaarden', 'Fysieke bronnen en quantumenergielimieten',
    'Dynamica, stabiliteit en besturing', 'Meetkunde, kalibratie en falsificatie',
    'Missie, twee klokken en voertuig',
]
lines = [
    '# 100 experimenten — Star Warp Group', '',
    'Stand: 12 december 2026. **21 uitgevoerde modelproeven; 79 voorstellen; 0 laboratoriumproeven.**', '',
    'Dit zijn afgebakende berekeningen, protocolvoorstellen en latere meetproeven. Een geslaagde assertion kan juist een tegenvoorbeeld aantonen. Modelproeven bevestigen geen fysieke FTL. Brondata staan in [experiments.json](../data/experiments.json).', '',
    'Iedere proef heeft een vraag, methode, controle, acceptatie- en stopcriterium. De uitvoerstatus geldt alleen voor de omschreven fixture. Open theorieafhankelijkheden blijven open wanneer een standaard quantumcontrole al uitgevoerd is. Voorgestelde apparatuur of betaalde rekenkracht is geen aanschaf- of uitvoeringsopdracht.', '',
    '## Overzicht', '', '| Reeks | Onderzoekslijn | Modelproeven uitgevoerd |', '| --- | --- | ---: |',
]
for i, group in enumerate(groups, 1):
    number = sum(e['track'] == i and e['status'] == 'executed_model' for e in data['experiments'])
    lines.append(f'| E{(i-1)*10+1:03}–E{i*10:03} | {group} | {number}/10 |')
for e in data['experiments']:
    if (int(e['id'][1:]) - 1) % 10 == 0:
        lines += ['', f'## Onderzoekslijn {e["track"]} — {groups[e["track"]-1]}', '']
    status = 'UITGEVOERD — uitsluitend model' if e['status'] == 'executed_model' else 'VOORGESTELD — niet uitgevoerd'
    lines += [f'### {e["id"]} — {e["title_nl"]}', '', f'**Status:** {status}. **Prioriteit:** {e["priority"]}. **Middel:** {e["resource_class"]}.', '',
              f'**Vraag:** {e["question"]}', '', f'**Methode:** {e["method"]}', '',
              f'**Controle:** {e["control"]}', '', f'**Acceptatie:** {e["acceptance"]}', '',
              f'**Stopcriterium:** {e["stop_rule"]}', '',
              '**Afhankelijkheden:** ' + (', '.join(e['dependencies']) or 'Geen eerdere proef vereist.')]
    if e.get('scope_note'):
        lines += ['', '**Beperking:** ' + e['scope_note']]
    if e.get('result_ref'):
        ref = e['result_ref']; locator = ref.get('record_id', ref.get('json_pointer'))
        lines += ['', f'**Uitvoer:** [{ref["path"]}](../{ref["path"]}), record `{locator}`.']
    lines += ['', '**Primaire bronnen:** ' + '; '.join(f'[bron {j}]({u})' for j,u in enumerate(e['source_urls'],1)), '']
(ROOT / 'docs/EXPERIMENTS_100.md').write_text('\n'.join(lines)+'\n')
with (ROOT / 'data/experiments.csv').open('w', newline='') as h:
    fields = ['id','track','title_nl','status','priority','resource_class','question','method','control','acceptance','stop_rule','dependencies','source_urls']
    w = csv.DictWriter(h,fieldnames=fields);w.writeheader()
    for e in data['experiments']:
        w.writerow({k:'; '.join(e[k]) if isinstance(e[k],list) else e[k] for k in fields})

print("Rendered 100-entry catalogue and CSV from canonical JSON")
