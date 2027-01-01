# Matched blank contrasts in a filled continuum

## Record check
[2295](../phase-2295-positive-aperture/LAW.md) supplies the positive-frequency input and cosine shells, [2293](../phase-2293-delay-spin-record/LAW.md) the delay polarizations. See [screen](bibliography/). The multiscale allocation below was added after deriving the fixed-cutoff variance.

## SC2296A · CONDITIONAL · Contract
Use one spin-polarized species per rail, the 2295 pair with aperture probability p≥1/2 and B≥200. Each rail carries an independent gauge-invariant quasifree background supported in negative frequencies, possibly the whole occupied negative half-line. Combine by the graded product on orthogonal frequency spaces with the fixed one-per-rail positive-frequency signal (arbitrary orbital entanglement). Independent preparations. After aperture restriction optionally project onto the first J Neumann cosines per rail and discard other modes, then apply the complete 2293 delay instrument. Uniform independent detection efficiency η>0 on all particles, known here, number and time resolving, no saturation. In every block of two trials use identical fresh random delay settings, one pair injection and one independent blank with the same background. No identification of signal clicks. Write N=nη² for n such blocks, hence 2n windows. Allow unknown background changes between blocks within a common bound, independent of the choices. The projection is an ideal trusted memory operation with unpriced implementation.

## SC2296B · PROVED · Subtraction before forming products
For a desired single-rail cosine matrix unit k,l sum over all its detected events the bounded complex weight

    w(t,b)=2b [u c_k(t)c_l(t−d) + conj(u)c_k(t−d)c_l(t)],

using zero-extended normalized cosines and 2293 notation. Subtract the corresponding blank sum, giving Δ. Use Δ₁Δ₂ for the two-rail coefficient. Indeed at fixed settings the sum is the second quantization of output multiplication by w (real and imaginary parts separately). Its mean on a one-particle input f over the sea is the sea mean plus η times the one-particle expectation in f, by additivity of the one-body density on orthogonal input sectors. This holds after any common contraction by pulling the effect back. The blank cancels the scalar sea term. By polarization the compressed mean operator on the incoming one-particle space is precisely the pulled-back signal effect times η. Local measurement forms tensor across rails since they are even and the two backgrounds and blanks are independent. Thus this compression gives the product expectation also on entangled inputs. Averaging settings by 2293C gives η² times the corresponding entry of R=QρQ* for k,l<J on each rail (no restriction for J infinite). Compression on both sides leaves these entries unchanged. Uncentered products retain the cross terms. This argument does not require classical independence of sea and signal clicks within a rail.

## SC2296C · PROVED · Variance after exchange
Suppose the accepted background before loss has trace at most L per rail. One can take L=J for a finite projection by exclusion, or L=W/(2π) without projection for a filled band of angular width W by integrating its restricted Fourier kernel (equivalently the squared Hilbert-Schmidt norm of band synthesis on unit time). At fixed settings and any unit positive-frequency vector f the sea with f added is quasifree: its occupied covariance is the orthogonal sum with |f><f|, with determinant moments by expanding on the two independent sectors. Linear isometry, restriction and vacuum loss preserve determinant moments by multilinearity. The detected covariance K therefore has trace ≤η(L+1).

For multiplication W by w, the centered absolute second moment of the sum is

    Tr K W* W − Tr K W* K W ≤ ||w||∞² Tr K.

Indeed the same-particle term contributes the first trace and the distinct-pair determinant cancels the mean square leaving the negative squared Hilbert-Schmidt norm of √K W √K. Trace-class approximation justifies the integrals since the two-point factorial mass is bounded by (Tr K)². Adding independent blank variance and squared mean difference gives E|Δ|² ≤3·8² η(L+1), since |w|≤8. This holds on every unit f and hence bounds the positive compressed second-moment operator in norm. Tensoring these bounds controls entangled inputs as well. Thus for m independent matched blocks the average product divided by η² has entry root mean square error at most 192(L+1)/(η√m). No unknown covariance enters the statistic.

## SC2296D · PROVED · Finite sea
For a known upper bound L on finite accepted occupation, take no projection. Apply 2294C to R with shell masses ≤2B/i² and effective sample size N/(1+L)² by C. This gives expected trace error at most an absolute constant times

    min(1, B^(3/5) ((1+L)²/N)^(1/5))

for the normalized estimate of τ. Indeed take the positive part of the Hermitian reconstruction and normalize, using an arbitrary density if zero. As in 2294C its distance to R before normalization is controlled by twice the initial error, and normalization costs at most twice that bound divided by p. Use the trivial density risk bound when smaller. The exponent matches the clean upper rate at fixed L. The 2295 lower bound applies to the uniform class including vacuum (blank data then contain no signal). It need not be sharp at a particular fixed nonempty sea.

## SC2296E · NO-GO · Direct all-band event lists
On the whole filled half-line the aperture sea has infinite trace since every bounded subband gives the preceding trace lower bound and the subband widths are unbounded. For an increasing complete finite-mode exhaustion, mean detected number on a blank tends to infinity at η>0 and variance is at most the mean by C with unit weights. Chebyshev makes the probability of any fixed finite upper count tend to zero. A finite total particle count dominating those occupations is impossible. This excludes a direct finite list of all events, not relative-current measurements.

## SC2296F · PROVED · Multiscale finite memories for the full sea
Let H=1+floor(log₂ n) for n≥1. For dyadic j=1,...,2^(H−1) allocate floor(n/H) matched blocks to J=2j, charging unused slots as idle. Estimate the i,j shell block of R for i≤j only from that group. For each block either omit it at trace cost ≤2B/(ij) or use C, summing squared entry errors and multiplying by square root of smaller rank as in 2294C. The latter costs ≤C₀ i²j² √(H/N) for an absolute constant (e.g. 10000), since floor(n/H)≥n/(2H). Choose the smaller deterministic bound. Hermitize as before.

For fixed j, put z=ij. The sum over i of min(2B/z,C₀ z² √(H/N)) is bounded by a constant times B^(2/3)(H/N)^(1/6) by summing geometric series on either side of their crossing. Sum over H groups and mirror. The unmeasured tail j≥2^H costs O(B/n) by summing 2B/(ij) over dyadic indices. Hence after normalization risk is at most a constant times

    min(1, B^(2/3) H^(7/6) N^(−1/6) + B/n).

In particular the estimator is consistent at fixed B and η, even for the negative half-line. No cutoff exceeding twice the crossing z is needed for retained blocks since i≥1. Omitted groups may stay idle. This is a sufficient rate only.

## SC2296G · NUMERICAL · Correlation control
If the two rails share a gauge-invariant quasifree background with off-diagonal covariance c between two counted modes, their count covariance equals −|c|² by the two-point determinant. With no signal and an independent identical blank the expected product of the two differences is −2|c|². The [control](checks/control.py) checks this obstruction for unit weights and a rank-one coherent sea, and verifies the one-rail variance identity and mean subtraction for a rotated two-mode analyzer. This is a diagnostic of the centering step, not impossibility for all correlated backgrounds.

## SC2296H · OPEN · Remaining distinction
Does the filled half-line impose a strict rate penalty for delay counting with projected memories, or can another accepted mode family remove the growing occupation cost? The upper bound alone cannot decide. Neither an interacting source-sea coupling nor finite response time is included.
