# CLOSED · Centered phase noise and a narrow neutral Fourier register

## Record check

[Design](DESIGN.md), [screen](bibliography/), [absolute shifts](../phase-1256-cumulative-charge-stream/FINAL-MEMO.md), [efficient score](../phase-1257-single-ladder-efficiency/FINAL-MEMO.md), [resource model](../phase-1262-neutral-block-routing/FINAL-MEMO.md). Same equatorial phase and sine reference. Count persistent charge span and maximum multiplicity between probes. Allow ideal invariant instruments including continuous classical readouts, arbitrary classical storage and fresh sharp charge supplies as in CS1256A. We relax the single outgoing bit restriction of NB1262B. No other phase standard.

## CP1263A · PROVED · Exact centered noise representation

Take B=ceil(log⁶ N), m=floor((pN−N^0.7)/B), n=Bm survivors, aborting on shortage as in NB1262C. Write L=√n/log³ n. In a virtual unbounded ladder initialize charge l with reference amplitude r_l, and conditional neutral integer j with normalized amplitude proportional to exp(−(j−l)²/(4L²)). This is an invariant isometry. At slot i transfer bit x to the ladder less the deterministic floor increment of i/2, measuring a continuous neutral pointer φ_i with amplitude exp(−ixφ_i) against normalized Haar measure. Orthogonality of the two characters makes this an isometry into the instrument output. At block ends i=bm, b<B, write α=b/B. Given charge q and previous absolute shift s (initially zero), measure a real u with positive square-root Gaussian amplitude of variance L² centered at

    q+s−(1−α)j.

Set q to q+s−floor(u) and s to floor(u). This is a homogeneous charge shift conditional on the record. Finally Fourier measure j with amplitude exp(−ijψ) and use corrected angles β_i=φ_i−ψ. Ignore the shifts in estimation.

The full β law equals a mixture of independent densities 1+cos(β_i−θ−ξ−δ_i) against normalized Haar measure. Here ξ has the sine reference Fourier law of SL1257A and independently

    δ_i = Σ_{b<B} (1{i≤bm}−b/B) G_b,     G_b independent N(0,1/(4L²)).

Indeed expand the two input histories with bit differences e_i=x_i−x'_i and E=Σ e_i. Final charge equality forces l−l'=−E. Integrating ψ after changing variables forces j−j'=−E. Hence the two initial packet amplitudes match and their product sums to one at fixed l,l'. The centers at b differ by Σ_{i≤bm} e_i−αE regardless of previous shifts. Integrating their Gaussian root product contributes exp(−(Σ_{i≤bm} e_i−αE)²/(8L²)). These factors are exactly the characteristic functions of the displayed independent noises. Summing the reference pairs gives the ξ characteristic function, and expansion of the cosine product gives the bit sum. The Fourier readout on the integers is understood by the unitary map to square-integrable circle functions, or by finite truncation and norm convergence.

## CP1263B · PROVED · No leading precision cost

In every block designate the same floor(m n^(−1/4)) slots as pilot. Use SL1257B with p=1, continuous corrected angles, n samples and K=floor(√log n). The pilot size is asymptotic to n^(3/4). Both pilot and main sets have exactly zero average δ, since each samples blocks equally. With probability 1−o(n^−A) for every fixed A, max |δ_i|≤√B log n/L by Gaussian tails. Conditional on these noises and ξ, the sample means P and T_1 of SL1257B differ in expectation from the common-phase values at t=θ+ξ by O(B log² n/L²)=n^(−1+o(1)) by Taylor expansion. All higher harmonics have zero expectation.

For clarity the estimator uses P twice the pilot mean of exp(iβ), T_k the main mean of exp(ikβ), and

    Z=P+iP·2 Σ_{k=1}^K (−1)^(k+1)(K+1−k)/K Im(T_k conjugate(P)^k).

