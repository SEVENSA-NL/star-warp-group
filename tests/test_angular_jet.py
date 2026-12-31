"""P0-4. Expand the angular pullback in the retarded coordinate at zero."""
import unittest
import sympy as sp
from sympy.polys.ring_series import rs_trunc


class AngularJet(unittest.TestCase):
    def test_regularized_pullback(self):
        # Keep every metric entry through fifth order before differentiating.
        # i denotes 1/r and j multiplies the mass loss for the static control.
        ring, u, q, r, i, h, c, j, a, b, d, e, t, x, y, z, w = sp.ring(
            "u,q,r,i,h,c,j,a,b,d,e,t,x,y,z,w", sp.QQ)

        def keep(expr):
            return rs_trunc(expr, u, 6)

        f = a + b*q + d*q**2 + e*q**3 + t*q**4
        delta = u**3*f + u**4*(x+y*q**2) + u**5*(z+w*q**3)
        R, inv_R = r+delta, i-i**2*delta
        p = 4*u*(1-u)
        m = 1 - j*(16*u**4 - 192*u**5/5)
        k = keep(h*p**4)
        v = keep((h*p**4).diff(u))
        # 1/m = 1 + O(u^4), multiplied by p^3.
        shift = keep(-j*p**3/3 - v*(1+q) - c*k)
        s = 1-q**2
        G = s*(1+k*s)
        Gq = G.diff(q)
        Rq, Ru = R.diff(q), R.diff(u)
        # S_u = RG H, S_q = R K. The expression for W has removable
        # poles since (4-G_q^2)/(4G) = (1-4k)/(1-ks)^3 + O(k^2).
        H = keep(2*Ru + R*keep(v*G))
        K = keep(2*Rq*G + R*Gq)
        R2 = keep(R**2)
        E = keep(Gq.diff(q)/2 + 2*m*inv_R + R*keep(shift*G).diff(q)
                 + keep(shift**2)*R2*G - 2*Ru - G*keep(H**2)/4)
        F = keep(shift*R2 - Rq - H*K/4)
        W = keep(R2*(1-4*k)*(1+3*k*s) - keep(R*Rq)*Gq - keep(Rq**2)*G)

        def cof(A, B):
            return keep(W*keep(A[0]*B[0]) - F*keep(A[0]*B[1]+A[1]*B[0])
                        + E*keep(A[1]*B[1]))

        X = E.diff(u), 2*F.diff(u)-E.diff(q)
        Y = E.diff(q), W.diff(u)
        Z = 2*F.diff(q)-W.diff(u), W.diff(q)
        C = 4*F.diff(u).diff(q)-2*E.diff(q).diff(q)-2*W.diff(u).diff(u)
        P = rs_trunc(keep(E*W-F**2)*C + cof(Y,Y) - cof(X,Z), u, 4)
        jet = P.as_expr().subs(i.as_expr(), 1/r.as_expr())
        expected = ((1-2*i)*(12288*h*r**3-4*f.diff(q).diff(q))*u**3).as_expr()
        self.assertEqual(sp.cancel(jet-expected.subs(i.as_expr(), 1/r.as_expr())), 0)

        # r=4, h=1/96. The spherical 4/m witness and a quadratic opening.
        jet = jet.subs(dict(r=4, h=sp.Rational(1, 96), j=1, c=2, x=64,
                            z=-sp.Rational(768, 5), y=0, w=0, a=0, b=0, e=0, t=0))
        for latitude in (-1, 0, sp.Rational(2, 3), 1):
            value = jet.subs(q.as_expr(), latitude)
            self.assertEqual(value.subs(d.as_expr(), 0), 4096*u.as_expr()**3)
            self.assertEqual(value.subs(d.as_expr(), 1024), 0)
        self.assertEqual(P.as_expr().subs(dict(h=0, j=0, a=0, b=0, d=0, e=0, t=0,
                                               x=0, y=0, z=0, w=0)), 0)


if __name__ == "__main__":
    unittest.main()
