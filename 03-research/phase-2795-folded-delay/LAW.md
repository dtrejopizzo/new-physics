# A storage cost from translations of a single response
## Record check
[Screen](bibliography/), [guard](../phase-2794-guard-recurrence/LAW.md), [coefficients](../phase-2792-clamped-plane/LAW.md). Reopen 2794-7. Symmetric clock fixed in design. Frequency cutoff, fixed-point precision and dynamic examples selected during analysis.

## FD2795A · CONDITIONAL · Contract
Use GR2794's clamped target z on [0,1], extended by zero, interior L² error ε=.0007 and combined exterior L² error l=.0000065 (vector norm across the two outputs). Require constant B, static H₀ and the same finite n-dimensional bank throughout [−P,1+P], P=32. Allow an extra Hamiltonian L only on [0,1], peak h. Read through a terminal contraction, no uncounted delay or feedthrough. The prehistory is now explicitly long and connected, unlike the one-sided guard in 2794. At T=2 ps the line is connected for at least 130 ps. No assumption that past and future pieces of the field are independent.

## FD2795B · PROVED · Removing dynamic control
Write f for the actual response and f₀(t)=V(1)exp((t−1)M)B for its static counterpart on the charged interval, M=BB*/2+iH₀. For a unit L² input with zero initial bank the static trajectory has norm at most one by passive energy balance. The difference trajectory is driven by −iL times that trajectory under contractive actual evolution. Its retained norm is at most ∫||L||≤h. The two-row response difference therefore has Hilbert–Schmidt norm ≤√2 h. This compares one-particle maps, with no truncation of field correlations.

## FD2795C · PROVED · Folding
For s in [0,P] consider r↦f₀(1+s−r) on [0,P+1]. All arguments are charged. Both scalar rows for every s belong to the same at-most-n dimensional span of the components of exp(−rM)B. Indeed the left multiplier is V(1)exp(sM). There is no requirement to access intermediate states. Fold the last unit onto the first by addition modulo P. The operator norm is ≤√2 since at most two terms overlap. Its image span still has dimension ≤n.

The folded target is a circular translate by s of z(1−r) supported on [0,1] before translation. The interior error is shifted without self-overlap and costs ≤ε. The folded exterior error costs ≤√2 l and B costs ≤2h. Thus one common subspace approximates every translate with total squared two-row error ≤δ², δ=ε+2l+2h. The prehistory cannot simply be omitted: zero-filling an unobserved segment with a moving cutoff would not preserve the common span.

## FD2795D · PROVED · Translation spectrum
Set λ_k=||∫₀¹ z(t) exp(−2πikt/P)dt||²/P for integer k. Time reversal permutes k and changes phases. For the projection Q onto the folded span, average the squared residual over uniform s. Orthogonality of characters eliminates cross terms, leaving Σ λ_k(1−||Q e_{−k}||²), with e_j normalized circular exponentials. The identity follows first for finite sums then by L² convergence. Projection weights lie in [0,1] and sum to at most n by Parseval. Consequently the sum after removing the largest n weights λ is ≤δ². The same necessary test holds for any finite list of coordinatewise lower bounds on λ: discarding terms only reduces every weighted residual. The rank counts single-particle slots, not many-body dimension. Frequency spread does not enter.

## FD2795E · NUMERICAL · Certificate
The [integer replay](checks/control.py) uses 0<|k|≤16384, omitting DC. Gram eigenvalues lie within .001 of one by rational row sums. Thus multiply raw squared Fourier norms by .8/(1.001 P) for lower bounds. For each raw polynomial x the shifted Legendre endpoint derivative at one of order r from degree j contributes (j+r)!/[r!(j−r)!] times its phased coefficient; at zero include (−1)^(j+r). This follows by expanding shifted Rodrigues about one and reflecting. Both first two jets vanish. Integrating by parts gives the exact sum of (x^(r)(0)−exp(−iω)x^(r)(1))/(iω)^(r+1), r=0,...,33, ω=2πk/P.

Error accounting for S=10^150 and raw denominator L:
- Machin's identity and 130 alternating terms give π error <3000/S by integer rounding and the next terms. Reducing k modulo 32 gives angle error <6001/S. The 220th degree exponential series has remainder <1/S by the real-axis integral remainder. Each rounded term recurrence contributes at most exp(7)/S to the final sum, so each root component error is <10^7/S.
- The scaled reciprocal 16/(πk) has error <10^4/S and magnitude below 6. Endpoint data have coordinate sum below 10^65. In exact Horner iteration the size before each multiplication is bounded by 4·10^65·6^34<10^93. In units 1/S the error after a step is bounded by six times the previous error plus 10^98, including endpoint rotation, reciprocal and integer rounding. More precisely the reciprocal acts on each exact intermediate of size ≤4·10^65·6^j at step j starting at zero. Thus the final error in units 1/S is at most Σ over j=0,...,33 of 6^(33−j)(10^74+10^70·6^j), below 10^110. The replay subtracts L·10^110 in integer units from each absolute coordinate before squaring. The final weight grid rounds down at 10⁻²⁴.
- The certified partial sum lies between 1.5 and 1.6, consistent with full mass 1.6. No estimate of omitted frequencies is needed.

## FD2795F · NO-GO · Resource curve
[Output](experiments/control.txt) excludes fewer than 6753 slots for h=0. At h≤.001 at least 3881 slots are required, at h≤.01 at least 1453, and at h≤.126 at least 145. The latter is a total drive norm cap, not a claim about a single hopping coefficient. The cutoff is not a rank upper bound. A different statistically successful response need not have this spectrum. This is not a universal ceiling or a laboratory feasibility claim.

## FD2795G · OPEN · Next test
Rank alone allows an unconstrained subspace. Test whether a passive single port of fixed amplitude can actually supply the translated spectrum, by using the shared dissipative generator rather than only the dimension of its orbit. No finite construction or exclusion of all bank sizes yet.
