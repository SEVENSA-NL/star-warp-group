# What the 100,000 roles checked

[Registration](https://github.com/SEVENSA-NL/star-warp-group/issues/6#issuecomment-7962148117) · [Protocol](../experiments/collective/protocol.json) · [Transcript](../results/collective-100k-20261222/collective.json) · [Audit a block](JOIN_RESEARCH.md) · [Nederlands](COLLECTIVE_REPORT_NL.md)

The source is Bolívar, Abellán and Vasilev, [Accelerating thin shells with geodesic passengers, v1](https://arxiv.org/html/2612.29547v1). We assume its embedding and analytic estimates. This work has no external replication. The geometry concerns distances in a flat cavity around a fixed central inertial worldline. The peak speed $\beta$ refers to the exterior boost, distinct from the radial rate $v$, with $G=c=1$ unless units are shown.

## 1. Spherical shell envelope

Use $x=2M/R$, $v=dR/d\tau$, $y=R\,d^2R/d\tau^2$, $h=1+v^2$, $A=\sqrt h$, $B=\sqrt{h-x}$ and $d=A-B>0$. The source's Eqs. 27–31 give the normalized surface density $S=8\pi R\sigma=2d$ and pressure $P=8\pi Rp=(x/2+y)/B-y/A-d$. Substituting $x=d(A+B)$ gives

$$
S-P=\frac{d[A(5B-A)-2y]}{2AB},\quad
S+P=\frac{d[A(A+3B)+2y]}{2AB},\quad
S+2P=\frac{d[A(A+B)+2y]}{AB}.
$$

Since $A,B>0$, the last lower limit implies the middle one. The joint dominant and strong energy inequalities reduce to $-L\le y\le U$, with

$$
L=\tfrac12(h+\sqrt{h(h-x)}),\qquad U=\tfrac12(5\sqrt{h(h-x)}-h).
$$

Both decrease with $x$. Both increase with $h$ because $(2h-x)/(2\sqrt{h(h-x)})\ge1$. Thus every closed band attains both worst limits at its right edge and $v=0$. Over the entire box $0.74\le x\le0.76$, $-10^{-4}\le v\le0$ the widest common interval is

$$
-\frac{1+\sqrt{0.24}}{2}\le y\le\frac{\sqrt6-1}{2}.
$$

The zero-velocity curves already appear in the source's Figure 6. The band argument makes them uniform over this velocity range. Rounding **inwards** to nine decimals gives $[-0.744948974,0.724744871]$. The original $|y|\le10^{-4}$ lies strictly inside. Equality at a boundary of the exact interval allows a zero margin. This extension drops the earlier half-unit reserve. It does not specify a material response or an admissible history of wall motion.

## 2. A centered sphere during nonspherical pulses

In a unit pulse let $e=10^{-6}$ and assume $|R-1|,|R_q|\le e$ from Eqs. 11 and 68. Here $q$ is the signed axial direction cosine. Use the flat two-dimensional metric in Eqs. 7 and 12. At **fixed exterior coordinate** $u$,

$$
D=(qR)_q\ge1-2e,\qquad z_q^2=T_q^2+G,\qquad G=D^2-R_q^2>1/4.
$$

At the equator $z(u,0)=0$, so $z_u=0$. The positive Jacobian and $T_u>0$ give $z_q>0$ there. Continuity and $G>0$ preserve this sign. Since $D+\sqrt G>1$,

$$
z_q\ge\sqrt G=D-\frac{R_q^2}{D+\sqrt G}\ge D-e^2.
$$

Integrating from the equator along the same $u$ in either direction gives $|z|\ge |q|(R-e^2)$. The distance from the central line in the interior coordinates therefore satisfies

$$
r^2=R^2(1-q^2)+z^2\ge(R-e^2)^2,\qquad r\ge C=1-e-e^2.
$$

This pointwise inequality holds for all wall events. We can now evaluate it at $u=U(T,q)$ on a simultaneous interior section. Differentiating along that section at the start would have used a different derivative. Eqs. 13–14 ensure the section encloses the origin. A ball with radius strictly below the bound stays inside. Reflection on braking preserves distances.

At pulse scale $\ell_j$ the bound becomes $C\ell_j$. All pulse scales are at least the final radius $\ell_f$ because the connecting spherical contractions are monotone (Eqs. 25–26). Static phases obey the same lower bound. If $r_*$ is the smallest centered inradius over the trip, Eqs. 33–36 imply

$$
C\ell_f\le r_*\le\ell_f,\qquad Q=\frac{\ell_f}{\ell_0}=\left(\frac{1-\beta}{1+\beta}\right)^3.
$$

The upper bound follows from the final sphere. The lower bound applies separately to each scaled wall. There is no repeated factor $C^N$. This treats a test volume with zero backreaction. A real payload, stability, stress production and control remain open.

For a 1 m target and starting radius in whole millimetres, the endpoint alone requires $n=\lceil1000/Q\rceil$. A sufficient value for strict clearance is $m=1+\lfloor1000/(CQ)\rfloor$. Since $Q$ decreases with peak $\beta$, the right edge gives the worst case in each closed band. At $\beta=0.9$, $Q=1/6859$, $n=6859000$, $m=6859007$. The 7 mm difference is the cost of this conservative certificate at this resolution. It does not measure a deformation.

## 3. What the transcript establishes

One offline Python program scheduled distinct, deterministic role IDs in adjacent pairs. In each pair both roles propose a value, exchange it and accept only after checking their peer. A rejected message stops the run. Blocks 1–50 store the scaled positive magnitudes $L,U$ rounded down. Blocks 51–100 store $m,n$ in mm. Each block contains 500 rows. For one-based block $b$ and row $k$, the one-based pair is $j=500(b-1)+k$ and the two IDs are $2j-1,2j$. Identical rounded values can occur in different bands.

A square-root floor and a binary search take opposite sides of the stress constraint. Integer division and a binary search take opposite sides of the size constraint. Review uses exact adjacent-integer inequalities. All 50,000 pairs passed and the ten controls passed. The program checks discrete certificates. The continuous conclusions additionally depend on the analytic arguments above. The population size partitions the audit work. It adds no statistical confidence to the underlying model.

## 4. Separate analytical deductions

These deductions are outside the registered pair decisions. We give them for attempted falsification. They do not change the original output.

### Sharp minimum on the original acceleration box

Write $s=v^2$ and $f=S-P=3(A-B)-(x/2+y)/B+y/A$. Over the original $|y|\le10^{-4}$ box, $f_y=1/A-1/B<0$ and $4B^3f_x=4+4s-5x-2y\ge0.1998$. Reduce to $x=0.74,y=0.0001$. On that edge only, $0.26\le B^2<0.51^2$, so

$$
f_s=\frac{3}{2A}-\frac{y}{2A^3}-\frac{3B^2-x/2-y}{2B^3}
\le\frac32-\frac{0.4099}{2(0.51)^3}<0.
$$

The minimum occurs at $v=-0.0001$ on that edge. It equals $3.00010003/A-1.15010003/B$. Squaring gives $1.000000004999<A<1.000000005000$ and $0.509901961165<B<0.509901961166$. Use the upper $A$ and lower $B$ for the lower bound, then reverse both for the upper bound. This yields

$$
0.74456832930 < \min(S-P) < 0.74456832933.
$$

The previous [0.694318240 lower bound](../findings/SWG-F-0011.json) remains valid. An actual trajectory need not pass through the minimizing corner.

### One millimetre suffices under the source's tighter constant

Eqs. 61 and 68 give $b_0=1/(2^{32}10^{120})$ and $32b_0+\sqrt{b_0}/2<10^{-65}$. With the same hypotheses, the proof in §2 works for $e=10^{-65}$. Then $6859001(1-e-e^2)>6859000$. At peak $0.9c$, **6,859,001 mm** is sufficient for strict clearance. Exactly 6,859,000 mm permits final contact, so this is the smallest whole-mm value with a strict gap under these assumptions. The model offers no engineering tolerance at this precision.

### The specified sequence is prohibitively long

From Eqs. 4, 25 and 61, $L_0=1000$, $0<B_0\le1$, $\alpha_*=b_0/1000$, hence $\kappa_0=L_0\alpha_*B_0\le b_0$. For $\beta=0.9$, $\Xi=\operatorname{atanh}(0.9)>1.4$, already by summing the first eleven positive odd-power terms. Thus $N=\lceil\Xi/\kappa_0\rceil>6\times10^{129}$ pulses **per leg** for this construction.

Each pulse is followed by a spherical contraction lasting $1000\ell_j$ in wall proper time (Eq. 26), or $1000\ell_j/c$ seconds with lengths in metres. In the flat interior $dT/d\tau=\sqrt{1+v^2}\ge1$ during contraction. The same center clock runs through both legs (§§3.2 and 4.1). If $\ell_f\ge1$ m, each $\ell_j\ge1$ m. Restoring $c<3\times10^8$ m/s, contractions alone take more than $4\times10^{124}$ seconds on that clock. This is a lower bound for the published constructive schedule under its stated amplitude cap. Other geometries or different amplitude limits require separate analysis. The program never stepped through these pulses.

A sharper check uses only total shrinkage. Over both legs, $\ell_j-\ell_{j+1}=\ell_j(1-e^{-3\kappa_j})\le3b_0\ell_j$. The cruise preserves radius, so the sum of those decreases is $6858\ell_f$. At $\ell_f\ge1$ m, the central clock therefore records

$$
\Delta T_{\rm contractions}\ge\frac{1000}{c}\sum_j\ell_j
\ge\frac{1000\cdot6858\,{\rm m}}{3b_0 c}>3.27\times10^{127}\,{\rm s}.
$$

This sum explains why a geometric fit alone cannot support a practical travel claim.
