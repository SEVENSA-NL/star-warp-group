"""Exact first-return Markov traces; mathematical models, not physical FTL.

The ordinary trace requires returning hidden states. Non-returning or unreachable
closed hidden classes are rejected at z=1, not silently normalized. The discounted
clock_kernel at z<1 can represent a defective return law; missing mass stays
missing. This does not relax the ordinary trace's domain. Fractions prevent
rounding errors in all linear algebra; entropy alone uses float log2.
"""

from fractions import Fraction
from math import log2


def matrix(rows):
    return [[Fraction(value) for value in row] for row in rows]


def validate(p):
    n = len(p)
    if not n or any(len(row) != n for row in p):
        raise ValueError("Kernel must be a nonempty square matrix")
    if any(value < 0 for row in p for value in row):
        raise ValueError("Kernel contains negative probabilities")
    if any(sum(row) != 1 for row in p):
        raise ValueError("Each kernel row must sum exactly to one")


def solve(a, b):
    """Solve square A X = B with exact Gauss–Jordan elimination."""
    n = len(a)
    if not n or len(b) != n or any(len(row) != n for row in a):
        raise ValueError("Invalid linear system")
    width = len(b[0])
    if any(len(row) != width for row in b):
        raise ValueError("Ragged right-hand matrix")
    aug = [list(a[i]) + list(b[i]) for i in range(n)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col]), None)
        if pivot is None:
            raise ValueError("Singular system: require returning hidden states / unique stationary law")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        divisor = aug[col][col]
        aug[col] = [v / divisor for v in aug[col]]
        for r in range(n):
            if r != col and aug[r][col]:
                factor = aug[r][col]
                aug[r] = [x - factor * y for x, y in zip(aug[r], aug[col])]
    return [row[n:] for row in aug]


def _partition(p, visible):
    validate(p)
    if not visible or len(set(visible)) != len(visible):
        raise ValueError("Visible state set must be nonempty and contain no duplicates")
    if any(not isinstance(i, int) or i < 0 or i >= len(p) for i in visible):
        raise ValueError("Visible state index out of bounds")
    hidden = [i for i in range(len(p)) if i not in visible]
    a = [[p[i][j] for j in visible] for i in visible]
    b = [[p[i][j] for j in hidden] for i in visible]
    c = [[p[i][j] for j in hidden] for i in hidden]
    d = [[p[i][j] for j in visible] for i in hidden]
    return hidden, a, b, c, d


def trace(p, visible):
    """P_AA + P_AH (I - P_HH)^(-1) P_HA, preserving visible order."""
    hidden, a, b, c, d = _partition(p, visible)
    if not hidden:
        return a
    system = [[Fraction(i == j) - c[i][j] for j in range(len(hidden))] for i in range(len(hidden))]
    returning = solve(system, d)
    result = [[a[i][j] + sum(b[i][k] * returning[k][j] for k in range(len(hidden)))
               for j in range(len(visible))] for i in range(len(visible))]
    validate(result)
    return result


def return_times(p, visible):
    """Expected number of parent steps to the NEXT visible state; includes step 1."""
    hidden, _, b, c, _ = _partition(p, visible)
    if not hidden:
        return [Fraction(1) for _ in visible]
    system = [[Fraction(i == j) - c[i][j] for j in range(len(hidden))] for i in range(len(hidden))]
    hidden_to_visible = solve(system, [[Fraction(1)] for _ in hidden])
    return [Fraction(1) + sum(b[i][k] * hidden_to_visible[k][0] for k in range(len(hidden)))
            for i in range(len(visible))]


def stationary(p):
    """Unique stationary distribution of a finite irreducible kernel."""
    validate(p)
    n = len(p)
    a = [[p[j][i] - Fraction(i == j) for j in range(n)] for i in range(n)]
    a[-1] = [Fraction(1) for _ in range(n)]
    b = [[Fraction(0)] for _ in range(n)]
    b[-1] = [Fraction(1)]
    pi = [row[0] for row in solve(a, b)]
    if any(x < 0 for x in pi) or sum(pi) != 1:
        raise ValueError("Stationary solution is not a probability distribution")
    if any(sum(pi[i] * p[i][j] for i in range(n)) != pi[j] for j in range(n)):
        raise ValueError("Stationarity residual is nonzero")
    return pi


def entropy_rate(p):
    pi = stationary(p)
    return -sum(float(pi[i] * p[i][j]) * log2(float(p[i][j]))
                for i in range(len(p)) for j in range(len(p)) if p[i][j])


def expected_return(p, visible):
    tp = trace(p, visible)
    mu = stationary(tp)
    waits = return_times(p, visible)
    return sum(mu[i] * waits[i] for i in range(len(visible)))


def multiply(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def clock_kernel(p, visible, z):
    """K(z)[i,j] = E_i[z^T 1{X_T=j}], retaining parent first-return steps.

    K(z)=z*a+z^2*b*(I-z*c)^(-1)*d. This standard probability-generating
    construction is a computational proposal for the audit, not a physical law.
    """
    z = Fraction(z)
    if not 0 <= z <= 1:
        raise ValueError("Generating-function argument must lie in [0,1]")
    hidden, a, b, c, d = _partition(p, visible)
    if not hidden:
        return [[z * value for value in row] for row in a]
    system = [[Fraction(i == j) - z * c[i][j] for j in range(len(hidden))] for i in range(len(hidden))]
    tail = multiply(b, solve(system, d))
    return [[z * a[i][j] + z * z * tail[i][j] for j in range(len(visible))]
            for i in range(len(visible))]


def clock_first_moment(p, visible):
    """K'(1)[i,j], the joint first-return time moment, computed exactly."""
    hidden, a, b, c, d = _partition(p, visible)
    if not hidden:
        return a
    system = [[Fraction(i == j) - c[i][j] for j in range(len(hidden))] for i in range(len(hidden))]
    nd = solve(system, d)
    bnd = multiply(b, nd)
    bncnd = multiply(b, solve(system, multiply(c, nd)))
    return [[a[i][j] + 2 * bnd[i][j] + bncnd[i][j] for j in range(len(visible))]
            for i in range(len(visible))]


def hitting_times(p, target):
    """Mean first hitting time to target, with zero at target."""
    hidden, _, _, c, _ = _partition(p, [target])
    if not hidden:
        return [Fraction(0)]
    system = [[Fraction(i == j) - c[i][j] for j in range(len(hidden))] for i in range(len(hidden))]
    solved = solve(system, [[Fraction(1)] for _ in hidden])
    out = [Fraction(0) for _ in p]
    for row, index in enumerate(hidden):
        out[index] = solved[row][0]
    return out


def padded(p, length):
    """Insert length-1 deterministic hidden states per original visible state.

    Every visible transition keeps its old output law but takes length raw steps.
    Replicates the known arbitrary-hidden-padding result; no physical speedup.
    """
    validate(p)
    if not isinstance(length, int) or length < 1:
        raise ValueError("Padding length must be a positive integer")
    n = len(p)
    if length == 1:
        return [list(row) for row in p], list(range(n))
    size = n * length
    out = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    for i in range(n):
        start = n + i * (length - 1)
        out[i][start] = Fraction(1)
        for k in range(length - 2):
            out[start + k][start + k + 1] = Fraction(1)
        for j in range(n):
            out[start + length - 2][j] = p[i][j]
    validate(out)
    return out, list(range(n))


def serial(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, list):
        return [serial(x) for x in value]
    if isinstance(value, dict):
        return {key: serial(x) for key, x in value.items()}
    return value
