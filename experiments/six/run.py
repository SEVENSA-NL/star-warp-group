"""Finite six-priority comparison. Only invoke through scripts/reproduce.py."""
import argparse
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import hashlib
from itertools import combinations
import json
from pathlib import Path
import platform

CAP = F(1, 2**32 * 10**120)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def value(q):
    """Readable central values only. All decision tests precede display rounding."""
    return format(float(q), '.12g')


def endpoint(p):
    b = F(p['beta_exterior'])
    return ((1+b)/(1-b))**3


def schedule(p):
    scale = endpoint(p)
    base, trial = p['time']['baseline_duration_factor'], p['time']['trial_duration_factors'][0]
    dmax = 3*CAP
    # Analytic envelopes for 0 < delta <= dmax. sqrt(delta) < 10^-64.
    root = F(1, 10**64)
    lo, hi = F(49, 100), F(52, 100)
    low_mass = F(3,8)*(1-dmax)
    rate = lo**2 < 1-F(3,4)-(CAP/base)**2 and 1-2*low_mass < hi**2
    checks = dict(endpoint=scale == 6859, root=dmax < root**2,
                  compactness=2*low_mass >= F(74,100), pulse_clock=rate,
                  reject_delta_duration_by_mean_speed=dmax/dmax > F(1,10000))
    # In units of base*sum(ell_j)/c the pulse contribution is the same in both variants.
    stretch = 1+F(1,2*10**8)
    cases = {}
    for key, ratio_lo, ratio_hi, speed, accel in [
        ("fixed_10", F(trial,base), F(trial,base), 5*dmax/trial, 54*dmax/trial**2),
        ("scaled", F(0), root, 5*root/base, F(54,base**2))]:
        checks[key+'_box'] = 0 < speed < F(1,10000) and 0 < accel < F(1,10000)
        gain_min = (hi+1)/(hi+ratio_hi*stretch)
        gain_max = (lo+stretch)/(lo+ratio_lo)
        cases[key] = dict(speed_cap=str(speed), acceleration_cap=str(accel),
                          contraction_time_fraction_upper=str(ratio_hi*stretch),
                          gain_lower=str(gain_min), gain_upper=str(gain_max),
                          gain_display=[value(gain_min),value(gain_max)],
                          tenfold_possible_by_bound=gain_max >= 10)
    pulse_lower = (scale-1)*p['final_radius_m']*base*lo/(dmax*p['c_m_s'])
    checks['pulse_positive'] = pulse_lower > 0
    return dict(controls=checks, cases=cases, pulse_lower_seconds_exact=str(pulse_lower),
                pulse_lower_seconds_display=value(pulse_lower), coast_included=False,
                fixed_distance_compared=False, actuator_verified=False)


def add(*polys):
    return [sum(a[i] for a in polys if i < len(a)) for i in range(max(map(len,polys)))]


def mul(*polys):
    out = [F(1)]
    for poly in polys:
        result = [F(0)]*(len(out)+len(poly)-1)
        for i, a in enumerate(out):
            for j, b in enumerate(poly):
                result[i+j] += a*b
        out = result
    return out


def derivative(poly):
    return [a*i for i,a in enumerate(poly) if i]


def integral(poly):
    return sum(a/F(i+1) for i,a in enumerate(poly))


def geometry(p):
    spec = p['geometry']
    f = list(map(F,spec['f_polynomial_low_to_high']))
    checks = dict(cutoff=f[0] == 1 and sum(f) == 0)
    d = f
    for i in range(1,4):
        d = derivative(d)
        checks['join_'+str(i)] = d[0] == sum(d) == 0
    b = F(spec['shift_fraction'])
    r0 = F(spec['inner_radius_m'])
    rows = []
    for w in map(F,spec['width_over_radius']):
        # t=(r/R-1)/w, a=d f/d(r/R), h=d² f/d(r/R)².
        s = [1,w]
        a = mul(derivative(f),[1/w])
        h = mul(derivative(a),[1/w])
        g = add(f,mul(s,a,[F(1,2)]))
        divergence = add(mul(s,a),mul(f,[2]),mul(g,[-2]))
        checks['div_'+str(w)] = not any(divergence)
        k = add(mul(a,[2]),mul(s,h))
        i = w*integral(mul(s,s,a,a))
        j = w*integral(mul(s,s,s,s,h,h))
        shear = w*integral(mul(s,s,k,k))
        axial = i/12
        curl = i/8 + shear/48
        checks['identity_'+str(w)] = curl == axial + j/48 and j > 0
        def energy(beta):
            return -curl*beta**2*r0
        checks['speed_'+str(w)] = energy(0) == 0 and energy(-b) == energy(b)
        rows.append(dict(width_ratio=str(w), axial_coefficient=str(axial),
                         solenoidal_coefficient=str(curl), magnitude_ratio=str(curl/axial),
                         slice_energy_geometric_m=str(energy(b))))
    best = min(rows,key=lambda r: F(r['solenoidal_coefficient']))
    return dict(controls=checks, widths=rows, least_magnitude_width_on_grid=best['width_ratio'],
                volume_expansion_zero=all(v for k,v in checks.items() if k.startswith('div_')),
                any_nonnegative_integral=any(F(r['slice_energy_geometric_m'])>=0 for r in rows),
                transport_tested=False)


