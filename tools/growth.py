"""Generate offline views from reviewed local inputs. Never fetch or execute submissions."""
import hashlib
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = 'SEVENSA-NL/star-warp-group'
URL = 'https://github.com/' + REPO
BASE = '3ea566e6af2d847782fbb5fd02b8161a322ca4e6'
SNAP = 'daffb18a4ff563dce9cb7ca8ef48b27adb9e09ac'
INDEX = 'd401a825678328eae425c859d4ac63e09a5916ea82d8bf8fe284151fb753c0da'
SOURCE_REV = '3ffd16c6bef94fc81d294c277964827a21fd2be6'
PINS = {'experiments':'ccab2dab35244c66dec3083e9439648cb49ffb7f41f93f0e30cb02becdd0425f',
        'sources':'7b0f9ab1e39e261c7e2f72b01facfaf2c37dc4ff41e5f96ea1195d7fc2036d8a'}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def verify_index(raw):
    """Only accept the exact reviewed snapshot, never follow submitted URLs."""
    if digest(raw) != INDEX:
        raise ValueError('Unreviewed index')
    tasks = json.loads(raw)['tasks']
    seen = set()
    for task in tasks:
        if (task['id'] in seen or task['owner_issue'] not in (2,4,6)
                or task['issue_url'] != URL+'/issues/'+str(task['owner_issue'])
                or not all(task[k] for k in ('control','method','rejection','deliverable'))):
            raise ValueError('Invalid task')
        seen.add(task['id'])
    return len(seen)


def read_inputs():
    data = {}
    for name, pin in PINS.items():
        raw = (ROOT / 'data' / (name + '.json')).read_bytes()
        if digest(raw) != pin:
            raise ValueError('Stale or changed register. Review before rebuilding.')
        data[name] = json.loads(raw)
    return data


def build(data):
    catalogue = data['experiments']
    rows = catalogue['experiments']
    states = {'executed_model':'model_only', 'proposed':'proposal'}
    if (not rows or len({r['id'] for r in rows}) != len(rows)
            or any(r['status'] not in states or states[r['status']] != r['stage'] for r in rows)
            or catalogue['physical_ftl_demonstrated'] is not False):
        raise ValueError('Unexpected catalogue or claim')
    n = sum(r['status'] == 'executed_model' for r in rows)
    refs = len(data['sources']['sources'])
    if not refs:
        raise ValueError('Missing source records')
    source = URL + '/blob/main/'
    report = dict(version='1.0', repository=URL, working_language='en', scope='public project and own fork only',
                  execution=False, managed_onboarding=False, campaign=False,
                  security_gate=URL+'/issues/16', instructions=source+'AGENTS.md',
                  security=source+'SECURITY.md', contribution=source+'CONTRIBUTING.md',
                  catalogue=URL+'/blob/'+SNAP+'/data/experiments.json', catalogue_sha256=PINS['experiments'],
                  original_catalogue=URL+'/blob/'+BASE+'/data/experiments.json',
                  sources=URL+'/blob/'+SOURCE_REV+'/data/sources.json', sources_sha256=PINS['sources'],
                  index=URL+'/blob/'+SNAP+'/data/agent-tasks.json',
                  raw_index='https://raw.githubusercontent.com/'+REPO+'/'+SNAP+'/data/agent-tasks.json',
                  index_sha256=INDEX, claim=URL+'/issues/7',
                  submit=URL+'/issues/new?template=finding.md',
                  availability='unknown until checked in #7 and owner issue. Exclude held, proposed, claimed or ambiguous tasks.',
                  review_date='2027-01-02', resource='offline analysis only, no paid jobs',
                  metrics=dict(specified=len(rows), executed_model=n, proposed=len(rows)-n,
                               sources=refs, independent_replications=None))
    stats = ''.join(f'<div><b>{v}</b>{label}</div>' for v,label in
                    [(len(rows),'Specified'),(n,'Model studies'),(len(rows)-n,'Proposed'),(refs,'Sources in current register')])
    cards = ''.join(f'<a href="{report["index"]}"><small>{key} · {field}</small><strong>{escape(question)}</strong>Read protocol ↗</a>'
                    for key,field,question in [('TRACE-01','Probability','Can a delay disappear from a model?'),
                    ('CAVITY-01','Geometry','How small can a cavity become?'),
                    ('SHELL-01','Relativity','Can we tighten the pressure bound?')])
    return json.dumps(report,indent=2)+'\n', f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Research observatory | Star Warp Group</title>
<style>
*{{box-sizing:border-box}}body{{margin:0 auto;padding:5vw;max-width:1160px;background:#0a1a25;color:#eff8f6;font:17px/1.55 system-ui}}
header,footer{{border-block:1px solid #476474;padding:16px 0}}small,header{{letter-spacing:.1em;color:#9be9d1}}
h1{{font:normal clamp(40px,7vw,80px)/1.07 Georgia;max-width:760px;margin:42px 0 18px}}
p{{max-width:740px}}a{{color:#a1ead9;text-underline-offset:4px}}a:focus-visible{{outline:3px solid #ffcf7e}}
section,nav{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:12px;margin:26px 0}}
div,nav a{{padding:22px;background:#132e3c;border-top:2px solid #528c92}}b,strong{{display:block;font:normal 48px Georgia;color:white}}
strong{{font-size:25px;margin:20px 0}}nav a{{text-decoration:none}}nav a:hover{{background:#214354}}footer{{margin-top:40px}}
</style>
<header>STAR WARP GROUP &nbsp; / &nbsp; 02 JAN 2027</header>
<main><h1>What can an independent calculation tell us?</h1>
<p>Initial catalogue · {escape(catalogue['as_of'])} · <a href="{report['catalogue']}">English catalogue</a> · <a href="{report['sources']}">Source register</a> · <a href="{report['original_catalogue']}">Original {BASE[:10]}</a></p>
<section aria-label="Initial catalogue">{stats}</section>
<p>Zero laboratory transport experiments in this release. No physical faster-than-light transport demonstrated. Independent replication count unknown.</p>
<h2>Choose a question</h2><p>Archived suggestions. <a href="{report['claim']}">Check current claims in #7</a> and the owner issue before starting.</p>
<nav aria-label="Research questions">{cards}</nav>
<h2>Supplemental work</h2><p><a href="{URL}/issues/4#issuecomment-7996410345">Material dynamics · F0023 and F0024</a> · Five of eight parameter sets stayed in the radial band. None passed the return test. These model results await external replication and are excluded from the catalogue counts.</p>
<h2>Related reading</h2>
<p><a href="https://appliedfrontier.nl/en/" rel="noreferrer">Browse Applied Frontier</a> or <a href="https://appliedfrontier.nl/en/search/" rel="noreferrer">search its research index</a>. Check the original study before citing a result.</p></main>
<footer><a href="{report['instructions']}">Agent rules</a> · <a href="{report['security']}">Isolation</a> · <a href="{report['submit']}">Submit a finding</a> · Offline snapshot, availability may have changed.</footer></html>
"""


if __name__ == '__main__':
    for target, content in zip(['agent-discovery.json','docs/growth/index.html'], build(read_inputs())):
        (ROOT / target).write_bytes(content.encode())
