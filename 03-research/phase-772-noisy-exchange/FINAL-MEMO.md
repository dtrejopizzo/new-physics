# CLOSED · Storage noise and paid two-coordinate calibration

## Record check

[771](../phase-771-exchange-storage/FINAL-MEMO.md) assumes coherent equal spectra. Change the storage generator and include all calibration shots. [Search limits](bibliography/README.md), [check](checks/noise.py), [receipt](experiments/noise.txt). Tolerances, allocation and denominator floor are post-design. Priority unresolved.

## NEX1 · CONDITIONAL · Noisy continuum to a common logical response

Keep EXS1–3 at z=.004 including readout, phase gate and common unknown q in [.09,.11]. During the hold of length T only, add a static term δR with R reflection of the first orbital coordinate (a bounded self-adjoint involution, logical Z). Independently apply the same R at Poisson times of rate γ. This is a parity splitting model, not a general change of effective mass or box shape. The same unknown δ,γ and readout response apply to all trials, with independent fresh environments. Assume |δ|T≤.1 and γT≤.01. The logical energy splitting is 2δ. The jumps alone multiply parity coherence by exp(−2γt), by the Poisson generating function.

For each free segment of length u in [0,T], EXS2 bounds the isometry error by h=.000146 using its same linear common phase and replacing the time-dependent error by its maximum. Compare full and logical evolution at fixed jumps, with logical generator JX+δZ up to that common phase. Between jumps, differentiating the product of the full evolution for the remaining duration (with splitting), the free full evolution on the embedded plane, and the inverse free logical evolution followed by the split logical evolution yields a residual bounded by 2|δ|h. More explicitly write V for the embedding, U and W for free full and logical propagators, and U_d,W_d for their split versions. In the derivative of

    U_d(u−s) U(s) V W(s)* W_d(s)

the remaining middle difference is δ times R U(s)V W(s)* − U(s)V W(s)* Z up to i and outer unitaries. Since RV=VZ, its norm is ≤2|δ|h. Comparing the endpoints and paying the free segment error gives h(1+2|δ|u). The bounded perturbation preserves the kinetic domain. Telescoping over n jumps, which intertwine exactly on the plane, and averaging gives a trace-distance cost ≤h(1+γT+2|δ|T)≤1.21h. This corrects the preliminary estimate that counted only one splitting term.

The logical channel is a mixture of unitaries. Its mean final Z sign on the disk is a y+b x with a²+b²≤1. For the positive Y eigenstate the ideal unperturbed result is deterministic. With zero jumps, Duhamel bounds wrong-branch amplitude by |δ|T, while a trajectory with jumps costs at most probability one. Hence a≥1−2(.1²+.01)=.96. The EXS3 pre-rotation maps (x,y) to (y,−x). Reversing the reported sign there gives a x−b y. Thus the two logical means as a complex number are Cw with C=a−ib and w=y+i x. A trusted positive Y pilot gives C.

As in EXS3 both settings conserve odd joint reflection parity. The pre-loss sign-or-empty law differs from the ideal logical law by at most

    ε=1.21h+.000008(12+π/750)+.000702² < .000274.

The nonempty probability after transmission is ≥p=.09(1−ε) and each accepted sign mean differs from its logical mean by at most e=2ε/(1−ε)<.000547. This uses common attenuation and no false counts. It does not require state-independent capture.

## NEX2 · PROVED · Finite risk without an oracle response

Use 30000 unknown preparations in each of the two settings and 20000 trusted pilot preparations in each. These are 100000 two-electron inputs in all. Write U and H for the two complex sample means on accepted records, signal and pilot respectively. If any group is empty or Re H<.89, return the origin. Otherwise project U/H onto the unit disk. No δ, γ or q is used in this estimator.

The four empty-group probabilities are each ≤exp(−20000p)<2^(−100). For the real pilot, an accepted negative sign has conditional probability below .021. Denote its negative count by D and accepted count by K. On Re H<.89 with K>0, D>.055 K. Markov applied to 2^(D−.055K) bounds the failure probability by

    [1−p(1−1.021/1.038)]^20000 < exp(−28)<2^(−28),

since 2^.055>1.038. On these failure events squared error is at most one.

For nonempty groups condition on counts before any denominator test. Independence and fixed response give sample mean variance (1−μ²)/K at true accepted mean μ. If the ideal mean is t, then μ²≥t²−2e. The expected inverse count restricted to positive counts is bounded by v(n)=1/(np)+3/(np)² by UDR2. Define V=v(30000), W=v(20000), r=|w|. On successful division the squared error is at most |U−wH|²/.89² by projection. Drop the denominator-test indicator only after replacing the denominator by its floor. Integrated over nonempty groups, the numerator has squared bias at most 8e² by the triangle inequality, and variance contribution at most

    V(2−.96² r²+4e) + r² W(2−.96²+4e).

This follows by adding the two component variances of each independent complex mean and using |C|≥.96. The coefficient of r² is positive, so set r=1. With the fallback cost the uniform total squared risk is below .001269, compared to the EXS1 passive minimax floor above .00128. The passive arm is granted all 100000 unknown pairs, which is more informative than sacrificing some for parameter-independent pilots. The comparison is conditional on trusted reference preparation and the stated noise box. The small gap does not validate the box experimentally.

## NEX3 · PROVED · Failure of this calibration at fast dephasing

At δ=0 the logical Bloch components obey y'=−2γy−2Jz and z'=2Jy, from Poisson reflection and the commutator with JX. The off-diagonal entries of the two-dimensional propagator are negatives of each other by the quadratic matrix identity for this generator. Starting at z=1,y=0 gives |y(T)|≤2J∫₀ᵀ exp(−2γs)ds≤J/γ by Bloch contraction. Hence the positive Y pilot has |a|≤J/γ. At γT=10 this is π/40. Even adding the conditional mean error from ε_fast=11h+.000008(12+π/750)+.000702² gives magnitude below .083. The population denominator fails the .89 criterion. This is a failure of this estimator at high noise, not an impossibility theorem for all controls.

The scheduled wait still exceeds 1.5 million ℏ/E. The demonstrated window requires |δ|≤.1/T and γ≤.01/T. At the permitted edge the dephasing time 1/(2γ) equals 50 waits. Next test whether a detector-independent non-Gaussian witness survives leakage outside the two-determinant plane. The four grand gates remain open.
