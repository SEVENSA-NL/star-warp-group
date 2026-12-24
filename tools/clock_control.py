"""Offline screening of unblinded clock summaries. Does not control instruments."""
import argparse
import csv
from fractions import Fraction as F
import io
import json
from pathlib import Path
import re

HEADER = ['configuration','height_down_m','u_height_m','g_down_m_s2','u_g_m_s2','shift_1e19','u_shift_1e19']
CONFIGS = {'plus','zero','minus'}
SCALE = F(10**19,299792458**2)


def number(s):
    if not re.fullmatch(r'-?(?:0|[1-9][0-9]{0,8})(?:\.[0-9]{1,16})?', s):
        raise ValueError('use ordinary finite decimals without exponents')
    return F(s)


def screen(raw):
    if not 0 < len(raw) <= 8192:
        raise ValueError('input size')
    lines = list(csv.reader(io.StringIO(raw.decode('ascii')), strict=True))
    if len(lines) != 4 or lines[0] != HEADER:
        raise ValueError('expected template header and exactly three configurations')
    out = {}
    for fields in lines[1:]:
        if len(fields)!=7 or fields[0] not in CONFIGS or fields[0] in out:
            raise ValueError('malformed or duplicate configuration')
        label = fields[0]
        h, uh, g, ug, y, uy = map(number, fields[1:])
        if not (0 < uh <= F('0.0001') and -11 < g < -9 and 0 <= ug <= F('0.01') and uy > 0):
            raise ValueError('invalid uncertainties or gravity outside protocol')
        nominal = {'plus':F('.01'),'minus':F('-.01'),'zero':F(0)}[label]
        if abs(h-nominal)>F('.0001'):
            raise ValueError('incompatible geometry or orientation')
        pred = SCALE*g*h
        u = uy + SCALE*(abs(g)*uh+abs(h)*ug+ug*uh)
        signal = abs(y)<=2*uy if label=='zero' else (y*h < 0 and abs(y)>3*uy)
        out[label] = dict(predicted_1e19=float(pred), residual_1e19=float(y-pred),
                          limit_1e19=float(2*u), agrees=abs(y-pred)<=2*u, signal_or_null=signal)
    return dict(rows=out, screen_pass=all(r['agrees'] and r['signal_or_null'] for r in out.values()),
                provenance_verified=False, physical_ftl_demonstrated=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv',type=Path)
    p = parser.parse_args().csv
    try:
        if p.is_symlink() or not p.is_file():
            raise ValueError('expected regular local file')
        with p.open('rb') as f:
            report = screen(f.read(8193))
    except (OSError,ValueError,csv.Error) as err:
        parser.error(str(err))
    print(json.dumps(report,indent=2,allow_nan=False))
    return 0 if report['screen_pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
