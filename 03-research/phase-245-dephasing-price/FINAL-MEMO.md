# CLOSED · A classical plateau and a sharp weak-noise slope

## Record check

[244-1](../phase-244-memory-algebra/FINAL-MEMO.md) reopens with partial dephasing. Use [TSO1](../phase-243-three-symbol-optimum/FINAL-MEMO.md) and MAL1–3. [Search](bibliography/). Priority OPEN.

## DPH1 · PROVED · A positive threshold for useful coherence

Keep MAL2's ideal b=1/2 trial and storage cut. On early pass allow any channel E from the symmetric signal qutrit to a qutrit, followed by

    D_v = v id + (1−v) Δ,   0≤v≤1,

where Δ removes off-diagonal entries in a known storage basis. No other record crosses the cut. Let f(v) be the best pre-pilot pass cosine score under zero passing message trace. By MAL2 the decoder is equivalently any four-effect POVM with estimates in two antipodal pairs. The normalized trial score is 1/2+f(v). The unrestricted decoder achieves Q=1/√2 on pass for every v by trine storage. Write C=3√3/8.

There exists v_c>0 such that f(v)=C exactly on [0,v_c], and f(v)>C above it. The value is convex and continuous as a maximum of affine functions over compact channels, POVMs and phase pairs. Classical storage gives C throughout and TSO1 gives f(0)=C, f(1)=Q. Thus it suffices to exclude improvements along any sequence v→0.

For fixed encoder and four estimates s_i, write B for the input first harmonic, a three-site shift divided by √8. Set A_i(v)=D_v(Re(conjugate(s_i) E(B))), with the Hermitian real part. The payoff is Σ tr(G_i A_i) for a memory POVM G. At v=0 choose a best label in each of the three storage basis rows. Suppose the optimized payoff at zero is C. Any such choice must have three distinct estimates since two choices score at most 1/2 by FPT1. Rotate and relabel them to 1,−1,i by TSO1 equality, leaving −i unused. The pulled-back signal effects have central weights 3/8,3/8,1/4 in that order by the strict weight maximum in TSO1.

The unused label is strictly inferior in every row. Indeed a tie in either paired row permits replacing that row by −i. The new antipodal pair i,−i has unequal weights, contradicting TSO1 equality for the same effects. A tie in the singleton row permits averaging i and −i to zero, equivalent in cosine payoff to randomizing between ±1, contradicting the two-estimate bound.

Now suppose improving strategies exist along v→0. Extract a convergent subsequence of encoders and phases. By continuity the limiting optimized diagonal payoff is C. Fix the three labels selected there. For each member solve just the three-label memory problem with dual

    minimize tr Y subject to Y≥A_i(v) for each selected i.

For clarity, equality with the POVM maximum follows by supporting the concave homogeneous value function of the total effect at I. For positive definite totals X, maximize the same linear payoff over positive effects summing to X. This finite concave function has a supporting supergradient Y at the interior point I by finite-dimensional separation. Homogeneity gives tr Y equal to the optimum at I. Allocating X entirely to one label gives tr YX≥tr A_i X for all positive definite X, hence dual feasibility. Conversely feasibility bounds every POVM by summation.

Optimal dual matrices stay bounded since the A_i are bounded, the trace is bounded and eigenvalues are bounded below. Every limit is optimal at zero by compact primal continuity. The unique limiting optimum is diagonal with the row maxima on its diagonal: each diagonal lower bound must saturate and each positive slack with a zero diagonal entry vanishes in that row. It therefore strictly dominates the unused A_i(0) by a positive definite gap. Eventually the three-label dual is feasible for all four. But any three-label payoff after a channel is bounded by C by pulling the POVM back to the signal and applying TSO1. This contradiction proves the plateau.

## DPH2 · PROVED · Exact endpoint derivative and constructive bound

For all v,

    max(C,(2+v)/(3√2)) ≤ f(v) ≤ C+(Q−C)v,
    f(1−ε)=Q−ε/(3√2)+o(ε) as ε decreases to zero.

The upper chord follows from convexity. For a strategy reaching Q at v=1, MAL1–2 imply a unitary encoder and a pulled-back square POVM. Its first-moment contraction is the polar shift matching B with zero remaining corner: in the excitation basis the square effects are outer products of (1,s,s²)/2 and the first three nonconstant square moments vanish. Choose conjugation so that B=S/√8 and the pairing is Re tr(S* B), where S is the two-step ladder with entries one on the first subdiagonal. Thus its payoff at v=0 is

    Σ_j |〈u_j,S u_j〉|² / √8

for the storage basis pulled back by the unitary. If p_j is the middle-coordinate probability, each squared modulus is at most 2p_j(1−p_j) by Cauchy on the two adjacent products. Since Σ p_j=1 the sum is at most 4/3. The three-point Fourier basis attains it, with equal adjacent phases and equal magnitudes. Interpolating gives the lower line and proves

    0 < v_c ≤ 9√6/8 − 2 < 0.7557.

See the [rational controls](checks/dephasing.py). The right endpoint of this bound is the crossing of the witness, not a determination of v_c.

For the derivative, any limit point of optimizing strategies as v→1 achieves Q at one by compactness. Its zero-visibility payoff is at most 2/(3√2) as just proved. Writing each near-optimum as (1−ε) times its ideal score plus ε times its classical score yields the matching first-order upper bound. The chord is strict throughout the interior since equality requires a common endpoint optimizer and 2/(3√2)<C.

## CONDITIONAL · Storage time

Assume exponential dephasing v=exp(−t/T₂) with T₂>0 and no other noise. The restricted memory ceases to improve on classical storage at t=T₂ log(1/v_c). At short times the normalized trial score loses t/(3√2 T₂)+o(t/T₂). This is a channel assumption without device calibration.

## OPEN

Give an effective lower bound for v_c and determine whether a different measurement beats the linear witness near its crossing. Finite aperture costs, imperfect references and priority remain open.
