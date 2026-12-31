# CLOSED · Eight coherent copies overturn the designated comparison

## Record check

[384-1](../phase-384-radial-record/FINAL-MEMO.md) reopens with coherent batches. [Search](bibliography/). Priority OPEN. Retain BLC1's real emitters, common fixed η in [.955,1], 98000 data slots, 2000 known pilots and two pooled caps. The pointer is an ideal joint instrument, a resource beyond passive separate counts. Batch choices were tested after deriving the formula. [Exact check](checks/).

## CPO1 · PROVED · A sequential joint measurement

Use 784 active pairs at release l=.715 in each arm. This fits both caps since .285^784≥.99^98000 and 784l<980. Choose identical real cosine-power envelopes as in PLR1. At the output after loss, the signal modes alone have covariance pI+h θ·σ where p=η/2 and h=ηl. Let a=p(1−p), μ=hθ and q=a+||μ||². Measure spin components S_j=dΓ(σ_j/2), which vanish on empty and doubly occupied states. Thus E S=(μ₁,μ₂,0), and each squared spin has expectation q/2 by the single-sector weight 2q.

For a batch of m copies form totals X,Y,Z of these three spins. Randomly exchange the first two measurement axes with probability half, independently per batch, restoring the labels on output. In the chosen order measure X with Kraus density

    K(t)=(2πs)^(−1/4) exp[−(t−X)²/(4s)],    s>0,

then measure Y sharply. This is normalized by spectral integration. The first outcome has the X law convolved with a Gaussian of variance s. Ignoring it multiplies X-basis coherences of eigenvalue gap d by exp(−d²/(8s)) by completing the square. Equivalently apply a common X rotation by a normal angle of variance v=1/(4s), since this has the same characteristic function. Each spin rotates as a Pauli spin on the single sector and as zero on the other sectors.

Multiply the Y report by exp(v/2) to remove the mean attenuation. Given rotation angle φ, the single-copy expectation is μ_y cos φ and second moment remains q/2. Distinct copies are independent conditional on this angle for the second marginal. Hence its corrected total variance is

    m[q exp(v)/2−μ_y²+(m−1)μ_y²(cosh v−1)].

Indeed exp(v) E cos²φ=cosh v. The first variance is m(q/2−μ_x²)+s. No independence between the two reports is assumed. Conditional means after correction and restoring labels are the same for both orders. Thus the sum of variances per copy after averaging the order is exactly

    a+s/m+q(exp(v)−1)/2+(m−1)||μ||²(cosh v−1)/2.

## CPO2 · PROVED · Paid finite-risk reversal

Sum the restored reports over independent batches and divide by 784 l times the clipped BLC4 pilot estimate of η. Conditional on the pilots the sum of squared bias terms is at most ||θ||² times the squared relative scale error. Its expectation is bounded by .35²(1−.9e)/(4000·.9e), e=.955, by projection and the pilot variance. The variance term is bounded by the CPO1 expression with a≤1/4 and ||μ||²≤l²·.35², divided by 784(el)². The [receipt](experiments/pointer.txt) bounds total risk uniformly by .001157 for m=8,s=.65, .001022 for m=16,s=1 and .000760 for m=784,s=16. Exponential tails are bounded absolutely.

For comparison take θ=0,η=e in the actual BLC4 linear-correction receiver. Before calibration the two nominal reports are unbiased on their axes. VLE2 bounds the sum of the scalar information of the disjoint axis groups by 8·414.14 by its per-slot cost bound, irrespective of axis. Cauchy between each centered report and its group score gives variance at least the reciprocal group information. Thus their sum is at least 4/(8·414.14). Multiplication by the independent weight with mean .99 at that endpoint leaves risk at least .99²/(2·414.14)>.00118. This is an actual risk floor for the specified estimator, not a comparison of two upper bounds.

Eight coherent copies thus suffice for a strict reversal. No minimum batch size is claimed. BLC2 and RDR3 concern classical memory and remain valid. A joint instrument on the assisted field must also be considered before comparing the optimized classes. Finite storage noise and the implementation of the pointer interaction are unpriced.

## OPEN

Can an assisted joint record beat arbitrary coherent signal-only strategies under the same emission and loss budgets?
