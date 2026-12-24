#!/usr/bin/env python3
"""Read the pinned collaboration index offline. No research or network calls."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REPO = 'SEVENSA-NL/star-warp-group'
REPOSITORY = 'https://github.com/' + REPO
RAW = 'https://raw.githubusercontent.com/' + REPO
PIN = 'e84bb469abdc4dc83ae11f78fa2c2f81bf96c086'


def require(test, error):
    if not test:
        raise ValueError(error)


def load_index():
    return json.loads((ROOT/'data/agent-tasks.json').read_text(encoding='utf-8'))


def validate(index):
    require(index['schema_version'] == '1.0' and index['evidence_commit'] == PIN, 'wrong version')
    require(index['coordination_url'] == REPOSITORY+'/issues/7', 'wrong claim thread')
    require(index['submission_url'] == REPOSITORY+'/issues/new?template=finding.md', 'wrong intake')
    require(bool(index['tasks']), 'empty task list')
    seen = set()
    for task in index['tasks']:
        key = task['id']
        require(re.fullmatch(r'[A-Z]+-[0-9]{2}',key) and key not in seen, 'invalid or duplicate task')
        seen.add(key)
        require(task['level'] in {'starter','intermediate','advanced'}, 'unknown level')
        issue = task['owner_issue']
        require(type(issue) is int and issue in (2,3,4,5,6), 'wrong owner')
        require(task['issue_url'] == f'{REPOSITORY}/issues/{issue}', 'wrong issue URL')
        for field in ('question','method','control','rejection','deliverable','scope'):
            require(isinstance(task[field],str) and task[field].strip(), 'missing '+field)
        for field, url, pattern in (
            ('input',RAW+'/',r'experiments/[A-Za-z0-9_]+/[A-Za-z0-9_]+\.json'),
            ('reference',REPOSITORY+'/blob/',r'findings/SWG-F-[0-9]{4,8}\.json')):
            path = task[field]
            require(re.fullmatch(pattern,path), 'invalid path')
            require(task[field+'_url'] == url+PIN+'/'+path, 'unversioned URL')
            local = ROOT/path
            require(not local.is_symlink() and local.resolve(strict=True).is_relative_to(ROOT)
                    and local.is_file() and local.stat().st_size <= 262144, 'invalid local record')
            raw = local.read_bytes()
            require(hashlib.sha256(raw).hexdigest()==task[field+'_sha256'], 'hash mismatch: '+path)
            record = json.loads(raw)
            if field == 'reference':
                require(record['physical_ftl_demonstrated'] is False
                        and record['finding_id']==local.stem, 'invalid finding reference')
    return seen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('task',nargs='?',help='one task ID, e.g. CAVITY-01')
    parser.add_argument('--json',action='store_true',help='emit the validated index as JSON')
    args = parser.parse_args()
    index = load_index()
    keys = validate(index)
    if args.task:
        if args.task not in keys:
            parser.error('unknown task')
        index['tasks'] = [t for t in index['tasks'] if t['id']==args.task]
    if args.json:
        print(json.dumps(index,indent=2,ensure_ascii=False))
        return
    print('Check availability and post interest:',index['coordination_url'])
    for item in index['tasks']:
        print(item['id'],item['level'],item['question'])
        if args.task:
            for field in ('method','control','rejection','deliverable','scope','input_url','reference_url','issue_url'):
                print(' ',field,item[field])
            print(index['claim_template'])


if __name__ == '__main__':
    try:
        main()
    except (OSError,ValueError,TypeError,KeyError) as error:
        print('Invalid task index:',error,file=sys.stderr)
        raise SystemExit(1)
