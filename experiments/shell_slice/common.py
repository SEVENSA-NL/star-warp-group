"""Small fixed research primitives. Use the bounded wrapper for execution."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path


def floor_at(q, digits=9):
    u = q * 10**digits
    n = u.numerator // u.denominator
    return ('-' if n < 0 else '') + f'{abs(n)//10**digits}.{abs(n)%10**digits:0{digits}d}'


def run(key, calculate):
    cli = argparse.ArgumentParser()
    cli.add_argument('--output', required=True)
    output = Path(cli.parse_args().output)
    raw = Path(__file__).with_name('protocol.json').read_bytes()
    protocol = json.loads(raw)
    result = calculate(protocol[key])
    result.update(study=key, campaign=protocol['campaign'], units=protocol['units'],
                  protocol_sha256=hashlib.sha256(raw).hexdigest(),
                  physical_ftl_demonstrated=False, physical_measurements=0)
    with output.open('x', encoding='utf-8') as fp:
        json.dump(result, fp, indent=2, allow_nan=False, default=str)
        fp.write('\n')
    print(key, result['decision'], 'controls:', sum(result['controls'].values()), '/', len(result['controls']))
    if not result['controls'] or not all(v is True for v in result['controls'].values()):
        raise SystemExit(1)
