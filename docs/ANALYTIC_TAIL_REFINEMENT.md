# Rigorous high-frequency remainder for retained Schwarzschild channels

This is a mathematical specialization of an existing transmission bound, not a
new physical discovery. Reference: P. Boonserm and M. Visser,
[Bounding the greybody factors for Schwarzschild black holes](https://arxiv.org/pdf/0806.2209),
v2, equations15 and24. It applies to the real, passive Schwarzschild
Regge-Wheeler scattering problem; no rotating superradiant case is included.

In units `G=c=M=1`, the spin-two potential is

\[
 V_\ell(r)=(1-2/r)[\ell(\ell+1)/r^2-6/r^3],\qquad r>2,\quad \ell\geq2.
\]

It is nonnegative, has a single maximum, and is bounded above by
`ell(ell+1)(1-2/r)/r^2`. The latter has maximum
`q=ell(ell+1)/27`. The cited transmission theorem consequently yields

\[
 0\leq1-\Gamma_\ell(x)\leq{q^2\over(2x^2-q)^2},\qquad x^2>q,
\]

where `x=GM omega/c^3`. For a retained channel with upper frequency endpoint
`b` satisfying `b^2>q`, every `x>=b` satisfies

\[
 2x^2-q\geq(2-q/b^2)x^2.
\]

Therefore, for `p>1`,

\[
 E_{\ell,p}(b):=\int_b^\infty[1-\Gamma_\ell(x)]x^{-p}\,dx
 \leq {q^2\over(2-q/b^2)^2}\,{b^{-p-3}\over p+3}=:B_{\ell,p}.
\]

The actual frequency tail is enclosed by

\[
 \max\{0,\ b^{1-p}/(p-1)-B_{\ell,p}\}
 \leq\int_b^\infty\Gamma_\ell(x)x^{-p}\,dx
 \leq b^{1-p}/(p-1).
\]

All terms in these endpoints are rational when the stored binary64 endpoint
`b` is interpreted exactly. The inequality must be checked independently for
every retained channel; it cannot be extrapolated to a channel with
`b^2<=q`. Positive channel weights preserve the bounds, and the normalization
containing pi can be handled by the existing rational pi enclosure.

This bounds the *actual* retained-channel high-frequency integral and the error
of replacing its transmission by one. It requires no numerical scattering
solution. It does not bound the omitted angular channels, the low-frequency
part, or the error of cached values and interpolation inside the grid. Those
remain separate open work packages.

For completeness the single-maximum condition follows without numerical
sampling. Set `L=ell(ell+1)>=6`. Then
`r^5 V'(r)=-2L r^2+(6L+18)r-48`. This downward-opening quadratic is negative
at0, positive at2 (`4L-12>0`), and negative for sufficiently large positive r.
It therefore has one root below2 and exactly one above2. The potential rises
and then falls on the exterior domain.
