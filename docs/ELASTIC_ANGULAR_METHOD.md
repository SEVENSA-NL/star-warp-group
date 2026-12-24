# Does an elastic wall stay round? Method for MAT-04

[Protocol](../experiments/elastic_angular/protocol.json) · [Code](../experiments/elastic_angular/modes.py) · [Separate energy check](../experiments/elastic_angular/energy.py)

**24 December 2026 · method only, no result.** [The equilibrium study](ELASTIC_WALL.md) found elastic walls that carry GM/(Rc²)=0.375 and are stable against shrinking and growing. This note derives the test for dents, deformations with ℓ≥2.

## Deformation

Units are G=c=1 and L=ℓ(ℓ+1). A prime is d/dr. The background is $-e^{\nu}dt^2+e^{\lambda}dr^2+r^2d\Omega^2$ with $e^{-\lambda}=1-2m/r$. In Regge-Wheeler gauge the static even-parity deformation multiplies $g_{tt}$ by $1+H_0Y$, $g_{rr}$ by $1+H_2Y$ and the angular part by $1+KY$. Matter moves by $\xi^r=wY$ and $\xi^\theta=v\,\partial_\theta Y$.

The material is isotropic and hyperelastic, with relaxed radius X(r). To first order the logarithmic strains change by

$$
\delta e_r=\tfrac12H_2+w'+w\frac{X''}{X'},\qquad
T\equiv\delta e_\theta+\delta e_\varphi=K+2w\frac{X'}{X}-Lv .
$$

They give the Eulerian stress changes $\delta p_r$ and $\delta p_t$ through the energy per particle, and $\delta\rho=-(\rho+p_r)\delta e_r-(\rho+p_t)T$. The remaining stresses are the traceless hoop part $\tau=-2\mu nv$ and the shear part $T^r{}_\theta=S\,\partial_\theta Y$ with

$$
S=-2\mu n\,\frac{d}{1-e^{-2d}}\,e^{2e_t-\lambda}\left(X'^2w+X^2v'\right),\qquad d=e_r-e_t .
$$

## Equations

Einstein's equations give two algebraic relations

$$
H_2=-H_0-16\pi r^2\tau,\qquad H_0'+K'=Z\equiv\tfrac12\nu'(H_2-H_0)+\frac{H_0+H_2}{r}-16\pi e^{\lambda}S,
$$

$$
(L-2)e^{\lambda}K=r^2\nu'K'+2r(Z-H_2\nu')-Le^{\lambda}H_0-2H_2-16\pi r^2e^{\lambda}\delta p_r ,
$$

and one second-order equation for $H_0$ from $R^t{}_t$. Together with the two components of energy-momentum conservation and the definitions of $\delta e_r$ and S, this is a sixth-order linear system for $(w,v,\delta p_r,S,H_0,H_0')$. The equation for K' is not integrated, so it checks the field and conservation equations for given stresses. It does not test the material law or the edge conditions. The numerical K satisfies it with second-order convergence, also at compactness 0.30 and 0.37 on walls outside the protocol.

## Boundary conditions

- Cavity: $H_0\propto r^\ell$.
- Outside: the decaying static solution $z^{\ell+1}(1-z)^{-1}F(\ell-1,\ell+1;2\ell+2;z)$ with $z=2M/r$. No incoming tide.
- Free faces: $\delta p_r=-w\,p_r'$ and $S=p_tw$ on the material side.
- The displaced edge gives $[H_0']=\tfrac12\nu'[H_2]-8\pi e^{\lambda}w([\rho]+2[p_t])$. With free faces K is then continuous, which is tested.

Three solutions are regular in the cavity and three conditions remain outside. A zero of their determinant is a mode of zero frequency.

## Why a zero-frequency mode matters

The wall does not rotate and has no friction, and its material has an energy function. The linear dynamics then conserve a quadratic energy apart from gravitational waves, which carry energy away. If every even-parity deformation of a given ℓ has positive energy at the start of the path, and short waves keep a real speed, the lowest energy can become negative only by passing through a static mode. This is the standard argument for static stars. We assume it for the elastic wall and do not prove it here. The starting point is checked with a Newtonian energy estimate at compactness 0.01, and the wave speeds at sampled points of the path.

## Checks before registration

A second code uses none of these equations. It takes the Newtonian energy of the same finite strain material and finds the lowest eigenvalue of its second variation. For six unregistered walls with A/B from 0.7 to 0.97 the onset strain from both methods agrees to about 1e-5 or better. Thin walls approach the published limit in [the thin-wall study](ANGULAR_STABILITY.md) within 0.2% at 1% thickness.

The Newtonian comparison does not test strong gravity. There the unit tests cover three things: the unused Einstein equation, the continuity of K at a free face, and the stresses, which are compared with the nonlinear material law of a slightly deformed wall.

A separate AI agent derived the linearized Einstein tensor and the edge conditions itself. Our solutions satisfied them to about 2e-8 and 1e-10 on unregistered walls. It asked for the stress test, which was missing, and narrower wording. Its scripts are not archived. It ran in a shared session, so this is not external replication. It also scanned two unregistered walls, listed in the protocol.

## Limits

The analysis is linear and covers even-parity ℓ=2 to 12. Twisting deformations and ℓ=1 are not tested. The material is assumed and not known in nature. Rotation, friction, cracks, defects and the making of such a wall are outside the model. A wall that passes shows no propulsion or FTL.
