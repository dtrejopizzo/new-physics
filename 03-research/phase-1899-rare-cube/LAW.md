# An exponential obstruction to uniform calibrated stability
## Record check
[Design](DESIGN.md), [screen](bibliography/), [compressed parents and graph lift](../phase-1893-shared-frequencies/LAW.md), [calibrated ball](../phase-1894-boundary-record/LAW.md), [task normalization](../phase-1895-stable-record/LAW.md), [clipped converse](../phase-1898-reverse-record/LAW.md). Reopen 1898-4 by changing the actual doublets, keeping the state and signed response unchanged.

## RC1899A · PROVED · Rare sign surgery
Fix the same strict binary budgets for all sizes. Take n=16m, integer m≥3, and distinct y_i=(1+i/n)/256, i=1,…,n, x_i=1−y_i. Use the SF1893B parent with coefficients 1/√n, product score state D, action and signed response φ unchanged. Its frequencies are distinct since the population ratios are distinct. Label computational basis vectors by subsets S of occupied second coordinates. On the edge S to S∪{i}, i absent, let ε_i(S) be the usual sign (−1) raised to the number of earlier occupied slots. Define

    σ_i(S)=ε_i(S) if |S|<m,    σ_i(S)=1 otherwise.

Use the new matrix unit Ê_i mapping |S∪{i}⟩ to σ_i(S)|S⟩ and annihilating vectors missing i. Its initial and final projections are unchanged, so it generates a unital doublet with the same matched populations. It has the same common and intrinsic frequencies since the sign is diagonal on the other slots. Both signed diagonal expectations remain zero. Only the i-th original flip contributes to φ(Ê_i), hence

    l_i = φ(Ê_i)/√(x_i y_i) = E[ε_i(S) σ_i(S)]/√n,

where S is drawn independently on the other slots with probabilities y_j. The compression identity still holds on the parent because it involves the original φ, D, action and Z. It does not require Z to be a linear combination of the modified flips.

By Markov applied to 4^|S| the tail above or at m is at most

    4^(−m) (1+3/128)^n < 2^(−m).

Thus l_i≥(1−2^(1−m))/√n≥1/(2√n), and

    0 < δ=1−Σ l_i² ≤ 4·2^(−m).

Strict positivity follows by choosing i=2 with slot 1 occupied and m−1 later slots occupied, a positive-probability mismatch. R<16 and L≤17n in ER1896 notation. The inverse frequency spacing grows at most linearly for fixed budgets by differentiating log[(x+ρy)/(y+ρx)] in y on this compact interval.

## RC1899B · PROVED · Exact joint measurement
Set η=1/(2√m). Use orthonormal symbols u_S for every subset, a common symbol v, and distinct private symbols w_S, all mutually orthogonal. Form unit vectors by taking the following components and filling the remaining squared norm with w_S:

* For |S|<m use u_S/√2.
* For |S|≤m also include √2 η Σ_{i∈S} ε_i(S minus i) u_{S minus i}.
* For |S|≥m include √η v.

Below m the squared norm before filling is 1/2+2η²|S|≤1. At m it is 1/2+η≤1 and above m it is η. In particular the boundary has no own u_S term. Let G be the Gram matrix. On edges with lower weight below m, the only overlap is the lower vertex's own symbol with the corresponding predecessor term, giving η ε_i(S). At and above m the sole overlap is v, giving η. All other entries are unrestricted.

For sign strings s let D_s be diagonal with entry Π_{i∈S}s_i. The positive effects

    M_s=2^(−n) D_s G D_s

sum to identity by character orthogonality. Their i-th sign marginal Σ_s s_i M_s keeps exactly entries at symmetric difference {i}. It is precisely η(Ê_i+Ê_i*). This is one measurement before the question is disclosed, with exact operator calibration on the entire factor. It applies also on the repeated internal factor in the SF1893C graph lift, where the common scores converge at each fixed n. No uniform finite chain length is asserted.

## RC1899C · NO-GO · No polynomial coefficient for any fixed positive power
With b_i=1/√n the normalized calibrated support is at least √n η=2 by B and ST1895B. The unmodified doublets on the very same parent give exactly one by BR1894C. Therefore no uniform estimate

    V_cal ≤ 1 + poly(n,R,1/l₀) δ^α

can hold for any fixed α>0, even if polynomial inverse frequency spacing is included. Indeed its coefficient must be at least 2^(α(m−2)) on this family. This is an obstruction in actual finite faithful compressed parents, not merely in the extracted ensemble. Tensoring an inert faithful spectator preserves the example. For fixed n it does not contradict convergence. It rules out dropping the population control at polynomial cost in this formulation, without proving that the particular Q of RR1898D is optimal.

The support value two is a sum of normalized biases, not a probability or a doubling of raw success. The comparison changes which observables must be calibrated. It does not show reversal of the delayed advantage or failure of the unrestricted polynomial law. The same signed frequency components govern the delayed tasks, but their normalization uses the modified l_i. The remaining issue is the size of the delayed versus calibrated gap for this family.

## RC1899D · NUMERICAL · Rational controls
The [script](checks/control.py) checks the exponential base, squared norms and exact edge overlaps in rational arithmetic, using a rescaled orthogonal basis on a small test cube including the boundary. It checks the parameter scale separately without allocating exponentially many effects. See [output](experiments/control.txt).
