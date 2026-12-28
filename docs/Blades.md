# The first-order symbol across all Clifford grades

28 December 2026 · [P0-B2](https://github.com/SEVENSA-NL/star-warp-group/issues/43) · [Lean](../formal/Blades.lean) · [Raw blocks](Grade.md) · [Vector test](Modes.md)

**The kernel has larger dimension at nonzero null momentum under either rule.** In this model higher grades cannot repair a rejected vector input. A large kernel already exists away from the null cone. Its dimension cannot be read as a count of physical waves.

| Rule | Non-null kernel | Nonzero null kernel | Increase |
| --- | ---: | ---: | ---: |
| CCC | 106,498 | 114,688 | 8,190 |
| CAA | 98,464 | 106,630 | 8,166 |

These are real dimensions from the block count below. Lean proves the reduced kernel tests and the numerical arithmetic. The passage from Clifford algebra to the blocks and the count of independent parameters remain hand derivations.

## Scope and factorization

Start from [Weinstein, working draft v1.0, pp. 43–45, (9.2–15)](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43) under the [same degree and trace conventions](Grade.md) and [simultaneous linear dressing quotient](Dressing.md). Use one real copy of the full Clifford algebra in signature (7,7), with the two CAA phases already included. Allow all grades 0 through 14. We have 14 times 2¹⁴ = 229,376 real coordinates before any further physical restrictions. The derivative acts on the shifted torsion. This is the frozen first-order principal symbol, with background and metric held fixed. No second-order, lower-order or matter equations are imposed. The choice of this amplitude space and the admissibility of its test fields require separate physical justification.

Use an adapted signed orthonormal frame. Identify each form axis with its vector by the metric. A unit generator U squares to sᵤ = ±1. With nonzero momentum along K, remove its overall scale. For a common basis blade T choose the internal amplitude on U to be sᵤ yᵤ U T. On output axis V expand in K V T. Multiplication by the fixed generators is an invertible signed permutation of blades. This covers every input and output exactly once for each form axis, including the axial row V = K.

Write a, b and c for the signs in TK = aKT, TU = bUT and TV = cVT. A sign is (−1) raised to the grade of T minus the indicator of axis membership. Every sign pattern occurs once. Indeed the product of the 14 signs gives the grade parity, so the signs recover every membership bit.

Write λ = −1 for CCC and +1 for CAA. Let B(x,y) = xy + λyx, N(x,y,z) = λ B(x,B(y,z)), and use ordinary commutators in the direct terms. The [trace-transposed symbol](Grade.md) acts on an internal input X by

    Hᵥᵤ X = 2[g,X] + 2[g′,X] + N(V,K∧U,X) − N(K∧V,U,X)
    g = (U·V)K − (K·V)U        g′ = (U·V)K − (K·U)V.

In the bases above the entries of H, before division by four, are

| Input and test | Entry |
| --- | --- |
| Both transverse | −2λ(1+abc) + (1−a)(c−b) + 4(1+a)δᵤᵥ |
| Only test axial | (λ+a−2)(1−b) |
| Only input axial | (2−λ−a)(1+c) |
| Both axial | 0 |

For instance B(KU,UT) = (1−λab)sᵤ KT for U transverse. The two transverse nested terms together contribute λ[(−1+λc)(1−λab)−(1+λb)(1+λac)]. On the diagonal this reduces with the direct terms to (4−2λ)(1+a). Substituting K for V or U removes one bivector and gives the axial expressions. Theorems `transverse`, `sameAxis` and `axial` check the signed simplifications. The signature signs cancel against the input weights. No longitudinal equation has been dropped.

## Non-null momentum

Partition the 13 transverse axes by commutation sign into sets of sizes p and q. Let P and Q be the sums of their y entries and z the axial entry. The Lean predicate `passes` sums the table by sign class, keeping the diagonal increment separate. The four equivalences `cccPlus`, `caaPlus`, `cccMinus` and `caaMinus` give the following kernel conditions.

| Rule and a | Conditions | Free parameters |
| --- | --- | ---: |
| CCC + | All positive-class entries equal −z/(p+2). Negative-class entries vanish. | 1 |
| CAA + | Twice each entry equals its class sum. | 1 + [p=2] + [q=2] |
| CCC − | Q=0. If p>0 then z=0. | 12 + [p=0] + [q=0] |
| CAA − | Q=0. If p>0 then z=0. If q>0 then P=0. | 11 + 2[p=0] + 2[q=0] |

Here [condition] is one if true and zero otherwise. Theorem `resonance` shows why a class whose entries equal half its sum contributes a parameter only when it has size two. In the last two rows a sum condition removes one parameter only from a nonempty class. There are 2¹³ patterns per a and 78 choices for a class of size two. This yields the first column by `nonNullCounts`.

## Null momentum

Take K² = 1, L² = −1 with K perpendicular to L and momentum K+L, up to scale. Pair a blade T with T′ = LKT and choose the representative commuting with K. Write β for the sign of T at L. The partner reverses exactly the signs at K and L. The other twelve axes are spectators. Their positive and negative classes have sizes p,q with p+q=12. Use the same signed input convention for both blades.

Let Mᵢ(T) be the preceding single-axis matrix H/4 with axis i. In the output bases KVT and LVT the two sets of rows are

    M_K(T)y − E M_L(T′)y′ = 0
    M_L(T)y − E M_K(T′)y′ = 0.

E has diagonal −1 at K,L and +1 elsewhere. This follows from L V L K T = −Eᵥ K V T and K V L K T = −Eᵥ L V T. For each V the output basis for the second row is the first basis with paired blade labels up to a sign. Different pairs do not overlap.

Call the entries of y at K,L respectively A,B and those of y′ C,D. On the spectators let X,Y denote the two classes of y and Z,W the corresponding classes of y′. Their sums are P,Q,R,S in that order. In Lean the spectator sets are subsets of the same 13 available indices as before, with one index unused. The four paired theorems start from the two sets of rows after substitution of β and λ, omitting repetitions and identically zero rows. The equations below are pointwise on the designated classes, so an empty class gives no such equation.

### CCC

- **β = −1** (`cccOpposite`). B=C=0, Y=W, Q=S and 2(X−Z)=D−A−P+R. Choose all 12 partner spectator entries and D freely. If p>0 choose the common difference t=X−Z, giving A=D−(p+2)t. Otherwise choose A directly. This gives 14 parameters.
- **β = +1** (`cccSame`). Y=0, Q=0, 2C=A+3B+P−2S, 2D=3A+B+P−2S and 2X=3(A+B)+P−2S. Choose the 12 partner spectator entries and A. For p>0 choose the common X=t and solve 3(A+B)=(2−p)t+2S for B. Otherwise choose B directly. Again there are 14 parameters.

### CAA

- **β = −1** (`caaOpposite`). B=C=Q=S, Y=W, 2(X−Z)=P−R and, if q>0, A=D−P+R. The difference X−Z obeys the size-two test. The 12 partner spectator entries and D are free. This gives 13 + [p=2] + [q=0] parameters.
- **β = +1** (`caaSame`). R=0, B=C+P+S, A=D+P+S, 2X=C+D+2P+S and 2Y=Q. For p>0 the sum R=0 removes one partner spectator parameter. Choose D and the common X=t, then C=(2−2p)t−D−S. For p=0 both C and D are free. This gives 13 + [p=0] + [q=2] parameters.

There are 2¹² pairs for each β and 66 ways to choose two spectators. The theorem `nullCounts` checks the resulting totals and the increases. The kernel is already large at a pure time covector, so the equations do not uniquely determine all time derivatives at principal order.

## Can higher grades restore the excluded vector input?

No, within these symbol assumptions. For a non-null block the reduced equations separate by the sign of the input generator through T. For a null pair with β = −1 the equations separate into (A,D,X,Z) and (B,C,Y,W). With β = +1 they separate into (A,B,C,D,X,W), (Y) and (Z). Read the equations after eliminating R=0 where applicable. Each listed group has a single input grade. Indeed multiplying by an axis in the blade lowers the grade by one and multiplying by an absent axis raises it by one. For β = −1 the partner replaces one axis by the other. For β = +1 the partner adds both axes or removes both, depending on parity. These facts give the stated groupings for either parity. Thus projecting a kernel element onto any input grade retains a kernel element. This argument concerns the kernel, even when individual rows before elimination mix grades.

Consequently the [rejected vector examples](Modes.md) still fail if only higher grades are added. Other vector amplitudes at the same momentum can still change that conclusion. The excess null directions are a reason to test constrained evolution, including secondary constraints, gauge identifications and lower-order terms. They do not prove propagating polarizations, stability, causal propagation or a physical choice of time.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal analysis. External replication remains open.
