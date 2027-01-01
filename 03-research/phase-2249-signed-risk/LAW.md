# Signed triple geometry separates global phase risks
## Record check
[Design](DESIGN.md), [screen](bibliography/), [signed triples](../phase-2248-central-gram/LAW.md), [thermal gate model](../phase-2246-shared-bath-axis/LAW.md), [earlier adaptive envelope](../phase-2150-adaptive-envelope/FINAL-MEMO.md). This answers the finite-copy extension of CG2248H. The gain box, allocation and refined moment bounds were selected during analysis, without experimental data.

## SR2249A · CONDITIONAL · Global experiment
Use 100000 independent preparations of the six-electron rail family plus the mixed dual-rail tag and independent shared gate of SB2246B. Survival q=17/20 is common to the six signals. Divide arrival mass u into three equal intervals. The phase is an arbitrary constant θ_j modulo 2π on interval j, independently unknown across intervals. This is a three-parameter submodel of time-diagonal phase encoding, allowing jumps rather than imposing the Lipschitz prior. No finite kinetic-energy claim for the jumps is made. The tags are Pauli axes a_j of CG2248F with signed common inner product +2/5 (experiment plus) or −2/5 (experiment minus). Allow actual static unit vectors b_j within Euclidean distance .01 of each nominal axis and fixed unknown visibility v in [.89,.91]. Nominal coordinates, the tolerance bounds and a stable signal quadrature reference are supplied. The bounds are not themselves measured by the protocol.

One fresh tag must be reduced to a classical POVM record before knowing the current interval or signal data. The interval is then disclosed classically and arbitrary individual signal measurements may depend on it and on the tag record. Histories may change the entire strategy on later trials. No coherent storage across copies or coherent recombination across arrival intervals. The parameter loss is mean squared unit chord over the three coordinates, averaged equally. The risk bounds below are uniform in the nuisance box, including the exact triples whose pair spectra coincide. Under independent axis perturbations those spectra need no longer match.

## SR2249B · PROVED · Adaptive information ceiling
For minus, conditional on any history fix the resulting tag POVM with Bloch vectors r_y and weights w_y as in SB2246C. The tag marginal is independent of θ and j. The arrival label is uniform. On survival the remaining signal restricted to the two branch words is an equatorial qubit of signed radius d=v r_y·b_j and angle θ_j. Indeed both diagonal weights are equal and its cross element is d exp(iθ_j)/2 up to conjugation. The derivative is half the anticommutator with d times the perpendicular Pauli operator, whose square is d²I. Effectwise Schwarz bounds the signal Fisher information by d² for any POVM. On failure the inaccessible rails have orthogonal branch words and the tag alone is maximally mixed.

For each r the root mean square of r·a_j over j is at most √(7/15)||r|| by the top eigenvalue of the minus Gram matrix divided by three. Perturbation adds at most .01||r|| by the triangle inequality. Thus the one-shot information trace in the three phase coordinates is at most
    H=q (.91)² (√(7/15)+.01)².
This holds even granting the true geometry and visibility to the minus reader. Conditional scores have zero mean so their cross terms vanish and the full trace is at most NH. Adaptive kernels are held fixed at each history. The strictly subunit visibility bounds conditional log slopes by a finite constant since each surviving qubit has eigenvalues at least .045 on the fixed support. Thus differentiation of these finite products and integration over histories are legitimate also for continuous effects by trace domination.

## SR2249C · PROVED · Periodic risk converse
Average over the uniform torus, writing e_j=estimate_j−θ_j and S_j the full likelihood score. Periodic integration by parts gives E[sin(e_j) S_j]=E cos(e_j), with randomized estimates included in the record. If R denotes averaged chord risk, sum and apply Schwarz using sin² e≤2−2 cos e to obtain
    9(1−R/2)² ≤ 3R NH.
Consequently R≥1/(1+NH/3). The supremum risk dominates this average. This bound imposes neither unbiasedness nor localization nor prior knowledge of any sector phase. It holds for every fixed admissible minus geometry, even if the estimator knows the nuisance parameters.

## SR2249D · PROVED · Plus receiver and paid acquisition
On every tag measure the direction r proportional to the sum of the three nominal plus axes. Each nominal projection equals √(3/5). Multiply the signed parity of the six equatorial rail results by the tag sign. The resulting ±1 report on survival in sector j has mean g_j cos(θ_j−α), where g_j=v r·b_j. Using the tolerance box gives
    g_j≥.68,  |g_j/.697−1|≤1/40.
