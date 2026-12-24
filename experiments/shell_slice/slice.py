"""Volume integral on the specified slice. Coefficients in units of pi."""
from math import factorial
from common import F, run


def sine(k):
    s = F(1,2)
    for j in range(2,k+1,2):
        s *= F(j-1,j)
    return s


def beta_check(n):
    # Gamma(m+1/2)/sqrt(pi) = (2m)! / (4^m m!), m=2n+1.
    m = 2*n+1
    return -F(m*m*factorial(2*m), 48*4**m*factorial(m)*factorial(m+1))


def integrated(n, velocity, ell, constant=False):
    m = 2*n+1
    # In u=r/ell, combine derivative terms over (1+u^2)^(m/2+1).
    # Numerator coefficients of u^(m-1) and u^(m+1).
    low, high = (0,0) if constant else (-m,-m+m)
    if high != 0:
        raise ArithmeticError('derivative cancellation failed')
    angular_pi = 2*(2-F(2,3))  # 2 int[-1,1] (1-mu^2) dmu
    return -velocity**2*ell*angular_pi/32 * low**2*(sine(2*m)-sine(2*m+2))


def calculate(p):
    c = {n: integrated(n,F(1),F(1)) for n in p['n']}
    checks = {'zero_speed': integrated(1,F(0),F(1))==0,
              'constant_shift': integrated(1,F(1),F(1),True)==0,
              'reverse': integrated(1,F(-1),F(1))==c[1],
              'double_speed': integrated(1,F(2),F(1))==4*c[1],
              'double_length': integrated(1,F(1),F(2))==2*c[1]}
    rows = []
    for n,value in c.items():
        checks['beta_n'+str(n)] = value == beta_check(n)
        ratio = value/c[1]
        rows.append({'n':n, 'E_over_pi_v2_ell':value, 'beta_route':beta_check(n),
                     'fixed_scale_magnitude_ratio':ratio,
                     'fixed_peak_magnitude_ratio_squared':ratio**2/n})
    matches = c[1] == F(p['target_in_pi_units'])
    return {'controls':checks, 'rows':rows,
            'decision':'coefficient_reproduced' if matches else 'coefficient_disagrees',
            'lower_at_fixed_peak_n':[r['n'] for r in rows if r['fixed_peak_magnitude_ratio_squared']<1],
            'adm_or_apparatus_energy_computed':False}


if __name__ == '__main__':
    run('slice', calculate)
