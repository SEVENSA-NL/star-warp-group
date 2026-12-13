# A causal material-source increment: a moving source and support with two elastic ports

Status: original reduced-model derivation and preregistered implementation. Execution status belongs to the immutable result JSON, not this document. This is a linear transverse mechanical surrogate, not a gravitational absorber, a measured material, or a full apparatus stress-energy tensor.

## Why this task is needed

The new source is [Mohsenvand, arXiv:2612.16383v1](https://arxiv.org/html/2612.16383v1), particularly sections 2.1, 2.4, 3.5, 5 and Appendix B. Its comparison concerns response moments and assumptions on localized, minimally coupled, bounded-stress test matter. Prescribing an impedance boundary supplies a scattering problem; it does not supply the matter, supports and source that realize it. The distinction between an imposed boundary response and a material realization is the starting point here. The Schwarzschild table arithmetic alone does not demonstrate controllable negative null energy or transport.

The general method of retaining boundary work in a field Hamiltonian is standard; see [van der Schaft and Maschke, Hamiltonian formulation of distributed-parameter systems with boundary energy flow](https://doi.org/10.1016/S0393-0440(01)00083-3). The specific small model, parameter choices, controls and implementation below are our own benchmark choices, not a newly discovered physical effect.

## 1. Explicit degrees of freedom

Three colocated transverse coordinates are retained:

- Material junction: q, mass m=1 kg.
- Moving support: X, mass M=2 kg, connected to q by k=5 N/m.
- Prepared pump mass: Y, mass P=3 kg, connected to q by h=7 N/m.

Two distinct elastic wave ports meet at q. The measurement port has impedance Z0=1 kg/s. The reservoir port has Zr=3/2 kg/s. Both have transverse wave speed v=3 m/s, density per length rho_j=Z_j/v and tension T_j=Z_j v. These are illustrative exact rational model inputs, not inferred properties of a candidate warp material.

Each finite string has length 360 m and a free transverse far end. The frozen run ends at 60 s, before either outgoing front reaches its far end at 120 s. Within this window the exact outgoing solution is

\[
 \rho_j u_{j,tt}=T_j u_{j,xx},\qquad
 u_j(0,t)=q(t),\qquad
 u_j(x,t)=q(t-x/v)\,\Theta(t-x/v).
\]

The history is q(t)=0 before t=0. The step notation is an analytic domain of dependence; the implementation never computes a tiny negative-time response and then deletes it. A point at x=6 m cannot respond before t=2 s. The finite masses are at the same ideal junction: no instantaneous spring coupling between spatially separated actuators is being asserted.

The reservoir is a separate propagating field. Its finite extent gives later recurrence; no permanent dissipative sink is assumed. The reference line masses are 120 kg and 180 kg from rho times length, but these are not a complete apparatus mass because longitudinal tension and its physical supports are still outside this reduced action. Radiation back into the measurement port is recorded as outgoing signal energy, never counted again as intrinsic absorption. A single lossless measurement port by itself has unit steady-state reflected power.

## 2. Action and full reduced equations

The transverse action includes the three kinetic energies, both relative spring energies and the two wave fields:

\[
 L=\tfrac12 m\dot q^2+\tfrac12 M\dot X^2+\tfrac12 P\dot Y^2
 -\tfrac12 k(q-X)^2-\tfrac12 h(q-Y)^2
 +\sum_j\int_0^{L_j}
 \left(\tfrac12\rho_j u_{j,t}^2-\tfrac12T_j u_{j,x}^2\right)dx.
\]

Boundary compatibility is imposed at the junction. Eliminating the outgoing characteristics gives

\[
 m\ddot q=-k(q-X)-h(q-Y)-(Z_0+Z_r)\dot q,
\quad M\ddot X=k(q-X),\quad P\ddot Y=h(q-Y).
\]

The apparent damping is energy transport into fields included in the action. It is not discarded loss. Initial data are q=X=Y=dot(q)=dot(X)=0 and dot(Y)=0.1 m/s. Thus the prepared source carries exactly 0.015 J and 0.3 kg m/s of transverse momentum. The preparation impulse belongs to the initial condition; it is not free energy. The source receives no external work after preparation in the main calculation.

With an incident measurement-port displacement f(t), the material equation receives +2 Z0 dot(f). The outgoing displacement is q-f. A separate applied pump force F adds F/P to ddot(Y), and its work is F dot(Y). These inputs are required for an externally driven extension and must be budgeted if used. The confirmatory free run does not use either input.

## 3. Exact conservation identities

The local mechanical energy is

\[
 E_{\rm loc}=\tfrac12m\dot q^2+\tfrac12M\dot X^2+\tfrac12P\dot Y^2
 +\tfrac12 k(q-X)^2+\tfrac12h(q-Y)^2.
\]

For the outgoing initial-value problem,

\[
 E_j(t)=Z_j\int_0^t\dot q(s)^2ds,\qquad
 E_{\rm loc}+E_0+E_r=E_{\rm init}.
\]

The conserved transverse momentum is

\[
 P_{\rm total}=m\dot q+M\dot X+P\dot Y+(Z_0+Z_r)q=P_{\rm init}.
\]

The field contribution follows from rho_j times the integral of u_{j,t}; the springs only exchange internal momentum because they act on coordinate differences. Holding X fixed would remove this closure unless the anchor's impulse were separately retained.

With the state z=(q,X,Y,dot(q),dot(X),dot(Y)), the code independently checks the exact rational matrix identities

\[
 A^T H+HA+2(Z_0+Z_r)e_4e_4^T=0,\qquad \ell^T A=0,
\]

where E_loc=z^T H z/2 and ell^T z is total transverse momentum including the outgoing field history. Numerical field energies are then integrated directly from dot(q)^2; they are not defined by subtracting local energy from the input. This avoids a tautological numerical conservation test.

If the reservoir energy is omitted, the observed deficit must equal E_r. This is an explicit negative bookkeeping control, not a physical conservation violation.

## 4. Dynamic impedance, finite response and limitations of control

For a separate harmonic half-line scattering idealization the device impedance is

\[
 Z_{\rm dev}(s)=Z_r+ms+
 \frac{kMs}{Ms^2+k}+\frac{hPs}{Ps^2+h}.
\]

For an incoming measurement wave,

\[
 r=\frac{Z_0-Z_{\rm dev}}{Z_0+Z_{\rm dev}},\qquad
 \Gamma_r=\frac{4Z_0 Z_r}{|Z_0+Z_{\rm dev}|^2},\qquad
 |r|^2+\Gamma_r=1.
\]

The reservoir is the distinct second port in this identity. This stationary formula assumes a half-line or a matched continuation; it is not the infinite-time absorption of the finite closed strings used in the early-time source calculation. In the limit Zr=0, the device is lossless in steady state and |r|^2=1. At the internal undamped branch resonances the reflection has a finite limiting value and Gamma_r tends to zero; solving the full local matrix avoids dividing directly by a divergent branch impedance.

At high angular frequency,

\[
 \Gamma_r(\omega)\sim\frac{4Z_0Z_r}{m^2\omega^2}.
\]

The finite inertial model therefore ceases to be a broadband perfect absorber. This is a constructive control for the hidden dynamics behind a fixed impedance, not a derivation of the paper's gravitational partial-wave cross sections.

An exact controllability matrix tests an ideal force input on the pump mass. An exact observability matrix tests the local q measurement. Rank six at the frozen parameters is a statement about this six-state linear system with unrestricted ideal force. It does not establish a finite-energy, bounded-amplitude, remotely implemented controller. A negative control makes k/M=h/P: then an internal antisymmetric motion is invisible to q, so generic observability must not be extrapolated to all materials.

Passivity gives no growing energy mode for positive parameters. The free translation mode has eigenvalue zero; absolute displacement is not asymptotically driven back to zero. For ideal half-lines the asymptotic common displacement, if all relative modes decay, is P_init/(Z0+Zr)=0.12 m. This is not a demonstrated shutdown/reset protocol.

## 5. Frozen experiment and interpretation

`source_protocol.json` freezes units, initial conditions, duration, frequencies, controls and failure limits. `run_source_model.py --output PATH` calls the implementation. The repository's shared research runner supplies STOP checks and persistent attempt admission. No historical W1, LOCAL-PUMP or QNM run is replayed.

The bounded suite checks exact algebra, an independent numerical integration route, independently integrated field energies, strict delayed signal support, zero/opposite pump controls, energy hidden by reservoir omission, two-port scattering, lossless one-port behavior, high-frequency roll-off, neutral translation, a dark-mode control and input rejection. Floating-point quadrature estimates are recorded as estimates; this suite is not an interval certificate for the gravitational integrals.

## 6. Source completeness contract and remaining physical work

| Required object | Current delivered scope | Remaining acceptance condition |
| --- | --- | --- |
| Material response | Positive masses/springs; causal wave ports | Measured frequency/temperature constitutive law, range of linear validity and material failure limits |
| Pump and support | Both finite moving masses retained | Actual actuator/controller and three-dimensional supports, preparation/recharge work and bounded control limits |
| Reservoir/loss path | Explicit propagated transverse wave energy and momentum | Finite material reservoir, recurrence/heat and longitudinal stress accounting |
| Causal behavior | Exact finite-speed port characteristics | Full material principal symbol with characteristics inside the spacetime light cone; causal boundary transmission and feedback |
| Conserved source | Exact reduced energy and transverse momentum | Full Hilbert stress tensor of fields, material, supports, reservoir, pump and interactions |
| Gravitational absorption | No gravitational coupling claimed | Reproduce elastic-sphere modes and channel coupling, include retardation and independently certified tails |
| Null-energy moments | No new ANEC measurement or source claim | Complete T_mu_nu along complete rays; equilibrium/edge stresses, stationarity and model-domain checks |
| Transport/warp | No metric evolution or FTL result | Solve admitted Einstein-matter initial/boundary problem and all earlier programme gates |

A suitable next theoretical representation is a covariant elastic material map phi^A, strain h^{AB}=g^{mu nu} partial_mu phi^A partial_nu phi^B, and stored-energy density rho(h). With signature (-,+,+,+),

\[
 S_{\rm mat}=-\int\sqrt{-g}\,\rho(h)\,d^4x,
\quad
 T_{\mu\nu}^{\rm mat}=2\rho_{,h^{AB}}\partial_\mu\phi^A\partial_\nu\phi^B-\rho g_{\mu\nu}.
\]

The actuator, reservoir, field and interaction actions must be specified together and varied together. Prescribed coefficients, a boundary impedance or a pump profile cannot silently stand in for those degrees of freedom. On-shell conservation must include all components and any admitted external work. The exact material function rho, its boundary stresses and its measurable parameters are not yet supplied.

[Beig and Schmidt, Relativistic Elasticity](https://arxiv.org/abs/gr-qc/0211054) provides a primary formulation with a symmetric hyperbolic system under explicit material assumptions. Hyperbolicity, positive stored energy and causality are distinct gates; none follows from a fitted absorption spectrum alone.

For the paper's static spherical setting, both radial and tangential stresses must enter the null projection. A vacuum-energy region plus its supporting shell is a warning against assigning the region's tensor to the entire object. A response ratio above one would first challenge the joint realization assumptions; it would not, by itself, identify a controllable negative-energy source.

The present benchmark closes a genuine omitted-reservoir/support bookkeeping problem within its declared reduced action. It does not close the programme's complete material-source gate.
