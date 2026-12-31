# A uniform recovery gap from the preparation commutator

## Record check

[Design AJ](DESIGN.md), [N and O](PREPARATION.md), [AD](CLASSICAL-LABEL.md), [AE scalar comparison](FULL-ACCESS.md), [AI](TWO-QUESTIONS.md), [source log](bibliography/). Reopen 1828-35 by imposing a state-weighted condition. The relative bound below uses the strict separation of the scalar and matrix maxima, not AE's two-level measurement theorem. No priority clearance.

## EC1828AJ · PROVED · Simultaneous stability of preparation and readout

Use two centered symmetric score columns x=(x₁,x₂) of finite entropy curvature at a faithful normal state of an arbitrary von Neumann algebra. Fix the units of the two axes. For any shared classical readout, including after a restriction, let F denote its actual Fisher trace, Γ=K−F and I the summed squared labelled recovery error for the composite readout as in AD. Set

    W=||x||²>0,   c=2|Im〈x₁,x₂〉|/W,   C=C_* of AD,   d=c_max of AE,

where d denotes the maximum of (1+v−2h)/(g−1), not a commutator. Thus 1<d<C. Define

    β=(C−1)/C,      A=3+4/β,
    B=(C−1+2/β)/(C−d) + 1+2/β,
    κ=(C−1)/(A B).

Then

    C Γ−I ≥ (C−1) c² W/A²,
    I ≤ (C−κ c) Γ.

In fact Γ>0 always implies I<C Γ, even at c=0. The constants in these improvements are sufficient, not asserted sharp. They are independent of dimension, measurement alphabet, inclusion and spectral gap.

### Proof

By homogeneity set W=1 until the end. In the real doubled score space use y=Px for the two prediction columns of AD (the same map P on each coordinate). Write D=F−||y||²=(x,y)−||y||²≥0 and S=CΓ−I. Put

    b=(C−h)/(C−v),     f=Cg−1−(C−h)²/(C−v).

These are even modular multipliers in AD's half-log frequency convention. Since 0≤v≤h≤1, β≤b≤1. Positivity of AD's pencil gives f≥0. Completing its square yields exactly

    S=C D + ||√(C−v)(y−bx)||² + (x,f x).

All unbounded terms are forms dominated by finite curvature. Put t=√(S/(C−1)). Then ||y−bx||≤t, D≤t². Write M=(x,b(1−b)x). Expanding D at bx gives

    D=M+((1−2b)x,y−bx)−||y−bx||².

Consequently M≤t+2t². More precisely D+||y−bx||²≤t² by the same completed square, so M≤t+t². Hence

    (x,(1−b)x)≤(t+t²)/β,      1−F≤(t+t²)/β+t.

For the preparation term let T be the signed contraction of N, so c=|(x,Tx)|. It commutes with b since b is even and acts identically on both coordinates. The commuting pointer dilation in N gives |(y,Ty)|≤D: use the two real posterior reports, whose total second moment is F and whose compressed columns are y. For unbounded reports use simple L² approximations, passing both Gram products and second moments to the limit. Thus

    c ≤ D + 2t + (x,(1−b²)x)
      ≤ t² + 2t + 2(t+t²)/β.

Here the middle comparison replaces y by bx using ||y||,||bx||≤1, and the remaining difference is bounded by commuting T through √(1−b²). For t≤1 this gives c≤A t. For t>1 use c≤1. This proves the first bound after restoring scale.

For the second, the scalar identity

    f=C(g−1)−(1+v−2h)−(h−v)(1−b)

and the definition of d give (C−d)(g−1)≤f+(1−b). Therefore for t≤1

    Γ=(K−1)+(1−F) ≤ [S+(t+t²)/β]/(C−d)+(t+t²)/β+t ≤ B t.

