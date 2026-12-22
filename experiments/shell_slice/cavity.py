"""Endpoint radius test for a prescribed rest-to-rest motion."""
from common import F, floor_at, run


def retention(beta):
    if not 0 <= beta < 1:
        raise ValueError('only subluminal peak speeds')
    return ((1-beta)/(1+beta))**3


def calculate(p):
    initial, floor = F(p['initial_radius_m']), F(p['illustrative_minimum_radius_m'])
    rows = []
    for beta in map(F,p['beta']):
        q = retention(beta)
        rows.append({'peak_beta':beta, 'mass_and_radius_fraction':q, 'volume_fraction':q**3,
                     'final_radius_m':initial*q, 'minimum_initial_radius_m':floor/q,
                     'meets_illustrative_floor':initial*q>=floor})
    left, right = F(0), F(1)
    for _ in range(p['bisection_steps']):
        mid = (left+right)/2
        if initial*retention(mid) >= floor:
            left = mid
        else:
            right = mid
    checks = {'rest':retention(F(0))==1, 'one_third':retention(F(1,3))==F(1,8),
              'nine_tenths':retention(F(9,10))==F(1,6859),
              'monotone_grid':all(a['final_radius_m']>b['final_radius_m'] for a,b in zip(rows,rows[1:])),
              'bracket':initial*retention(left)>=floor>initial*retention(right),
              'width':right-left<=F(1,2**48)}
    meets = next(r['meets_illustrative_floor'] for r in rows if r['peak_beta']==F(9,10))
    return {'controls':checks, 'rows':rows, 'threshold_beta_bracket':[left,right],
            'threshold_beta_outward_9dp':[floor_at(left),floor_at(-right).lstrip('-')],
            'decision':'floor_met_at_0.9c' if meets else 'floor_rejected_at_0.9c',
            'intermediate_clearance_verified':False, 'payload_model':False}


if __name__ == '__main__':
    run('cavity', calculate)
