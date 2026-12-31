# A scalar field can fit the exterior and fail inside the source

**P0-2 · SWG-EG-02 · SWG-F-0053 · 31 December 2026**

Chris Klokkers / Sevensa requested a dynamical test of the [static estimator](Verlinde.md). OpenAI Codex translated that request and developed the following model comparison from [9e9379c2](https://github.com/SEVENSA-NL/star-warp-group/tree/9e9379c214cb70c672d89eaa2bab5aef9f9a1225). This is an internal analysis with no independent physical replication.

**Decision.** Reject this family as a universal completion of the stipulated spherical law. It gets the exterior right. In a uniform core the extra inward acceleration is at most half the target, even after adding a density gradient to the source with a reciprocal coupling. This test assumes the extension of a saturated estimator to uniform interiors. It does not exclude other responses or refute emergent gravity in general.

## Inputs and comparison

Work locally on a fixed flat background, with light speed one and time measured as length. Potentials are dimensionless and accelerations have units of inverse length. Set $k=4\pi G$, $a=a_M>0$ and $g_B=GM(r)/r^2$. The weak-field reference from general relativity is the baryonic acceleration $g_B$ alone. The extra inward magnitude $h$ in [Verlinde, equations 7.40–7.42](https://arxiv.org/abs/1611.02269v2) obeys

$$
h^2=a(g_B+kr\rho),\qquad g_{\rm tot}=g_B+h
$$

under the assumptions in the static study. [Yoon, Han and Hwang, equation 3](https://arxiv.org/abs/2601.01715v1) combine magnitudes in quadrature. We compare only the composition rules at identical inputs. At $g_B=h>0$ the two totals are $2g_B$ and $\sqrt{2}g_B$. Their squares differ by $2g_Bh$ in general. Our test uses a potential coupled linearly to mass, which gives addition. Switching the force by hand would change the matter work. Both rules are strictly increasing in nonnegative $h$ at fixed $g_B$.

## Field and energy exchange

Consider one scalar with $v=\partial_t\phi$, $p=\nabla\phi$, positive constant inertia $\chi$ and a fixed origin. Let $b$ be a real dimensionless parameter. We prescribe the scalar and interaction parts of the Lagrangian density

$$
{1\over k}\left({\chi v^2\over2}-{|p|^3\over3a}\right)
-\rho U,\qquad U=\phi-b x\cdot p .
$$

At $b=0$ this is a cubic-gradient model with ordinary coupling. The term in $b$ tests whether one can source the density correction in the target. For $b\ne0$ the origin explicitly breaks translation invariance. The calculation does not supply the momentum of a device defining that origin.

Take fields smooth where differentiated, a finite ball, regular central flux, fixed outer potential, vanishing outer material flux and a source supported away from the boundary. One may also keep the boundary flux explicitly. An exterior field proportional to $1/r$ need not have finite total energy at infinity. Integrate the interaction by parts and vary the scalar. With $F=|p|p/a$ and $D=\nabla\cdot(\rho x)$ one obtains

$$
\chi \partial_t v=\nabla\cdot F-k(\rho+bD).
$$

For matter obeying mass continuity with current $j$, let $K$ and $S_m$ satisfy $\partial_t K+\nabla\cdot S_m=-j\cdot\nabla U$. These are the energy density and flux of the matter before the interaction term. Include other conservative forces in that balance or account for their work separately. Multiply the field equation by $v/k$ and use $\nabla\cdot(\rho xv)=Dv+\rho x\cdot\nabla v$. Then

$$
\partial_t\left[{1\over k}\left({\chi v^2\over2}+{|p|^3\over3a}\right)+K+\rho U\right]
+\nabla\cdot\left[-vF/k+b\rho xv+S_m+jU\right]=0 .
$$

This balances local energy in the specified frame. It assumes the matter work law and gives neither a covariant stress tensor for all components nor a positive bound on the interaction energy.

## Static test with a reciprocal force

On the static branch take $q=\partial_r\phi>0$. Use $M'=4\pi r^2\rho$ and zero integration constant at the regular centre. The enclosed source is $M+b r M'$, so

$$
q^2=a(g_B+bkr\rho),\qquad
h=U'=q-b(q+rq').
$$

In vacuum outside the source $q\propto1/r$, hence $h=q$. In a uniform interior $kr\rho=3g_B$ and $q\propto\sqrt r$. These comparisons are local at positive radii, away from the origin and material interfaces. The regular flux vanishes through an infinitesimal sphere even though $q'$ can diverge at the centre. Write $s=ag_B>0$. Then

$$
q^2=(1+3b)s,\qquad 2h=(2-3b)q,\qquad
4h^2+27b^2(1-b)s=4s .
$$

An inward or zero force requires $b\le2/3$ on this branch. Consequently $h^2\le s$ while the target requires $4s$. At $b=1$ the source gives the desired squared field gradient, but the same coupling gives $h=-q/2$, an outward force. Using $q$ alone for the force would discard the term in $U$ needed for reciprocal work. The result concerns positive gradients and the stated coupling. It is independent of the value of the time coefficient.

## Propagation test

Freeze a static nonzero gradient of magnitude $q$ and hold the density fixed. The spatial Hessian of $|p|^3/(3a)$ has eigenvalues $2q/a$ parallel to $p$ and $q/a$ transversely. Let $R,T$ be squared parallel and total transverse wavenumber and $I=a\chi$. The scalar dispersion and squared group speed for nonzero wavevector are

$$
\omega^2={q\over I}(2R+T),\qquad
|v_g|^2={q\over I}{4R+T\over 2R+T}.
$$

All frozen scalar frequencies are real here. The fastest direction is parallel. The cone fits the background light cone exactly when $2q\le I$. Choosing $I=2q$ at one background just meets the limit there. No finite constant $I$ covers arbitrarily large gradients. At zero gradient and positive constant inertia the spatial Hessian vanishes, so strict wave propagation degenerates.

As a separate control, replace the free kinetic terms in parentheses by $-(|p|^2-v^2)^{3/2}/(3a)$ on the spacelike branch. Its temporal Hessian at rest is $q/a$. This gives $I=q$ and radial squared speed 2, failing our metric-cone test. This is the known deep-regime issue in [Bekenstein, Appendix A, equations A5–A7](https://arxiv.org/abs/astro-ph/0403694v6) for the older relativistic scalar model. We do not apply that result to his tensor-vector-scalar theory.

The frozen test excludes a candidate, without establishing transport, a global initial-value problem or stability of dynamical matter. The gradient coupling also enters the matter equations when density perturbations are allowed. A next candidate must specify those equations, account for the origin, recover both static profiles using one coupling and pass a joint characteristic test before any trajectory calculation.

## Proof scope

[Physics.lean](../formal/Physics.lean), namespace StarWarp.EGTest, checks the derivative of the effective mass and potential from supplied radial derivatives, the expanded energy cancellation, the two force reductions, the core bound, the difference between addition rules and the cone criterion from the supplied symbol. Deriving the action, its applicability, the field equation, boundary terms, matter balance, spherical integration, background derivatives and dispersion law remains outside Lean. [Three symbolic controls](../tests/test_eg_response.py) differentiate the actions and check the force and speed limits. There is no new observation or campaign.
