# A global support test for two unreported occupation sectors
## Record check
[Screen](bibliography/), [PE2645](../phase-2645-precision-ellipsoid/LAW.md), [PM2646](../phase-2646-passive-tilt/LAW.md). Reopen 2646-6 with arbitrary input plane and conditional measurement axes. Priority open.

## SD2647A · CONDITIONAL · Contract
Use PM2646 at the incident Bloch center. Capture x,y,z and pick any unreported unit spectator d up to phase. Its orthogonal plane is read with two counters. Allow independent passive analyzers on the plane conditioned coherently on n_d=0,1. No flag leaves the apparatus. This is implementable algebraically by a common rotation followed by a controlled relative rotation (a logarithm of the relative two-by-two unitary multiplied in second quantization by n_d). Passive designs use a common analyzer. Compare all recorded mixtures under PE2645E pricing. No gate time claim.

For a fixed plane let F be the sector Fisher matrix, m the single-count probability. Conditional on a single count, split the plane qubit into unnormalized Bloch vectors b₀,b₁ for the two spectator values. Thus their sum is the Bloch vector of the conditional state. Each vector is the corresponding joint imbalance divided by m, including its sector weight. Let D_i be its three-by-three derivative. The model is regular: each pure packet before mixing has positive definite compressed occupied covariance on the three modes since a nonzero time-limited mode cannot vanish on the negative frequency half-line in Fourier space. Loss makes the covariance strictly below identity. Diagonalizing the compressed quasifree state gives strictly positive occupation weights in every sector. Mixing preserves faithfulness, whence ||b₀||+||b₁||<1 uniformly by compactness. The same reasoning works locally around the center.

## SD2647B · PROVED · Fixed-plane support
Let W be any real positive semidefinite weight. For unit real axes n_i the conditional signed mean is a=Σ b_iᵀ n_i and gradient g=Σ D_iᵀ n_i. The full weighted information is

    tr(WF) + m gᵀ W g/(1−a²).

This follows by conditioning the score as in PE2645. In particular one cannot average two separately optimized sector informations as if the hidden label were observed. For a proposed upper bound τ≥0 on the quotient form four-by-three real matrices

    A_i = vertical stack of W^(1/2) D_iᵀ and √τ b_iᵀ.

For passive mixing the bound holds exactly when ||A₀+A₁||op²≤τ. For conditional control the exact test is

    min over 0≤s≤1 of λmax(A₀A₀ᵀ/s + A₁A₁ᵀ/(1−s)) ≤ τ,

with a zero numerator omitted at an endpoint, otherwise infinite there. Indeed the required bound is ||Σ A_i n_i||²≤τ. Its maximum is max over unit u in four dimensions of (||A₀ᵀu||+||A₁ᵀu||)² by duality. Weighted Cauchy gives the displayed expression as an upper bound. If both blocks are nonzero the minimizing s is interior. On the top eigenspace at that s, the minimum and maximum Rayleigh quotients of the derivative straddle zero: the left and right derivatives of the top eigenvalue equal these extremes, by testing active vectors and passing to subsequences of maximizers from either side. A unit vector in the eigenspace therefore has zero derivative quotient. This says ||A₀ᵀu||/s=||A₁ᵀu||/(1−s), exactly equality in Cauchy. A zero block reduces directly to the one-block norm. Thus the test has no relaxation gap. The least passing τ is the quotient optimum.

## SD2647C · PROVED · Global balanced value
For either class j define h_j(W) as the maximum over spectator lines in complex projective two-space of tr(WF)+m τ_j from B. Basis choices on the complement merely rotate both domains. The exact unrestricted recorded-design value in PM2646 units is

    γ_j = min_{W positive semidefinite, tr(W G₀)=1} [ h_j(W) − tr(W F₀) ].

Indeed the smallest generalized eigenvalue of the information minus F₀ relative to G₀ is the minimum of the corresponding weighted traces, by diagonalization. Maximize over the convex hull of all single-setting matrices. Both sets are compact and convex (G₀ positive definite), so bilinear minimax interchanges the extrema. Equivalently separating that hull from F₀+γ G₀ plus the positive cone above an infeasible γ yields a positive separating weight, normalizable by G₀. Seven settings suffice by affine elimination in the six-dimensional space of symmetric matrices. For the paid local displacement replace information by four times its efficient value: balanced references attain the bound and any unbalanced allocation has no larger matrix for the same setting totals by PE2645E. This gives a global variational characterization, not a numerical ordering of the two extrema.

## SD2647D · NUMERICAL · An active improvement and a passive rival
[Checks](checks/), [output](experiments/control.txt). Fix PM2646's tilt parameters (0.4,0.2). Before the three-basis design rotate the occupied spectator contribution in the conditional X,Y coordinates by a fixed angle with tangent of half-angle 0.02, sending X to cos X−sin Y and Y to sin X+cos Y in coordinate notation. The empty contribution is unchanged. This produces one effective conditional Bloch vector, so PM2646B applies to subsequent common analyzers. For each pure probe covariance M in the tilted basis l,r,d, the weighted occupation coherence is M_lr M_dd−M_ld M_dr by Wick; the corresponding difference of diagonal minors gives its Z component. Form affine slopes after computing pure moments. All previous spectral padding is retained.

The resulting attainable balanced γ lies in (0.522904,0.522906), strictly above PM2646's (0.52279510,0.52279580). A passive tilt (0.38,0.18) yields γ in (0.523265,0.523267). The script certifies positive residual and metric minors in each case. These intervals describe explicit designs selected post-search. They bound the respective global values from below only.

## SD2647E · PROVED · Matched comparison
All three schedules attain full matrices F₀+γG₀ by PM2646B. Since G₀ is positive definite the two strict scalar inequalities in D imply strict full matrix ordering, also after the common factor one quarter for balanced reference trials. The conditional modification is therefore useful on the original tilted plane, yet unnecessary for beating that particular design once the passive plane is freed.

## SD2647F · NO-GO · Candidate order is not class order
Every passive design is a conditional design with identical axes. Therefore γ_control≥γ_passive. A strict superiority claim for the passive class based on D contradicts inclusion. Strictness in the other direction needs a global passive upper certificate, for example one W satisfying C's test on every spectator line below an achieved controlled value. Neither the finite scan nor the exact fixed-plane reduction supplies that certificate.