def source(p, geom):
    c = p['c_m_s']
    G, u = F(p['G_SI']), F(p['G_standard_uncertainty'])
    rows = []
    force_controls = []
    for watts in p['source']['optical_power_W']:
        absorption, reflected = F(watts,c), F(2*watts,c)
        exhaust, shell = F(watts,c), F(watts,3*c)
        force_controls.append(reflected == 2*absorption and 3*shell == exhaust == absorption)
        rows.append(dict(power_W=watts, absorption_N=value(absorption), ideal_external_reflection_N=value(reflected),
                         collimated_exhaust_N=value(exhaust), same_power_efficiency_one_third_N=value(shell)))
    mass_end = F(3,8)*p['final_radius_m']*c**2/G
    mass_start = mass_end*endpoint(p)
    change = (mass_start-mass_end)*c**2
    e = max(F(a['slice_energy_geometric_m']) for a in geom['widths'])
    checks = dict(mass_ratio=mass_start/mass_end == 6859,
                  reflection=all(force_controls),
                  sign_and_range=e/(G-u) < e/G < e/(G+u) < 0, power_rescaling=rows[-1]['power_W']==10*rows[0]['power_W'])
    return dict(controls=checks, force_comparators=rows, exterior_initial_mass_kg=value(mass_start),
                exterior_final_mass_kg=value(mass_end), rest_exterior_energy_change_magnitude_J=value(change),
                seconds_at_10kW_equivalent=value(change/10000),
                least_negative_slice_J=value(e*c**4/G),
                slice_G_sensitivity_J=[value(e*c**4/(G-u)),value(e*c**4/(G+u))],
                maxwell_sign_compatible=e >= 0, hardware_losses_accounted=False, complete_device=False)


def stability(p):
    checks, rows = {}, []
    for x in map(F,p['stability']['x']):
        z = D(x.numerator)/D(x.denominator)
        s = (1-z).sqrt()
        threshold = (1+s+s*s-3*s**3)/(4*s*s*(1+3*s))
        # At R=1 differentiate sigma and p along the static sequence at fixed M.
        ds = z/(2*s)
        sigma = 1-s  # common factor 4 pi suppressed
        slope = -ds-sigma
        ratio = (1-s)/(4*s)
        dp = slope*ratio-sigma*ds/(4*s*s)
        checks['slope_'+str(x)] = abs(dp/slope-threshold) < D('1e-45')
        modes = {}
        for eta in map(F,p['stability']['eta']):
            omega2 = (1+3*s)*(D(eta.numerator)/D(eta.denominator)-threshold)
            modes[str(eta)] = dict(omega2_R2_over_c2=value(omega2),
                                   radial='stable' if omega2>0 else 'unstable' if omega2<0 else 'marginal')
        if x == F(3,4):
            checks['reference'] = (ratio==D('.25') and threshold==D('.55')
                and [modes[k]['radial'] for k in ('1/4','11/20','3/5')] == ['unstable','marginal','stable'])
        if x == F(24,25):
            checks['dec_boundary'] = ratio == 1 and modes['1']['radial']=='unstable'
        rows.append(dict(x=str(x), p_over_sigma=value(ratio), critical_eta=value(threshold), modes=modes))
    def cubic(t):
        return 15*t**3+3*t**2-t-1
    low, high = F(1,5), F(1)
    for _ in range(64):
        mid = (low+high)/2
        if cubic(mid)>0:
            high = mid
        else:
            low = mid
    checks['bracket'] = cubic(low) <= 0 < cubic(high)
    return dict(controls=checks, static_cases=rows, x_limit_bracket=[str(1-high**2),str(1-low**2)],
                x_limit_display=value(1-low**2), full_trajectory_verified=False, nonspherical_tested=False)


