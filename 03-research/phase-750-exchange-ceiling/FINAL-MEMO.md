# CLOSED · A sharp exchange slope and an adaptive information ceiling

## Record check

[749](../phase-749-dephased-counts/FINAL-MEMO.md) fixes the plane. Here allow arbitrary passive contractions from the continuum before two independent losses, retaining the same independent single-electron and background factors. Unlike [742](../phase-742-vacuum-split-information/FINAL-MEMO.md) the two rows need not come from a splitter. [Search limitations](bibliography/README.md). The prior and numerical margins were chosen during analysis. [Exact check](checks/ceiling.py) and [receipt](experiments/ceiling.txt).

## EXC1 · PROVED · Sharp contrast in the unrestricted passive class

Estimate y on x=0. Require each unsmeared-by-loss count mean to be independent of y for the chosen setting. For a complex signal row (u,v) this says Im(u conjugate(v))=0. Rephase each output to make its row real, including zero entries. This preserves all counts. Write L for the resulting two signal rows, T=LLᵀ and S for the compressed background density as in DPC1. The input capture map is a contraction into two canonical outputs with empty dilation ports. Since the background covariance lies between zero and identity on the orthogonal complement by CAR positivity,

    0 ≤ S ≤ W = I−T.

DPC1 gives absolute coincidence slope b=|Im S₁₂|√det T before loss. For invertible W the real congruence by W^(−1/2) gives a positive contraction D. Its imaginary upper entry is Im S₁₂/√det W by the real two-dimensional alternating form identity. The norm of D−I/2 is at most 1/2. Hence for eigenvalues t₁,t₂ of T,

    b ≤ √det(T) √det(W)/2 = √[t₁(1−t₁)t₂(1−t₂)]/2 ≤ 1/8.

For singular W, S is supported on at most a real line so its imaginary part vanishes. Equality at 1/8 requires and suffices that T=I/2 and D has both diagonals 1/2 with off-diagonal ±i/2. Indeed saturating the imaginary entry forces all other contributions to each squared column norm of D−I/2 to vanish.

This is attainable on the full line. Take L=I/√2 and two further input orbitals, one filled below zero and one empty above zero orthogonal to the signal. Map those columns to (1,−i)ᵀ/2 and (1,i)ᵀ/2. The combined rows are orthonormal and S is the first extra column projector product. Then J=(1±y)/8 up to orientation and both means equal 1/2. Any real orthogonal rotation of L keeps the slope magnitude. To see x as well choose a rotation by π/4. No finite aperture or actuator feasibility is inferred for this example.

For the [720](../phase-720-low-carrier-disk/FINAL-MEMO.md) source with capture confined to the unit aperture, the smaller eigenvalue of L*L is at most the squared restricted G norm by testing its second coordinate. By [738](../phase-738-matched-plane-risk/FINAL-MEMO.md) this is g²+v²=c/(8π)<.346. Monotonicity of t(1−t) below 1/2 gives b<.119. This stricter bound need not be sharp.

## EXC2 · PROVED · Quadratic loss even with adaptive plane choice

Let q in (0,1] cap each independent detection transmission after capture. Grant both transmissions q and no readout errors since subsequent independent thinning or parameter-free readout is simulable. At y=0 each ideal cell has probability at least b because the four slopes are ±b by fixed marginals and the affine table stays positive at ±1. Independent thinning gives central cell lower bounds b times

    q², q(2−q), q(2−q), (2−q)²

in order 11,10,01,00 by summing transition weights. All absolute slopes become q²b. Summing squared slopes divided by probabilities gives

    I(0) ≤ 4b q²/(2−q)².

Zero b gives a constant law. For the coincidence bit alone the sharp relaxed ceiling is q²/(8−q²). Indeed the ideal central J belongs to [b,1−b], so J(1−q²J) is minimized at b by endpoint comparison. Insert b≤1/8 in q²b/(1−q²b) and use EXC1 for attainment. For the full record the relaxed example therefore also attains the leading q²/8 coefficient as q tends to zero by squeezing. No exact finite-q full-table optimum is asserted.

At interior y every probability is at least (1−|y|) times its central value by affinity. Thus information is at most the central ceiling divided by 1−|y|. With independent fresh preparations and settings based on past records, scores have zero conditional mean so information adds in expectation. This includes blank trials or early stopping padded with null trials. Each conditional setting must still be marginally blind. Known background and readout can be granted.

For q=.092 and the unit aperture put C=4(.119)q²/(2−q)²<.00111. Use prior density w=15(1−y²)²/16 on [−1,1]. Direct integration gives ∫w'²/w=10 and ∫w/(1−|y|)=55/32. Integration by parts against the joint prior and likelihood gives expected product of estimation error and joint score equal to one since w vanishes at both endpoints. Clip estimates to the interval first. Finite record sums justify differentiation conditional on independent random seeds. Cauchy–Schwarz and the zero conditional score mean give worst-case squared risk at least

    1/(10+N C·55/32) > .0049 for N ≤ 100000.

This weaker but uniform obstruction replaces the fixed-plane restriction of DPC2. It does not prove that changing planes improves risk. It excludes linear-in-q central information for exchange alone. A setting with direct y sensitivity violates the premise, as can a coherent rotation before dephasing. Next determine whether more passive counters can escape the loss order with every individual mean still blind.
