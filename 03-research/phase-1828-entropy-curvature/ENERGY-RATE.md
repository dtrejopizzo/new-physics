# Sharp inverse-energy order for recovery of Weyl shifts

## Record check

[Design AM](DESIGN.md), [AL and AJ](WEIGHTED-GAP.md), [Q–R](FIXED-SHIFT.md), [AD](CLASSICAL-LABEL.md), [source log](bibliography/). Reopen 1828-38 by restricting the squared score measure to low frequencies and matching the pencil at a rare opposite-sign frequency. The earlier energy bound remains valid. The inverse-square exponent is not sharp for the uniform gap.

## EC1828AM · PROVED · Lower bound on the gap

Keep AL's fixed position and momentum displacement parameters, domains, faithful joint preparations, finite least curvature and arbitrary spectator. Write V for the signal variance sum, W for the score norm squared, Γ=K−F, C=C_* and S=CΓ−I. For any classical readout there is a universal constant L>0 such that

    C−I/Γ ≥ L/V ≥ L/(2E).

Here E bounds the signal oscillator energy including its zero point, and Γ>0 by AL. Use the signed generator frequency z of Q, so v=1−z², g=atanh(z)/z and h=gv. The score spectral probability is dμ=z² dν/m₂ where m_j are generator moments. AJ's Schur complement f=Cg−1−(C−h)²/(C−v) satisfies

    f=(C−1)z²/3+O(z⁴)   as z→0.

Indeed g=1+z²/3+O(z⁴), h=1−2z²/3+O(z⁴), and C−v≥C−1>0. These convergent series allow a fixed 0<δ<1 with f≥(C−1)z²/6 for |z|≤δ. No numerical choice of δ is required.

Set t=√[S/((C−1)W)] and use B of AJ. If t≤τ=min(1,δ²/(6B)), AJ and AL give

    ∫ z² dμ ≤ 3Γ/W ≤ 3Bt ≤ δ²/2.

Thus at least half the score measure lies in the low region U={|z|≤δ}. By Cauchy–Schwarz on the original probability ν,

    ∫_U z⁴ dν ≥ (∫_U z² dν)² ≥ m₂²/4.

The completed square of AJ now gives t²≥∫_U z² dμ/6≥m₂/24≥1/(24V²). Hence S/Γ≥(C−1)t/B≥(C−1)/(√24 B V). For τ<t≤1 use S/Γ≥(C−1)τ/B. For t>1 use S/Γ≥C(C−1)/(C+3). The minimum of the three constant numerators after using V>1 is an admissible L.

## EC1828AN · PROVED · Matching globally optimal shared readout

Let R(E) be the supremum of I/Γ among AL models of signal energy at most E with full access and an attained optimum for the Fisher trace. Then

    C−R(E) = Θ(1/E)   as E→∞.

The same order holds if one instead allows all shared readouts. The upper construction on the gap uses an optimal readout, and AM bounds even arbitrary ones. This is an order result, not a sharp leading constant.

### Feasible rotation of the pointer weights

Fix any positive maximizing half-log frequency u of AD and put q=tanh u. At q let

    a=(C−v)/(C−h)>1,    λ=(a−1)/q.

Then 0<λ<1. To see this, h≤1−2q²/3 and h−v≤q²/3 by the series of AM, hence h+(h−v)/q≤1+1/24. Meanwhile C>25/24: at q=3/5 use vector (13/10,1) in AD's pencil, with g=(5/3)log 2, v=16/25 and log 2<694/1000 by [AB](RECOVERY-AUDIT.md). Substitution gives a positive B_pencil−(25/24)A_pencil quadratic form (both log terms enter negatively). This proves the strict feasibility needed for Q.

### Physical family

For small s>0 choose generator frequencies +s and −q and probabilities 1−p and p via

    p/(1−p)=s³ a²/[q³(1−λs)²],
    V=1/[(1−p)s−pq].

Thus p=(a²/q³)s³(1+O(s)), V=s⁻¹(1+O(s²)). Use R's two independent thermal normal modes with quadrature variances 1/(2s), 1/(2q), and its canonical change of variables with coefficients

    A₀²=V(1−p)s,    B₀²=V p q,    A₀²−B₀²=1.

The position and momentum shifts are always applied to the same laboratory signal. R supplies the unitary implementation, domains and finite actual curvature at each s. The signal energy is V/2. The other laboratory oscillator has energy B₀²/(2s)+A₀²/(2q)=1/(2q)+O(s), since B₀²=O(s²). This prices bare oscillator energies, not apparatus work or finite detector bandwidth.

Use the two linear reports of R with pointer parameter −λ, dividing score components by 1−λz. They commute strongly since

    (1−p)s³/(1−λs)² − p q³/a² = 0.

They attain Q's upper bound by the completed square, which only needs this cancellation, not optimality of the generator law in R's distinct minimization problem. Therefore their joint spectral measurement is globally optimal. The reports equal the posterior scores in L²: for this measurement replacing them by the conditional score densities improves the objective by the squared L² distance, which must be zero. The joint spectral measure is projective, so the prediction columns are exactly the report columns and the AD pointer defect vanishes.

### Exact comparison and limit

For z in the support put w_z=(1,(1−λz)⁻¹)ᵀ and let A_z,B_z denote AD's pencil at |atanh z|. Write D_z=w_zᵀ A_z w_z and H_z=w_zᵀ(C A_z−B_z)w_z. By orthogonality of the normal modes,

    Γ/(4V)=(1−p)s² D_s+p q² D_{−q},
    S/(4V)=(1−p)s² H_s+p q² H_{−q}.

The rare mode has w_{−q}=(1,1/a)ᵀ, exactly the maximizing direction. Thus H_{−q}=0 and D_{−q}>0. At the low mode,

    D_s=(1/3+λ²)s²+O(s³),
    H_s=(C−1)(1/3+λ²)s²+O(s³).

Indeed D_s=g−1+((1−λs)⁻¹−1)² and the Schur square in AJ has b=1+O(s²). All expansions are of functions analytic near zero with fixed q and λ. Hence

    S/Γ = [(C−1)(1/3+λ²) q/(a² D_{−q})] s + O(s²).

Taking s=1/E meets the budget for all large E, even counting the second oscillator. Together with AM this proves the order. The same proof works for a total bare two-oscillator budget, since it implies the signal bound. In this family Γ is of order s² and I is of the same order. Approaching the ratio does not provide a macroscopic absolute advantage.

## OPEN

The exact constrained envelope and leading coefficient are not determined. The cost here is local recovery after classical measurement. A physical speed bound, finite-amplitude estimation error, or a modification of the canonical preparation inequality does not follow.

Update: [AO–AP](FIXED-DEFICIT.md) treat fixed absolute deficit with three thermal modes.
