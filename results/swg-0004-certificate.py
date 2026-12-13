# SPDX-License-Identifier: MIT
# One table-arithmetic certificate, not an evolution or source simulation.
from fractions import Fraction as F
from decimal import Decimal, localcontext
import json, sys
# arXiv:2612.16383v1, Table 2, k=1,2,3; printed normalized moments.
# Hypothesis: R2 rounds to the printed 1.0727 and R2 > 1 even under
# nearest-last-digit input rounding. Reject either assertion if false.
assert not any(__import__('os').environ.get(k) == '1' for k in ['SWG_STOP'])
s = ['2.8431','20.022','131.44']
lo, mid, hi = [], [], []
for t in s:
    x, h = F(t), F(1,2*10**len(t.split('.')[1]))
    lo.append(x-h); mid.append(x); hi.append(x+h)
r = mid[1]**2/(mid[0]*mid[2]); a = lo[1]**2/(hi[0]*hi[2]); b = hi[1]**2/(lo[0]*lo[2])
with localcontext() as ctx:
    ctx.prec = 30
    dec = lambda q: str(Decimal(q.numerator)/Decimal(q.denominator))
    result = {'source':'https://arxiv.org/html/2612.16383v1','source_date':'2026-12-10','discovery_date':'2026-12-13','locator':'Eq. (15), Table 2, k=2','inputs':s,'reported_R2':'1.0727','R2_exact':str(r),'R2_decimal':dec(r),'rounding_only_interval_exact':[str(a),str(b)],'rounding_only_interval_decimal':[dec(a),dec(b)],'central_rounds_to_reported':round(r,4)==F('1.0727'),'rounding_only_lower_bound_gt_one':a>1,'physical_model_runs':0,'physical_ftl_demonstrated':False,'python':sys.version.split()[0]}
print(json.dumps(result,indent=2))
assert result['central_rounds_to_reported'] and result['rounding_only_lower_bound_gt_one']