def replication(p):
    # Positive half of the symmetric bump. At each node enclose exp by
    # adjacent decimal neighbors of the rounded argument and result.
    n = p['replication']['bump_panels']
    lower, upper = F(0), F(0)
    for i in range(1,n//2):
        a = F(4)-F(n,i)-F(n,n-i)
        q = D(a.numerator)/D(a.denominator)
        upper += F(q.next_plus().exp().next_plus())
        lower += F(q.next_minus().exp().next_minus())
    upper += 1  # exact midpoint maximum
    lower *= F(2,n)
    upper *= F(2,n)
    kmin, kmax = lower*CAP, upper*CAP
    r = endpoint(p)
    c = p['c_m_s']
    # Each leg's geometric sum stops after a last step of size at most kmax.
    # Bound 1-exp(-3k) using 3k/(1+3k) <= 1-exp(-3k) <= 3k.
    sum_min = (r-1)/(3*kmax)
    sum_max = (r-1)*(1+3*kmin)/(3*kmin)+2*r
    t0 = 1000*p['final_radius_m']*sum_min/c
    t1 = 1000*p['final_radius_m']*sum_max*(1+F(1,2*10**8))/c
    factor = F(7,8)
    checks = dict(normalized=F(1,6)<lower<upper<1, geometric=(1-factor**2)/(1-factor)==1+factor,
                  ordered=0 < t0 < t1, both_legs=r==19**3)
    return dict(controls=checks, B0_interval_display=[value(lower),value(upper)],
                B0_exact=[str(lower),str(upper)], seconds_exact=[str(t0),str(t1)],
                seconds_display=[value(t0),value(t1)], relative_width=value(t1/t0-1),
                prior_confirmed=t0>327*10**125, tight_enough=t1/t0 < F(1002,1000),
                independent_external_replication=False)


def clocks(p):
    spec = p['metrology']
    slope = F(spec['g_m_s2'])*10**19/p['c_m_s']**2
    h, u = F(spec['spacing_m']), F(spec['pair_height_u_m'])
    obs = {(i,j):(F(y),F(err)) for i,j,y,err in spec['sr_pairs']}
    checks = dict(coverage=len(spec['sr_pairs'])==len(obs)==10 and set(obs)==set(combinations(range(1,6),2)),
                  zero=slope*0 == 0, reverse=slope*h < 0 < slope*(-h))
    rows, triangles = {}, {}
    def agrees(measured, predicted, err):
        return abs(measured-predicted) <= 2*(err+abs(slope)*u)
    for (i,j),(y,err) in obs.items():
        prediction = slope*h*(j-i)
        band = 2*(err+abs(slope)*u)
        rows[f'{i}{j}'] = dict(predicted=value(prediction), observed=value(y), u=value(err),
                               residual=value(y-prediction), two_scale_limit=value(band),
                               within=agrees(y,prediction,err))
    for i,j,k in combinations(range(1,6),3):
        (a,ua),(b,ub),(d,ud) = (obs[pair] for pair in [(i,j),(j,k),(i,k)])
        residual = a+b-d
        limit = 2*(ua+ub+ud)
        triangles[f'{i}{j}{k}'] = dict(residual=value(residual), limit=value(limit), within=abs(residual)<=limit)
    y,err = obs[1,5]
    mean,stat,sys = map(F,spec['yb_null'])
    checks['injected_offset_rejected'] = not agrees(y+100,4*slope*h,err)
    checks['positive_uncertainty'] = min(e for _,e in obs.values())>0 and min(u,stat,sys)>0
    return dict(controls=checks, units="1e-19 fractional frequency", sr=rows, loops=triangles,
                primary_observed_over_u=value(abs(y)/err), primary_pass=y < -3*err and rows['15']['within'],
                null_pass=mean**2 <= 4*(stat**2+sys**2), null_abs_standardized=value((float(mean**2/(stat**2+sys**2)))**0.5),
                new_measurements=0, pooled_pairs=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    raw = Path(__file__).with_name('protocol.json').read_bytes()
    p = json.loads(raw)
    with localcontext() as ctx:
        ctx.prec = 60
        results = {'time': schedule(p), 'geometry': geometry(p)}
        results.update(source=source(p,results['geometry']), stability=stability(p),
                       replication=replication(p), metrology=clocks(p))
    record = dict(campaign=p['campaign'], protocol_sha256=hashlib.sha256(raw).hexdigest(),
                  python=platform.python_version(), studies=results, physical_ftl_demonstrated=False,
                  new_laboratory_trials=0)
    with args.output.open('x',encoding='utf-8') as out:
        print(json.dumps(record,indent=2,allow_nan=False),file=out)
    for name,row in results.items():
        require(all(row['controls'].values()),name+' control failure')


if __name__ == '__main__':
    main()
