# CLOSED · Fixed delay complexity under time concentration

## Record check

[502-2](../phase-502-carrier-cancellation/FINAL-MEMO.md) reopens with concentration. [Search](bibliography/). Priority OPEN. Grid, trace loss, dimension tests and examples selected after design. Unlike CC2 the upper experiment assumes calibrated phase, common known loss and accurate times. The source is an arbitrary mixed one-electron state in an ideal selected band.

## DLY1 · PROVED · Exact population threshold on a cardinal span

Remove a known carrier above angular half-width B and measure time in units π/B. The envelope band is [−π,π]. The functions s_j(x)=sinc(x−j), sinc(x)=sin(πx)/(πx), j integer, form an orthonormal basis by Fourier series on that band, with continuous values at removable zeros. The measurement at lag d resolves the complex slice ρ(x,x−d) by CC2 quadratures. Count distinct positive lags, include the time diagonal free and use Hermitian symmetry. No energy data in this first threshold.

On n consecutive cardinal modes every kernel has the form

    H(x,y)=g(x)g(y)P(x,y),    g(x)=sin(πx)/(π ∏_j(x−j)),

with bidegrees ≤n−1. Indeed the factors s_j/g are signed Lagrange basis polynomials up to nonzero scales. Vanishing on an open interval of each slice implies polynomial divisibility by

    (x−y) ∏_d ((x−y)²−d²)

because distinct linear factors are coprime and the common prefactors are nonzero off isolated points. Hence with k positive lags the complex nullity is max(n−1−2k,0)² by degree in each variable. The kernel space is adjoint invariant, so Hermitian real nullity is the same by splitting into real and imaginary Hermitian parts. Every nonzero Hermitian null element is traceless by the time diagonal. Normalizing its positive and negative parts gives orthogonal states with identical data. Thus exactly ceil((n−1)/2) distinct positive lags suffice and are necessary in this span. The argument promises no conditioning for nearly coincident lags.

## DLY2 · PROVED · Lower bound for the continuum including energy

Let the time interval have integer length T≥2, translated to [0,T], and require outside probability ≤ε with 0<ε<1. Set n=T−1 and take modes 1 through n. The compression of outside multiplication has trace at most

    Σ_j (1/j+1/(T−j))/π² ≤ 2(1+log n)/π²

by integrating the inverse-square tails. Discard its eigenvectors above ε, at most r=floor(2(1+log n)/(π² ε)). Every state supported on the remainder has the required concentration. Requiring a Hermitian kernel to be supported there costs at most 2nr real linear constraints by the dimension difference. Its frequency diagonal on the band is a trigonometric polynomial of degree ≤n−1, costing at most 2n−1 more. Therefore if

    max(n−1−2k,0)² > 2nr+2n−1,

orthogonal states satisfying all promises still give identical slices and both identical marginals. The positive and negative parts remain in the retained subspace. This holds for any prescribed fixed menu, including adaptive selection within it, with any copy count and known weighted path sums using only those differences. It does not bound arbitrary coherent preprocessing or a randomized menu drawn from a continuum. One multi-path setting can generate many differences.

In trace distance (half trace norm), identical record laws imply worst expected loss at least 1/2 by the triangle inequality. For fixed ε and large T, a uniform improvement needs at least T/2−O(√(T log T/ε)) positive lags. Padding or inscribing integer intervals gives the same leading order for noninteger lengths.

## DLY3 · PROVED · Stable estimator without analytic continuation

Take T=N integer cells. Draw one uniform U in [0,1) independently of the state. Project onto the N cardinal modes centered at x_i=i+U, i=0,...,N−1. The matrix of the compression is exactly ρ(x_i,x_j), since the shifted basis evaluates at its centers as Kronecker deltas (Fourier inversion). The omitted mass l has expectation at most ε by integrating the sampled diagonal over U. This randomization changes only postprocessing. The lag menu is fixed at 0,...,N−1.

Use m fresh copies per lag, equal known efficiency η>0. As in CPD2 use four random phase commands and score twice the signed unit phasor divided by η, zero on loss. For lag d estimate all entries i−j=d by sample means of that score times

    2 sinc(2(x−x_i))

at the port timestamp x, assigning zero outside [−P,N+P] with padding P>0. The zero-lag output can instead use direct tags divided by η. Without clipping the mean is the desired entry: the slice has frequency support [−2π,2π] by frequency differences, so convolution with this low-pass kernel reproduces it. The slice is integrable with L¹ norm ≤1 by positivity and Cauchy–Schwarz, and bounded by band evaluation, justifying inversion. Clipping therefore biases each entry by ≤1/(πP).

The squared vector norm of the kernel weights is ≤4 since Σ over all integers j of sinc²(v−j)=1 by Parseval, and our centers select every second index. Thus per diagonal the expected squared Euclidean fluctuation is ≤16/(mη), including unsuccessful trials. Fill the opposite triangle by conjugation and take real diagonal. The full squared Frobenius fluctuation in expectation is ≤16(2N−1)/(mη). No independence of entries on a diagonal is required.

Project in Frobenius norm onto density matrices (diagonalize and project eigenvalues onto the probability simplex by unitary invariance and diagonal pinching). Compare with the compression plus l I/N. Nonexpansiveness, the trace/Frobenius bound √N and triangle inequality give expected trace distance to the original state at most

    √ε + ε + (√N/2) [ N/(πP) + √(16(2N−1)/(mη)) ].

Indeed compression without normalization costs at most √l in half trace norm: purify and compare a unit vector projector with its unnormalized projected version, whose difference has half trace norm √(4l−3l²)/2. Partial trace contracts this norm. Refilling costs l/2 and the comparison matrix differs from the noiseless compression by l/√N in Frobenius norm. Average using Jensen. This is a uniform expectation over shifts and observations, not a high-confidence radius.

## DLY4 · PROVED · Resource interpretation

For fixed target mean error strictly between √ε+ε and 1/2, DLY2–3 give linear order in duration times angular half-bandwidth for fixed positive lag menus. Sufficient padding scales as N^(3/2) and sufficient copy count as N³/η at fixed slack. Neither is proved optimal. The [certificate](checks/scale.py) and [receipt](experiments/scale.txt) check separate examples. At T=10000 and ε=.01 even 3800 positive lags fail. At T=4, ε=.0025, η=.8, P=200 and 100000 attempts the mean bound is below .135. This class is nonempty. Take the normalized Gaussian amplitude proportional to exp(−π(x−2)²/4) and project onto the band, then normalize. Before projection both outside probabilities equal erfc(√(2π)) by the Gaussian transform. Each is at most a=exp(−2π)/(π√2) by integrating the Gaussian tail against the ratio of the integration variable to its lower endpoint. The projected outside norm before normalization is ≤2√a by triangle inequality, so leakage is ≤4a/(1−a)<.0025.

## OPEN

How much of this order law survives paid estimation of a shared time-dependent phase and loss? The CPD disk cancellation cannot simply divide by an unknown intensity at zeros. Hardware bandwidth and thermal background remain separate gates.