At u=exp(it) its expansion is u plus u times the real part of (P−u) conjugate(u), plus iu times the main mean of the sine score in SL1257B, plus remainder. The pilot tangent cancels by the coefficient of T_1. The remainder has conditional L² norm n^(−3/4+o(1)) by bounded independent fourth moments and derivative bounds exp(O(K)) on the input box. The score mean is O(n^(−1+o(1))) and each variance is 1+1/K+o(1) by the same sine orthogonality calculation and density perturbation bounded by max |δ_i| times O(K²). The pilot radial term projected onto the true tangent has squared expectation O(n^−1 n^−3/4) using independence of ξ and its second chord moment. The centered score has zero cross term with sin ξ by conditional centering. Thus Im(Z exp(−iθ)) has second moment at most 2−2cos(π/(d+1))+(1+o(1))/n. The fourth moment of Z exp(−iθ)−1 is n^(−3/2+o(1)) by the polynomial Lipschitz bound and the sine fourth moment of SL1257B. Exceptional noises cost less than any inverse power since |Z|≤exp(O(K)). The small-disk argument of SL1257B now gives the optimal leading chord risk for arg Z uniformly in θ.

## CP1263C · PROVED · Polylogarithmic multiplicity at input-scale span

Put H=ceil(12L log n). Restrict charge to [−H,d−1+H], translated by a sharp offset. Reject transitions outside by a flag. In the virtual experiment the marginal probabilities of diagonal charge tests are classical after integrating uncorrected φ, since differing input bits cancel and equal final charges then require equal l. Thus j−l has the discrete Gaussian law, the bits are fair, and each absolute shift equals its center plus Gaussian noise before flooring. Immediately after each shift q differs from (1−α)j by at most the absolute noise plus one. Until the next shift add a centered fair partial count and a rounding unit. Initially q=l. Since m=O(L²), the Gaussian tails and bounded increment bound give superpolynomially small probability of exit at any fixed step, even after a union bound. Here and below superpolynomial means smaller than n^−A for every fixed A eventually.

Restrict j to the integer interval I=[−d,2d] of length M=3d+1 and within it retain only discrete Fourier indices |k|≤ceil(log⁸ n), extended by zero outside I. Let P denote this projection. We bound the virtual squared loss from one projection after initialization or any shift. Integrating past φ in the squared norm kills all different bit strings, and tracing charge then kills distinct l. At fixed l, bits and shifts, the normalized j vector is a discrete Gaussian amplitude with center c and variance parameter

    σ²=L²/(1+Σ_b (1−b/B)²)

by completing squares, summing only past shifts. Under the diagonal experiment the observations q+s−u equal (1−b/B)j plus independent Gaussian errors. Thus c−l is a fraction in [0,1] times j−l plus a centered Gaussian term of standard deviation at most L, by the weighted least squares formula with prior weight one. Except with superpolynomially small probability c lies in [−d/2,3d/2]. Here d/L is of order log³ n and σ lies between L/√(1+B) and L.

For those centers periodizing the Gaussian amplitude on I changes its normalized vector by superpolynomially little in norm, by summing Gaussian tails at distances ≥d/2. Its discrete Fourier coefficients before normalization are, up to an origin phase,

    (2√π σ/√M) Σ_{a∈Z} exp(−4π²σ²(k/M+a)²) exp(−2πi c(k/M+a)).

This follows by integrating the Fourier series of the periodized continuous Gaussian and sampling at the M integers, with absolute convergence. For |k|≤M/2 the main term beyond the cutoff is exponentially small in log⁴ n since σ/M is at least a constant times log^−6 n. The other terms are bounded by Gaussian tails starting at frequency 1/2. Normalization costs at most polynomial factors. Hence the expected discarded squared norm is superpolynomially small.

Insert these projections after initialization and shifts, and the charge projections after every update. The norm difference of successful output vectors from the unprojected virtual ones is bounded by the sum of the individual virtual discarded norms by telescoping contractions in the direct integral of records. There are O(n) tests. Failure probability and change in bounded loss are therefore superpolynomially small. Between shifts the bit instrument acts trivially on j. All successful operations can be implemented as compressed maps between the indicated subspaces with the complement effect flagged, since P is neutral and output charge shifts are known per outcome. Terminal Fourier readout restricts to a POVM on the compressed space. Only the retained dimension is priced.

Consequently W=d−1+2H with H=o(√N), neutral multiplicity ≤2 ceil(log⁸ n)+1, and N times worst risk tends to π²/λ²+1/p by the collective lower bound. This gives a different tradeoff from NB1262C, with sharp shift supplies and continuous outcomes explicitly granted.

## OPEN

Whether constant multiplicity works remains unresolved. The construction does not bound classical resolution, gate bandwidth or sharp supply cost. Next test finite resolution or a bounded-multiplicity converse. [Exact checks](checks/center.py) cover centering and character bookkeeping, not asymptotic estimates. Priority pending.
