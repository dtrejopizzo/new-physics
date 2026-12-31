# CLOSED · Recycled qubit readout complexity
## Record check
[Search](bibliography/). Reopen [1672 C](../phase-1672-calibrated-register/FINAL-MEMO.md). Median count, six-point prior and finite grid were chosen during analysis. A preliminary finite calculation omitted the pilot bias cross term. The corrected certificate includes it. Priority OPEN.

Keep the 1672 square R=.09, g=.85≤λ≤1, n signal and k pilot electrons. The gain is fixed, input dephasing independent, Bell loads and control ideal. Only qubit readings count toward M. The departing charge and Ly outcomes and classical computation are available throughout. Write w=λx, H=.6. Risk is summed squared error before attenuation.

## QR1673A · PROVED · A logarithmic reading construction
Let D=2^m be the largest power of two with 5D²≤n. For large n take five independent runs. Within each, for j=m−1 down to 0, initialize a fresh balanced qubit, use the same controlled score angles ±z/2 on D·2^j signal arrivals, then read a binary equatorial observable and recycle. Set z=1/(HD). This costs 5D(D−1) signals. Unused signals may be discarded. Ignoring departing scores for X, each qubit has complex coherence
    (c+i b w)^(D·2^j) = ρ^(2^j) exp(i 2^j φ),
where c,b are the characteristic functions in 1670, ρ=|c+i b w|^D, φ=D arctan(bw/c). Uniformly 1−ρ≤DHz²/2 by Bernoulli. Also φ converges uniformly to w with derivative tending uniformly to one by 1−Hz²/2≤c≤1 and Hz−z³/6≤b≤Hz. Thus eventually |φ|≤.2 and the inverse slope is bounded by two.

Decode an integer l modulo D, least significant bit first. At frequency 2^j the previous bits give l modulo 2^(m−j−1), say l₀. Read the quadrature at angle 2π·2^j l₀/D. Assign the new bit zero for plus and one for minus. The conditional probability of the bit consistent with l is
    [1+ρ^(2^j) cos(2^j(φ−2πl/D))]/2.
Given the fixed parameter, each step can equivalently replace its ideal bit by a fair coin with independent probability 1−ρ^(2^j)≤2^j/(2HD).

Let Δ be the circular distance from the decoded grid point to φ. If the lowest frequency index replaced is j, condition on all higher decisions including that replacement. The remaining j bits are ideal on a shifted grid of size d=2^j. If none are replaced use d=D. Multiplication of the ideal cosine squares gives probability
    [sin(dδ/2)/(d sin(δ/2))]²
at a grid point of signed circular error δ, with the continuous value at zero. This follows by iterating sine doubling. Thus the conditional tail beyond t is ≤min(1,C/(dt)) for an absolute C: use |sin(δ/2)|≥|δ|/π and at most two grid points per distance shell of width 2π/d on either side, summing inverse squares by the integral test. This includes d=1 by enlarging C.

For u=Dt≥1 the unconditional tail is bounded by C′(1+log u)/u. Indeed indices with 2^j≤1/t have total replacement probability O(1/u) by geometric summation. Each larger index costs O(1/u) after multiplying the conditional bound by its replacement probability and there are O(1+log u) such indices. Include the ideal event once. This accounts for early binary mistakes rather than assuming reliable unwrapping.

Take the median of the five signed principal estimates after projecting each onto the allowed phase interval. For t≤1 a projected error above t requires circular error above t since the true phase lies within .2 of zero. Independence bounds the median tail by ten times the cube of the individual bound. Integrating twice t times the tail gives O(D⁻²) since the integral of (1+log u)^3/u² from one to infinity converges. Invert to obtain O(1/n) risk for w. For Y the departing mean is path independent with slope at least H−z²/2 by 1670 C. Bounded martingale differences yield O(1/n) error for λy. Use the k pilots of 1672 B, divide by the clipped gain and clip coordinates. The elementary squared triangle inequality gives O(1/n+1/k) without assuming unbiased phase inversion.

## QR1673B · PROVED · Necessary growth and finite floor
For k proportional to n, the silent-line lower R²/(3·4^M) of 1672 A forces M≥(log₂ n)/2−O(1) for O(1/n) risk. A uses 5m≤(5/2)log₂ n. Together with 1672 C this proves the logarithmic order, not an optimal prefactor. A single terminal register instead requires dimension of order √n. The qubit construction still requires coherent segments of order n.

For two binary readings use a uniform prior on six equally spaced points of [−R,R] at y=0 and λ=1. Pre-sample independent random seeds for every silent transition conditional on available records, as in 1671 C. At fixed seeds only four reconstruction levels remain, even for partial readings. Nearest assignments form consecutive clusters. A cluster of size b contributes (2R/5)² b(b²−1)/72 to the mean error by summing squared deviations from its centroid. Discrete convexity minimizes the total at sizes 2,2,1,1 giving 2R²/75. This improves the continuous uniform prior bound for two binary readings. It does not apply to arbitrary nonsilent side information.

## QR1673C · CONDITIONAL · A separate finite implementation
At N=50000 choose k=4000, n=46000. This test uses equal short blocks instead of the large-n dyadic design. For M=400 blocks of L=115 set z=10 arctan(.011), Q=2.28. Read the phase sign at each block end. Its mean is p(u)=Im(c+i b R u)^L for u=λx/R. Estimate w by RQ times the sample mean. Estimate λy by the average departing Ly divided by its known slope. Apply the same clipped pilot and final division as above.

In units of R², before division, the X risk at u is (u−Qp)²+Q²(1−p²)/M. For pilot error δ the mean square is ≤V=(1/H−g²)/k. Clipping an unbiased pilot changes its mean by at most √V/2 because each one-sided expected excursion is bounded by half the unprojected mean absolute error. Hence add at most |u||u−Qp|/(62g) for the X cross term, using √V≤1/62. The Y cross term vanishes by independence and unbiasedness. Add 2V for the two squared pilot terms and divide the total including Y by g². Bounding the denominator first is valid for the entire nonnegative squared numerator.

[Exact check](checks/local.py). The sine and cosine multiples are rational by double angle. On [0,1] put d=LRb. The characteristic modulus is at most one so |p′|≤d and |p″|≤d². The code bounds both smooth sign choices for the absolute cross term by linear interpolation on 1000 intervals, adding the maximum second derivative bound times mesh squared over eight. This follows from the interpolation remainder applied separately to each sign and then maximizing. Symmetry covers negative inputs. Truncating each coefficient toward zero at scale 10²⁰ costs ≤L·10⁻²⁰ in p, and the risk expression is Lipschitz with constant below 50 there by Q≤3.48. For Y use 1656 B at angle z/2 with raw moment ≤H+2(z/2)² and slope ≥H−2(z/2)². The two paths have identical mean so there is no common-angle variance.

[Replay](experiments/local.txt) gives risk ≤.026477 R² at 400 readings, strictly below 2R²/75. At 1000 readings of 46 signals the bound is .025144 R². These are different comparators from 1672's larger register and do not establish equal finite constants. Next price finite coherence and phase drift at fixed reading count. All gates OPEN.
