# Exact hidden diameter after temporal phase averaging
## Record check
[GS](bibliography/), [PW2634](../phase-2634-packet-windows/LAW.md), [HD2659](../phase-2659-hidden-diameter/LAW.md). Reopen 2659-3 since the averaged one-body effect need not have rank one. Priority open.

## SD2660A · CONDITIONAL · Interface
Keep HD2659's entire conjugate family, moment bound and metric. Use PW2634's known, independently refreshed screen with Lipschitz Hermitian multiplier D and strictly positive diagonal. This includes the commuting spectator interactions specified there. Work on bounded windows containing an open interval. Budget m binary probabilities from m settings on separate copies, with at most two compatible passive occupations per setting and randomized classical processing. Only the binary report is retained. Buffered modes within the window are allowed. The full two-counter law would be a different budget.

## SD2660B · PROVED · A dense real family of tests
Let H be the real even band subspace perpendicular to e₀. Write U and V for the unitary Fourier transforms of L e₀ and L v. For ψ±=a e₀±i v the output one-body difference on the window is (2a/d)K_v with common addition probability d and

    K_v(t,s)=i D(t,s) [V(t) conjugate(U(s)) − U(t) conjugate(V(s))].

This follows by expanding PW2634B. The background cancels. K_v is Hermitian and real-linear in v. Its supremum norm and Lipschitz constant are bounded by a fixed multiple of ||v|| by compact band support and Cauchy–Schwarz.

Choose interior t₀ with U(t₀) nonzero by analyticity. On a disjoint open subinterval J at positive distance from t₀ and sufficiently close, D(t,t₀) stays nonzero. The bounded real-linear map A:v↦K_v(·,t₀)|J into complex L²(J) viewed as real is injective. Indeed vanishing implies V=cU on J, hence everywhere by analyticity, so v=c e₀ by invertibility of L on the band and therefore v=0. Thus the real adjoint has dense range by orthogonal complementation. For each j=1,…,m and δ>0 choose a nonzero g_j on J such that

    |Re〈g_j,A v〉−〈e_j,v〉| ≤ δ ||v||.

This argument does not request an inverse of the averaged channel on all density matrices.

## SD2660C · PROVED · Two compatible occupations
Take b_h the normalized constant on a length h interval around t₀ disjoint from J. For g=g_j, f=g/||g||, count occupations n± in (b_h±f)/√2. Output one with probability (1+n₊−n₋)/2. The partner difference of this binary probability is

    Δp = (2a/d) Re〈g,K_v b_h〉/||g||.

Indeed the difference of the two rank-one projections is the sum of the cross terms. By B, Re〈g,K_v b_h〉/√h differs from Re〈g,A v〉 by at most C_g h ||v||, integrating the uniform Lipschitz error. For a>0, identical probabilities force |〈e_j,v〉|≤(δ+C_g h)||v||. The a=0 pair represents one ray.

## SD2660D · PROVED · Single occupation in a centered window
If zero lies inside the window choose t₀=0. Then U(0)>0 since L is positive and e₀ positive inside the band, and V(0) is real. Thus K_v(0,0)=0 independently of v. Count only the normalized mode (b_h+h g)/√(1+h²||g||²). Before normalization its K_v expectation is

    〈b_h,K_v b_h〉 + 2h Re〈g,K_v b_h〉 + h²〈g,K_v g〉.

The first term is O(h²||v||) by Lipschitz continuity on the small square and the last is O_g(h²||v||) by boundedness. Dividing by 2h√h recovers Re〈g,A v〉 with error O_g(√h ||v||). This argument requires the zero of the diagonal difference. It does not settle one deterministic occupation on an arbitrary displaced window.

## SD2660E · PROVED · Sharp result
Set q=min(1/2,(M²−λ₀)/(λ_{m+1}−λ₀)), λ_j=((2j+1)π/2)². In either interface above the infimal supremal hidden trace distance is exactly 2√(q(1−q)). Indeed first fix the finite list of probes at δ and then take h small enough to make all additional errors ≤δ. The first m tail coordinates carry at most 4mδ² of the mass. HD2659C's spectral argument bounds the rest by (M²−λ₀)/(λ_{m+1}−λ₀). Let δ decrease to zero. HD2659B applies to each screened binary event and gives the matching lower bound. The empty menu follows directly there. This is an infimum and does not imply attainment.

## SD2660F · PROVED · Sampling limitation
For fixed g and a fixed pair with a>0 and nonzero row functional, C and D have contrasts of order √h and h^(3/2), respectively. For independent Bernoulli reports and two known hypotheses the midpoint sample-mean test has error at most 1/(N |Δp|²) by Chebyshev. Thus O_g(1/h) and O_g(1/h³) shots suffice for fixed error in this diagnostic, with pair-dependent constants. There is no uniform rate here as δ shrinks. Even at fixed N the total variation of the two product laws is ≤N|Δp| by independent maximal couplings, tending to zero. Exact probabilities can hide a severe operational cost. [Controls](checks/) and [examples](experiments/) check algebra only.
