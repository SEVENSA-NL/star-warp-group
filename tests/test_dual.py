"""Exact ordered-product controls for the two CAA curvature probes."""
import unittest
from collections import defaultdict


def word(indices, column):
    """Apply a Clifford word to one basis vector, rightmost factor first."""
    row, sign = column, 1
    for a in reversed(indices):
        if a == "W":
            sign *= (-1) ** row.bit_count()
        else:
            bit = 1 << (a % 7)
            row ^= bit
            mask = bit - 1 if a < 7 else 2 * bit - 1
            sign *= (-1) ** (row & mask).bit_count()
    return row, sign


def curvature(z):
    """K01 + z K02 in a positive subspace, all four indices down."""
    for k, weight in ((1, 1), (2, z)):
        blade = [(0, k, 1), (k, 0, -1)]
        for a, b, p in blade:
            for c, d, q in blade:
                yield a, b, c, d, weight * p * q


def response(z, axis, x, y, denominator, dual=("W",)):
    """Sparse real and imaginary parts, scaled by 16 times the denominator.

    Evaluate the ordered sums before any Ricci or scalar reduction.
    All active axes have positive metric sign. The two A phases give -1,
    cancelling the inner Hodge minus sign. The phased dual adds another i.
    """
    real, imag = defaultdict(int), defaultdict(int)

    def add(part, indices, weight):
        if weight:
            for column in range(128):
                row, sign = word(indices, column)
                part[row, column] += weight * sign

    for a, b, c, d, value in curvature(z):
        if b == axis:
            add(real, (a, c, d), 4 * denominator * value)
            add(real, (c, d, a), -4 * denominator * value)
        for part, factor, weight in ((real, (), x), (imag, dual, y)):
            left = factor + (a, b)
            right = (c, d)
            for pair in (left + right, right + left):
                add(part, (axis,) + pair, weight * value)
                add(part, pair + (axis,), weight * value)
    return tuple({k: v for k, v in part.items() if v} for part in (real, imag))


def generator(axis, scale):
    entries = {}
    for column in range(128):
        row, sign = word((axis,), column)
        entries[row, column] = scale * sign
    return entries


class DualTests(unittest.TestCase):
    def test_oriented_volume(self):
        for column in range(128):
            self.assertEqual(word(range(14), column), word(("W",), column))

    def test_two_curvatures_and_parity(self):
        for x, y in ((4, 0), (4, 3), (5, 3), (5, -3)):
            self.assertEqual(response(-1, 1, x, y, 4), (generator(1, 64), {}))
            self.assertEqual(response(1, 3, x, y, 4), (generator(3, -32 * x), {}))
        # Deliberately replace W with the identity in the imaginary slot.
        self.assertEqual(response(1, 3, 4, 3, 4, dual=())[1], generator(3, -96))

    def test_signed_trace(self):
        def trace(indices):
            return sum(sign for col in range(128)
                       for row, sign in [word(indices, col)] if row == col)

        b = (0, 1)
        wb = ("W",) + b
        self.assertEqual(trace(b + wb) + trace(wb + b), 0)
        for x, y, target in ((4, 0, 16), (4, 3, 7), (5, 3, 16)):
            self.assertEqual(-x*x*trace(b + b) + y*y*trace(wb + wb), 128 * target)