The reader never uses the actual gain. It must know the nominal common direction to the stated accuracy.

Spend 8500 trials acquiring all three phases. For each sector take its first n=1050 surviving reports at α=0 and next n at π/2. Let φ_j be the argument of the two sample means as a complex pair, breaking ties at zero. Use all 91500 remaining attempts at α=φ_j+π/2 when sector j occurs. For each coordinate take the circular estimate φ_j plus the mean surviving second-stage report divided by g0=.697. If either stage lacks the required data for that coordinate output zero there. Counts depend only on survival and sector, so given counts the required samples are independent within each pilot and conditionally independent given pilots in stage two. This charges all acquisition shots and includes failures. A time-controlled signal analyzer is required.

## SR2249E · PROVED · Pilot tails and moments
Fix a coordinate and condition on sufficient pilot counts. Let W be the two-dimensional pilot mean error, δ the principal angle θ_j−φ_j, and g=.68. Except on ||W||>g/2, geometry of a disk around the true mean gives |δ|≤arcsin(||W||/g)≤K||W|| with K=(22/21)/g by convexity on [0,1/2] and π<22/7. The exception probability is at most 4 exp(−n g²/16) by a coordinate union bound and the range-two exponential inequality.

For a centered sign X, E X²≤1 and E|X|^l≤2^(l−2) for l≥2. Expanding the independent sum, the fourth moment of a sample mean is at most (3+4/n)/n². In the sixth power the nonzero partitions have multiplicities 6, 4+2, 3+3, 2+2+2. Their bounds after division by n^6 give respectively 16/n^5, 60/n^4, 40/n^4 and 15/n³. Thus good-event truncated moments of δ of orders two, four and six are at most
    D2=2K²/n,
    D4=K⁴(8+8/n)/n²,
    D6=K⁶[2(15+100/n+16/n²)+6(3+4/n)]/n³
by expanding powers of ||W||² using independent coordinates.

## SR2249F · PROVED · Finite upper bound
Given L>0 final survivors the correction variance is ≤1/(L g0²). The absolute conditional bias relative to δ is ≤|δ|/40+|δ|³/6 by the sine remainder. Squared chord loss never exceeds squared real residual. Therefore the good-event squared bias contribution is at most D2/1600+D4/120+D6/36.

Let μ=91500 q/3. For binomial L use
    E[1_{L>0}/L] ≤ 1/μ+3/μ².
Indeed 1/l≤1/(l+1)+3/((l+1)(l+2)) for l≥1. Integrating the binomial generating function against 1 and 1−x on [0,1] bounds these two expectations by 1/μ and 1/μ² using exp(−μ(1−x)). For count mean h and threshold k<h use B(h,k)=exp(−(h−k)²/(2h)) to bound the probability of fewer than k. This follows by exponential Markov on the negative count with t=(h−k)/h and exp(−t)≤1−t+t²/2. Add four times
    B(8500q/3,2100)+B(μ,1)+4 exp(−n g²/16)
for exceptional outcomes. Each coordinate obeys the same bound so averaging needs no factor three. The initial looser check in the replay required 25000 final survivors and bounded squared bias by D2/800+D6/18. Its comparator used nominal minus axes. Only the refined rows certify the full box.

## SR2249G · NO-GO · What would remove the comparison
If j is disclosed before the tag measurement, either system can read along its actual axis with calibrated geometry, yielding the same conditional phase experiment after sign correction. Conversely an unpriced arbitrary common quadrature offset makes absolute phases nonidentifiable: adding the same angle to the offset and every θ_j preserves every likelihood. Hence the pilot procedure estimates relative to the available reference. The strict gap is for the declared information order and does not bound collective quantum memories or prove a hardware speed advantage.

## SR2249H · NUMERICAL · Separation
[Exact rational certificate](checks/control.py) uses lower partial sums for positive exponentials before inversion. [Output](experiments/control.txt) gives plus worst-case mean squared chord risk ≤0.000082602 and minus minimax risk ≥0.000088687. The unrounded bounds certify at least 6.86 percent relative reduction. This is a finite global estimation separation for continuous angles at 100000 preparations, not a claim of a macroscopic device advantage, equal pair spectra under arbitrary perturbations or independent novelty. Next test whether pilot data can replace the supplied orientation bound.
