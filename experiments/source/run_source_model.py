#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Fixed source-control campaign; invoked through scripts/reproduce.py."""
import argparse
import json
from pathlib import Path
from causal_source import run_suite
from covariant_certificate import run_symbolic

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',required=True,type=Path)
    args=parser.parse_args()
    if args.output.exists() or args.output.is_symlink():
        raise SystemExit('Refuse to replace an existing outcome')
    output=run_suite(Path(__file__).with_name('source_protocol.json'))
    output['covariant_field_certificate']=run_symbolic()
    with args.output.open('x') as handle:
        json.dump(output,handle,indent=2,allow_nan=False)
        handle.write('\n')
    okay=output['passed']==output['total'] and all(output['covariant_field_certificate']['checks'].values())
    print(json.dumps({'model_checks_passed':output['passed'],'model_checks_total':output['total'],
                      'symbolic_checks':output['covariant_field_certificate']['checks'],
                      'physical_ftl_demonstrated':False}))
    raise SystemExit(0 if okay else 1)