This also proves that zero slack forces zero deficit. For positive Γ and t≤1 it follows that S/Γ≥(C−1)t/B≥κ c. For t>1 use I≤4 by contraction of the conditional returned score T_a y (AD's rotated sech multiplier), so Γ≤(S+4)/C. Then S/Γ≥C(C−1)/(C+3)≥κ c since (C+3)/C<4 while A>7 and B>1. Scaling back proves the claim. Conversely Γ=0 forces S=I=0 by AD.

### Interpretation

The conclusion is uniform over all optimal readouts when they exist and applies along any optimizing sequence. Near equality at positive Γ forces both normalized mean commutator and normalized deficit to approach zero: if S/Γ→0 then t→0 by the last two cases and Γ/W≤Bt in normalized notation. AI realizes precisely this degenerating regime. The rate κ is not a proposed experimental sensitivity.

## EC1828AK · NO-GO · Absolute commutator without variance control

Fix a desired absolute mean commutator magnitude m>0 for bounded score pairs, without any common norm bound. For each sufficiently large AI instance form a direct sum with a biased qubit of reference diag(3/4,1/4) and Pauli X,Y scores. Use reference weights 1−ε, ε, with both score pairs centered in their own sectors. The qubit contributes absolute mean commutator one before weighting and AI contributes zero. Read the central sector and the respective optimal PVMs (AE supplies the qubit optimum). This is full-access optimal by refinement and conditional expectation. The labelled errors and deficits add with the same weights since the modular action and posterior predictions split by sector.

Choose ε=1/n² for polygon size n. AI gives Γ of order 1/n with positive leading constant. The added qubit therefore changes the limiting ratio by zero. Multiply both scores everywhere by √(m/ε). This preserves optimality and I/Γ and fixes the absolute mean commutator at m. Every instance still has bounded scores and a local positive affine model, with no uniform neighborhood promised. Thus the sharp supremum remains C under an absolute mean commutator alone. This does not impose an operator commutation relation.

## OPEN

Determine the sharp tradeoff at fixed c>0, or derive a stronger test on actual canonical scores under an explicit energy constraint. The form commutator used here is defined on score columns. Applying it to a physical canonical pair requires a state, units, domains and a verified statistical model.

## EC1828AL · PROVED · Energy-priced gap for actual Weyl shifts

### Record check

[Fixed shifts Q](FIXED-SHIFT.md), [canonical domains](../phase-1768-canonical-envelope/FINAL-MEMO.md), [design AL](DESIGN.md). The following corollary uses the normalized deficit estimate of AJ. It does not identify generators with scores.

Use the dimensionless Schrödinger signal and optional spectator of Q with a faithful normal joint state. The signal position acts by multiplication on its maximal square-integrable domain and momentum by −i times the weak derivative on H¹ of the line, tensored with spectator identity on their natural domains. Encode the two local parameters by exp(iθ₂Q) exp(−iθ₁P). Require finite least summed entropy curvature K of the shift velocities. Impose an energy budget

    〈(Q²+P²)/2〉 ≤ E

in oscillator units, using the quadratic form sum on the intersection of the two operator domains. This uses a chosen oscillator scale and is not a bound on free kinetic energy alone. Write V=Var Q+Var P≤2E. Faithfulness gives V>1. Use W for the squared length of the **score** pair, distinct from V.

For every shared readout in AJ,

    I ≤ [C−(C−1)/(12 B² E²)] (K−F).

Indeed Q gives the signed spectral probability ν of the generator pair with first moment 1/V from the weak canonical pairing. Write m_j=∫ z^j dν. Then W=4 V m₂>0 and

    Γ/W ≥ K/W−1 = ∫ z²[g_N(z)−1] dν / m₂
          ≥ m₄/(3m₂) ≥ m₂/3 ≥ 1/(3V²),

where g_N(z)=atanh(z)/z, and the series, variance of z² and variance of z give the respective inequalities. This survives cancellation in m₃, which sets the signed score commutator after normalization. For normalized t=√[S/((C−1)W)]≤1, AJ gives Γ/W≤B t, so S/Γ≥(C−1)Γ/(B² W). For t>1 the lower bound C(C−1)/(C+3) from AJ is stronger than (C−1)/(3B²V²) since B>3 and V>1. Substitute V≤2E. No optimality of the energy dependence is claimed.

The price applies to recovery from measurements of local displacement parameters. It gives neither simultaneous sharp position and momentum nor a direct detector bandwidth prediction. The energy scale is part of the model. The sharper fixed-budget envelope remains open.

Update: [AM–AN](ENERGY-RATE.md) improve the uniform inverse-square guarantee to sharp inverse-energy order.
