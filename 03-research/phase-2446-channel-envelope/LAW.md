# A linear versus quadratic separation for noisy controls
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [TC2445](../phase-2445-thermal-control/LAW.md) by dropping thermal structure. Use [CC2443](../phase-2443-coherent-control/LAW.md) and [CD2444](../phase-2444-control-dephasing/LAW.md) with their hard family and projected moment conventions.

## CE2446A · CONDITIONAL · Access
Keep CC2443A with a known independent qubit-to-qubit channel after each gate before storage. For each unit output ray let its pulled projector have diagonal a,d and off-diagonal c. Write S=a+d,
    R=sup |c|²/S,     T=sup |c|²/√(ad).
Use zero at null denominators. Positivity makes both extensions continuous. Write B(g)=min(1,U+min(X^(−q),(Xg)^(−p))) as in TC2445E, u=sin²(θ/2). Rates concern squared pairing orbit risk and constants independent of channel. 

## CE2446B · PROVED · General achievable side
Risk is at most C B(uR). Select a maximizing ray. With CD2444B loading, transfer has modulus |c|u/2 and the populations after filtering have weights au/2,du/2 and at most S on jk, by positivity. Correct the known transfer phase in the score. CD2444C gives projected second moment at most
    C (D/(uR)+√D/(u²R)).
When uR√D≥1 the second term is absorbed since R≤1. Otherwise use passive counting. Apply CD2444D with g=uR, including zero by the passive branch.

## CE2446C · PROVED · Defect refined by branch weight
For a normalized pure test with amplitudes α,β the wedge expansion in CC2443D gives defect at most 8|αβ|u. Indeed the self wedges vanish and both one-body differences cost at most 2√u. Thus with A,B' the projected lengths and H the mixed length there,
    A²(B')² ≤ C(H²+|αβ|u(A²+(B')²)).
If AB' exceeds twice the mixed term in the unsquared array inequality, bound one factor AB' by twice the defect and the other by half the sum of squares. Otherwise use H². Dividing by the same diffuse floors and using isotropy replaces u by |αβ|u in CC2443D. Single and empty cells retain the passive bound.

## CE2446D · PROVED · General converse
Normalize by S and mix the matching pure test of populations a/S,d/S with its diagonal at pure weight ρ=|c|/√(ad). As in CD2444E, for ρ≤1/2 the mixed floor dominates one quarter of the pure floor and half the diagonal floor, giving a squared ρ coefficient on the pure term. Above half use weighted Cauchy and ρ≤2ρ². Restoring mass S yields a mean squared cell change over floor at most
    C b²t₀⁴(S D^(−3/2)+ρ²√(ad)u/D).
Null diagonal cases are passive. Since S≤2, CC2443E's four-entry span, product affinity and unchanged U obstruction give risk at least c₀ B(uT). In particular comparable R,T suffice for an order law. For dephasing with multiplier λ, x,1−x on the test diagonal give |c|=λ√(x(1−x)), hence R=λ²/4,T=λ²/2.

## CE2446E · PROVED · Sharp tilted readout
Measure the control in an orthonormal basis with first vector (√(1−ε²),ε), 0≤ε≤1/√2, storing the bit in orthogonal output states. Put z₀=ε√(1−ε²). Every pullback mixes the two projectors, S=1, |c|≤z₀ and √(ad)≥|c|. The first bit attains R=z₀²,T=z₀.

For that bit use the two equal site superpositions of CD2444B. Before the common 1/√2 control factor the pulled vector has a two-flavor coefficient matrix W, sum of two unit rank-one products with weights √(1−ε²), ε up to phases. Its determinant modulus is z=z₀u because the two columns in each flavor span area √u. Its squared Frobenius norm n is at most two. Within-flavor passive input rotations can therefore realize exactly
    rows h,j and columns k,r       [ √z          0 ]
                                      [ √(n−2z)    √z ].
Indeed n≥2z and matching trace and determinant of the Gram matrices give identical singular values, so left and right unitaries suffice including complex phases. Load hk and jr as in CD2444B. The distinguished split hr vanishes. The transfer and both same-rail weights are z/2, with remaining jk weight ≤1. CD2444C therefore gives moment O(D/z+√D/z²), sufficient when z√D≥1. Use passive otherwise. This proves matching order B(uz₀) including both endpoints. The other bit contributes zero score and all trials count.

## CE2446F · PROVED · Separation
Take u=1, s=1/8, b=N^(−1/4), M=N and ε=N^(−1/12)/2. Compare dephasing λ=2z₀ with the tilted measurement. Both have R=z₀² and identical maximum |c|. For g of order N^(−δ), CD2444F gives exponent min(1/14,max(1/16,1/12−δ/6)). Tilt gives δ=1/12 and exponent 5/72. Dephasing gives δ=1/6 and exponent 1/16. Their risk ratio in that order tends to zero as N^(−1/144) up to constants. Thus R alone fails uniformly. This does not refute fixed-channel equivalence with channel-dependent constants. The general gap between R and T remains open.

## CE2446G · NUMERICAL · Checks
[Control](checks/control.py) verifies squared singular invariants, ray extrema and powers on rational examples. No measured data.
