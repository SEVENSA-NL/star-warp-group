# Six research priorities · derivations and limits

[Pre-registration](https://github.com/SEVENSA-NL/star-warp-group/issues/6#issuecomment-7982413189) · [Inputs and rules](../experiments/six/protocol.json) · [Code](../experiments/six/run.py) · [All results](../results/six-20261223/six.json) · [Replication and lab protocol](SIX_REPLICATION.md) · [Nederlands](SIX_REPORT_NL.md)

On 23 December 2026 one bounded offline calculation evaluated six questions. Analytic expectations and published observations were known in advance. The comparison uses **two distinct model families**. The first is a massive radiating shell. The second prescribes an interior shift in a spacetime with flat spatial slices. Neither result transfers directly to the other. We used $G=c=1$ in the derivations. Exact rational outputs take precedence over rounded displays.

## 1. How much can changing the contraction time buy?

Take the construction of [Bolívar, Abellán and Vasilev, v1](https://arxiv.org/html/2612.29547v1), Eqs. 4, 7–8, 12, 25–28, 32–36 and 61. At peak exterior boost $\beta=0.9$, $\ell_0/\ell_f=6859$. Use $\ell_f=1$ m as a scale reference. This radius permits final contact for an exactly 1 m test sphere. The comparison holds the pulse sequence, total rapidity and end radii fixed. It compares elapsed **central proper time during acceleration and braking**, with zero coast. Neither travel distance nor Earth arrival time is fixed.

Let $b_0=1/(2^{32}10^{120})$. Each pulse has $0<\kappa_j\le b_0$. Write $\delta_j=1-\exp(-3\kappa_j)\le3b_0$. For a spherical contraction replace 1000 in Eq. 26 by $\lambda_j$ while keeping the same smooth step $H$. Then

$$
R=\ell_j[1-\delta_j H(\tau/(\lambda_j\ell_j))],\qquad
|v|<5\delta_j/\lambda_j,\qquad |R\ddot R|<54\delta_j/\lambda_j^2.
$$

The compactness $x=2M/R$ stays between $0.75(1-\delta_j)$ and $0.75$. Both $\lambda_j=10$ and $\lambda_j=1000\sqrt{\delta_j}$ stay within the original velocity and acceleration box. For the latter the acceleration bound is $0.000054$. Every phase has positive duration and smooth ends. If $\lambda_j=\delta_j$, the mean absolute radial rate is one, violating the $10^{-4}$ limit. The admissible rescalings are kinematic profiles. We have no demonstrated actuator capable of enforcing them.

Let $A=1000\sum_j\ell_j/c$. During spherical contraction the center rate is $dT/d\tau=\sqrt{1+v^2}$. The original contraction time lies in $[A,(1+5\times10^{-9})A]$. During each normalized pulse the equatorial clock satisfies $dT/du=\sqrt{1-2m-a^2}$. Since $3(1-3b_0)/8\le m\le3/8$ and $|a|\le b_0/1000$, the total pulse time is $pA$ with $0.49<p<0.52$, also on reflection. The ratio of original to modified duration is $(p+d)/(p+d')$, where $d,d'$ are the corresponding contraction times in units of $A$. It decreases with $p$ when $d>d'$. The same pulse term appears in numerator and denominator.

| Contraction factor | Conservative duration gain | Tenfold gain |
| --- | --- | --- |
| 10 | 2.8679 to 2.9801 | Excluded |
| $1000\sqrt{\delta_j}$ | 2.9230 to 3.0409 | Excluded |

Even removing all connecting time leaves a pulse floor. The old radius sum already gives over $1.60\times10^{127}$ central seconds for pulses alone. Section 5 tightens this. No individual pulse sequence was iterated.

## 2. Constant local volume and an energy penalty

Follow [Natário, gr-qc/0110086v3](https://arxiv.org/pdf/gr-qc/0110086), §§1–2. In a unit-lapse, flat-slice metric $ds^2=-dt^2+|d\mathbf x-Xdt|^2$, the normal congruence has expansion $\nabla\cdot X$ and energy density $16\pi\rho=(\mathrm{tr}K)^2-K_{ij}K^{ij}$ with $K$ the symmetric spatial gradient of $X$.

Set inner radius $R=1$ m, dimensionless core shift $b=0.1$, $s=r/R$, $t=(s-1)/w$ in the wall and $w$ the thickness divided by $R$. In this paragraph $t$ is a profile coordinate. Take $f=1-35t^4+84t^5-70t^6+20t^7$, continued by 1 inside and 0 outside. Primes below differentiate with respect to $s$. In an orthonormal spherical frame let

$$
X_r=b f\cos\theta,\qquad X_\theta=-b g\sin\theta,\qquad X_\phi=0 .
$$

The axial comparator has $g=f$. The solenoidal case has $g=f+sf'/2$. The scalar joins are $C^3$ and the resulting vector joins $C^2$. The latter has zero divergence because $2f+sf'-2g=0$. Its diagonal strain components are proportional to $(1,-1/2,-1/2)f'\cos\theta$ and its radial-angular component is $-b(2f'+sf'')\sin\theta/(4R)$. Volume preservation here refers to local normal-flow elements. It gives no traveler trajectory or stability guarantee.

Write $I=\int s^2 f'^2 ds$ and $J=\int s^4 f''^2 ds$ over the wall. Angular integration gives $E=-b^2 R C c^4/G$ where

$$
C_{\rm axial}=I/12,\qquad
C_{\rm sol}=I/8+\int s^2(2f'+sf'')^2 ds/48=I/12+J/48 .
$$

The last equality follows by parts with $f'=0$ at the joins. The nonconstant shape gives $J>0$. This explains the greater negative magnitude for **every** tested width. Ratios compare equal core shifts and radial widths. Local wall shifts can differ.

| Width / radius | Axial coefficient | Solenoidal coefficient | Magnitude ratio |
| --- | --- | --- | --- |
| 1/4 | 2660/3861 | 864605/15444 | 24703/304 |
| 1/2 | 1645/3861 | 43855/3861 | 1253/47 |
| 1 | 1190/3861 | 13160/3861 | 188/17 |
| 2 | 2135/7722 | 105595/61776 | 3017/488 |
| 4 | 4865/15444 | 696535/494208 | 19901/4448 |
| 8 | 13685/30888 | 6659695/3953664 | 190277/50048 |

Width 4 gives the smallest solenoidal magnitude **on the grid**. The slice integral is approximately $-1.706\times10^{42}$ J. It is an observer-dependent diagnostic. It cannot be read as fuel expenditure, an ADM mass or a lower bound for all designs.

## 3. A physical source and a necessary sign test

Classical electromagnetic energy density in a local orthonormal frame is $(\epsilon_0 E^2+B^2/\mu_0)/2\ge0$. A negative required normal energy density somewhere already excludes that field as the sole source. Mixing ordinary positive-energy fields cannot fix this sign. No usable exotic source was found here.

As an engineering control, [NIST's optical radiation-pressure experiment](https://www.nist.gov/publications/high-amplification-laser-pressure-optic-enables-ultra-low-uncertainty-measurements) demonstrates kW optical momentum metrology. At 10 kW the calculated ideal net thrust of an isolated collimated photon emitter is 33.36 μN. A separate mirror intercepting an external beam at normal incidence can receive 66.71 μN. The source of that beam recoils. Multiple internal reflections cannot multiply the net momentum of a closed craft. The shell's specified anisotropic emission efficiency of 1/3 would correspond to 11.12 μN at the same instantaneous radiant power. These are comparison forces, independent of any apparatus readout.

At the static endpoints $M_{\rm ext}=3Rc^2/(8G)$. With [CODATA 2022](https://physics.nist.gov/cuu/pdf/wall_2022.pdf) constants, the initial and final exterior masses in §1 are approximately $3.464\times10^{30}$ and $5.050\times10^{26}$ kg. The difference in rest-endpoint energy is $3.112\times10^{47}$ J. The shell's local proper mass is $Rc^2/(2G)$ there. Those masses measure different things. No extra term for hardware, losses, source formation or reserves has been added. Those costs are unknown. The negative slice integral in §2 belongs to another geometry and cannot offset this ledger.

## 4. Static radial stability and passive startup

For a flux-free, flat-inside Schwarzschild-outside shell set $s=\sqrt{1-x}$, $x=2M/R$, $\eta=dp/d\sigma$. The static junction equations give $4\pi R\sigma=1-s$ and $p/\sigma=(1-s)/(4s)$. Differentiating along the static sequence at fixed exterior mass agrees with [Idrissov, v1](https://arxiv.org/html/2610.17629v1), Eqs. 19–23. The linear radial test is

$$
(\omega R/c)^2=(1+3s)(\eta-\eta_*),\qquad
\eta_*=\frac{1+s+s^2-3s^3}{4s^2(1+3s)} .
$$

At $x=0.75$, the equilibrium ratio is 0.25. A linear law $p=\sigma/4$ has the correct static pressure but gives squared frequency −0.75. A locally anchored slope 0.55 is marginal, while 0.60 gives +0.125. If $0\le\eta\le1$, strict radial stability is possible only below $x\approx0.843741892629$. These are local tangents, not a single material operating at all scales. [Pitre et al., v1](https://arxiv.org/abs/2604.05980v1) report growing even-parity modes for the nonspherical cases they sampled. We did not perform a full perturbation evolution.

**Separate analytical startup test.** On a contraction take fixed $M$, $A=\sqrt{1+v^2}$, $B=\sqrt{1+v^2-x}$ and $d=A-B>0$. Solving Eq. 27 of the shell paper for acceleration gives

$$
\ddot R=\frac{AB}{Rd}\left[8\pi R p\!\left(\frac{d}{4\pi R}\right)+d-\frac{x}{2B}\right].
$$

For a passive, locally Lipschitz pressure law depending only on surface density, this is a regular autonomous equation near a static start $R>2M$. If the pressure matches the initial equilibrium, constant radius solves the same initial conditions. Local uniqueness prevents the prescribed spontaneous departure. Otherwise the static initial condition already fails. This obstruction also applies to the revised schedules. A controlled variable, additional material state or flux would change the problem and requires new dynamics.

## 5. Separate check on the old clock bound

We inspected [F0016](../findings/SWG-F-0016.json) internally. To sharpen its rough estimate, integrate the positive symmetric pulse shape on 4096 panels with lower and upper monotone sums. On the first half, enclose each rational exponent with adjacent decimal values and bound its correctly rounded exponential by adjacent values again. Endpoints are exactly 0 and the midpoint is 1. This gives $0.3835731<B_0<0.3840615$. Use the exact sums in the output for subsequent bounds.

Each full step has rapidity $k=b_0B_0$. Its radius loss is a fraction $1-e^{-3k}$ between $3k/(1+3k)$ and $3k$. Each leg has at most one smaller last step. Let $S=\sum_j\ell_j$ in metres. The total radius loss is 6858 m and each last scale is at most 6859 m. Consequently

$$
\frac{6858}{3 k_{\max}}\le S\le
\frac{6858(1+3 k_{\min})}{3 k_{\min}}+2(6859).
$$

Multiplying by the contraction time factor and the clock-rate bounds puts the original contractions between **8.5273 and 8.5383 × 10¹²⁷ s**. The bracket is about 0.1273% wide relative to its lower endpoint. The same scale sum and the 0.49 pulse-rate bound imply more than **4.17 × 10¹²⁷ s** in pulses even with arbitrarily short contractions. These are central seconds at the specified scale. The earlier floor remains valid. This calculation shares assumptions and workspace with the original. Outside replication requires separately attributed evidence.

## 6. Published clock data

The ten Sr pairs are numeric transcriptions of [Zheng et al., Supplementary Table 1, p. 53](https://arxiv.org/pdf/2207.07145v2#page=53), [journal version](https://doi.org/10.1038/s41467-023-40629-8), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Fractional shifts and uncertainties were separated into numeric fields. The expected separation is 2.5 mm per step. No height reconstructed from the measured shift enters the prediction. Pair 1–5 gives $(-11.96\pm2.93)\times10^{-19}$ versus $-10.9073\times10^{-19}$ from local gravity. All ten pair residuals and ten triangle closures pass the declared diagnostic screens. Correlations prevent counting these as independent trials.

The separate corrected [McGrew et al. Yb comparison, v1](https://arxiv.org/abs/1807.11282), Fig. 4, p. 26, gives a difference of −7 with statistical and systematic scales 5 and 8, all in $10^{-19}$. Its absolute standardized magnitude is 0.742. These archival observations test clock analysis. No new laboratory time, anomalous signal or transport measurement is claimed.
