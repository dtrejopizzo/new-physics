# One report before either request

## Record check

13 December 2026. Reviewed the [design](DESIGN.md), [prior work](bibliography/), [route register](../../05-meta-and-planning/ROUTES-INDEX.md) through 037-30, [context](../../01-context/), [raw measurement](../phase-032-three-packets/NINE.md), [assignment transfer](../phase-035-alphabet/ASSIGNMENT.md), [ACS1](../phase-035-alphabet/SPECTRA.md), [XMA1–4](../phase-037-marginal-error/ERROR.md) and [XMC1–6](../phase-037-marginal-error/CERTIFICATE.md). The common encoder is a changed constraint permitted by 037-27. Searched for delayed requests, fixed common parent, calibration, total variation, Bernstein integration and robust comparison. All numerical choices apart from the resource and decision rules are post-inspection. See [selection](checks/SEARCH.md), [program](checks/common.py) and [receipt](experiments/common.txt).

## JXA1 · PROVED · Combining requests

Fix the one-electron measurement and encoder. Use the three-dimensional Hilbert space, normalized templates, Gram matrix G and signs of [QM1](../phase-032-three-packets/MARGINALS.md). All operators below are finite matrices on that span. For each input density and each axis the target is its incident law times .08 plus the incident law of the maximally mixed state times .92. Error is the maximum of marginal TV over axes and states. TV is the supremum over measurable events, equivalently half the integrated absolute difference. The raw tolerance .0005 applies before encoding, uniformly on states. A changed raw measurement must be linear, positive and normalized.

Positive momentum and energy are related by a measurable bijection on the band. It preserves TV. Thus it suffices to give three output kernels per label for energy, incident Fourier time and position. Conversely any admissible answer to each late request supplies these three marginals, taking just one of the two spectral kernels. Use their conditional product on each label and relabel the spectral coordinate for the selected pair. This preserves every marginal. The admissible errors are identical in the two descriptions. Conditional independence requires private coins and does not imply a product law on the input state. This argument prices neither the correlation of ideal outcomes nor the variation of a specified joint law.

## JXA2 · NUMERICAL · Signed response and drift

Use the 8625 digits of TABLE in QN2 order to emit 0 through 7. Always emit 8 on rejection. The counts on the first eight labels are 1078, 1923, 951, 910, 1436, 1079, 649 and 599. Keep the physical settings of QN3 throughout. No additional erasure. The response A has QN1 rows rounded to twelve places and rejection by trace completion. All 81 inverse entries of the product with its rational inverse are checked. Write $\widehat B_j$ for the packet coefficient matrix of column j of the inverse, with printed Gram $\widehat G$ and $P=\widehat G^{-1}$. Each trace equals one. The maximum column one-norm is below 23 and squared Frobenius norm below 119 for the coefficient matrices. Strict principal minors give
$$
 -6.7P<\widehat B_j<9.48P,\qquad
 \widehat B_j-\widehat B_k<13.2P
$$
for every ordered pair.

These pass exactly the transfer hypotheses of XMC1. In particular the overlap allowance is $3\cdot10^{-12}$ per complex entry, the response column allowance $1.1\cdot10^{-9}$ in half one-norm, the physical dual trace norm below 18 and the operator diameter below 13.21. On the calibrated response the perturbation in XMA2 has maximum row half one-norm
$\eta<18(.0005)+24(1.1\cdot10^{-9})<.00901$. The normalized score displacement, including Gram transfer, is below
$3(13.21)\eta/(1-2\eta)+10^{-6}<.38$.
Hence for every allowed calibration the inverse exists. Its signed conditional laws $r_j$ have mass one and reproduce the targets exactly by linearity. For either sign of a density they satisfy
$$
 r_j \ \ge\ .08\,w H_j w^\dagger,\qquad
 H_j=\widehat B_j+(11.5-.38)P/3.
$$
Here w is the row in ACS1 with the envelope restored. Measures are $du$ and $ds/(2\pi)$ for the spectral and Fourier laws respectively. The bound holds simultaneously on all three axes, including zero intensity. It certifies a lower envelope, not positivity.

## JXA3 · NUMERICAL · Lost mass including both exterior regions

For each axis compute upper bounds on $n_j=\int(r_j)_-$ from the negative part of the lower envelope. Use the same phase series, Fourier quadrature and exact shift as ACS1. The squared Frobenius norms of the H matrices are below 1600. With $Q=10^{60}$ subtract $10^{-15}$ from each quadratic polynomial in units of $Q^{-3}$, covering the ACS1 error, including matrix rounding. The spectral polynomial at this step excludes the common scalar envelope.

**Energy.** Let $y=\sqrt u\in[\sqrt{.05},\sqrt{2.05}]$. On each of 24 equal panels write $y=c+ht$, $|t|\le1$. Restore the mass factor
$$
 2y\cos^2(\pi(y^2-1.05)/2)=y(1+\cos(\pi(y^2-1.05))).
$$
Approximate the cosine by taking the real part of the phase recursion of degree 32. In the complex y disk of radius .8 about c the exponential has modulus below $10^{12}$, while $h<.026$. The tail is below $10^{12}(.026/.8)^{33}/(1-.026/.8)<10^{-36}$. The integer center and edges err by fewer than 51 units of $Q^{-1}$. The phase input errors are below $10^5/Q$ including those roundings. For the two nonconstant phase coefficients the sum of their absolute values weighted by degree is below .26, so the rounded recursion propagates absolute errors below $10^{-50}$ by induction. The exact factor is nonnegative. Multiply the lower polynomial by it first. Replacing the factor by the degree 33 approximation costs below $10^{-24}$ since the lower polynomial has magnitude below 121 and the factor error is below $10^{-34}$. Subtract this extra allowance in the product, of degree 97 in units of $Q^{-5}$. In units of $1/Q$ use $2\lfloor(\mathrm{KH}-\mathrm{KL})/48\rfloor$ minus 2 or plus 4 to bracket the exact panel width.

**Conjugate axes.** Use $s=2\pi(k+t)/D$ with D the width in u for time or in y for position. The mass factor for the local mean is $2/D$. For position bound $DQ$ by the rounded width plus or minus two. Use the lower scale for overlap and the upper for negative mass. Keep all even k through 246 and 50 respectively.

**Integration.** For a lower polynomial p of degree d, compare its constant with the sum R of the remaining absolute coefficients. If $p_0\ge R$ charge zero. If $p_0\le -R$ charge $-\sum_{i\ {\rm even}}p_i/(i+1)$ for the mean with measure $dt/2$. Otherwise recurse on $(t\pm1)/2$ multiplying coefficients by $2^d$ for integer shifts. Divide the sum by $2^{d+1}$. At depth thirteen the unsigned bound $R-p_0$ is sufficient. The receipt counts 954, 58535 and 2033 final intervals respectively over the nine rows. Multiply by .08 and the corresponding scales. Round the resulting mass bounds upward to integers n in units of $10^{-12}$.

**Tails.** For time use XMC3 at $|s|\ge768$, with mixed tail mass below $4\cdot10^{-9}$. For position set $S=|s|\ge250$ and use the vertical contours of [ST1](../phase-033-single-shot/TAILS.md), in the half-plane $\Re z>0$, $z=y+i\,{\rm sign}(s)t$, $t\ge0$. On the two endpoint lines
$$
 |\sqrt{2z}|\le1.7 e^{2.24t},\qquad
 |\cos(\pi(z^2-1.05)/2)|\le(\pi/2)t(2.864+t)e^{4.5t}.
$$
The second inequality uses the endpoint zero and $|\sin v|\le |v| e^{|\Im v|}$. The three phase moduli are at most $e^{32t}$ since $4\pi y<18$. On the horizontal segment the same exponential rates with at most polynomial growth give a vanishing integral. The endpoint bound before Fourier decay is $7.66t e^{40t}$ using $1+t/2.864\le e^{t/2.864}$. Thus each amplitude is below $2(7.66)/(S-40)^2<22/S^2$. Both tails of the mixed law together are below
$$
 \frac{22^2}{.995\cdot3\pi\cdot250^3}<3.4\cdot10^{-6}.
$$
The spectral bounds of JXA2 imply that the negative envelope costs less than twice the mixed density, even after Gram transfer. Charge each row 0, 10000 and 7000000 additional units respectively. Any overlap with the compact intervals only increases these charges.

**State weighting.** The principal-minor test of XMC3 applied to $n^t A$ gives the strict ceiling b on the weighted sum at printed Gram. Here the leading coordinate and b are below $10^9$, so the $10^{-11}$ Gram change costs less than one unit. The raw and tabulation perturbations change the probability vector by less than .0005001 in TV, giving a total bound $b+1+.0005001\max_j n_j$ plus the row-independent tail. This uses cancellation of the signed change, whose sum is zero. The matrix calculation is repeated for each axis.

## JXA4 · PROVED · A positive decoder and frozen drift bound

Use $q_j=(r_j)_+/(1+n_j^{\rm true})$ where $n_j^{\rm true}$ is the actual negative mass. By [XMA1](../phase-037-marginal-error/ERROR.md) the correction costs precisely that mass. JXA3 controls its state-weighted cost uniformly. If the pairwise overlaps of the positive parts exceed c and the maximum negative mass is at most m, every pair of corrected probabilities overlaps by at least $c/(1+m)$. This follows by using the larger denominator for both densities. Freezing the nominal kernels adds at most $\delta(1-c/(1+m))$ with $\delta=.0005$, by coupling the unchanged part of the message probabilities and comparing all pairs on their residuals as in XMA3. No calibration observation is needed by this second reader.

For a lower overlap integral set $x=(1+t)/2$. The degree d Bernstein basis functions $\binom di x^i(1-x)^{d-i}$ are nonnegative and integrate to $1/(d+1)$ on the unit interval by successive integration by parts. The coefficient of $x^j$ in the sense of its representation at index i in this basis is $\binom ij/\binom dj$, zero for $i<j$, by the binomial theorem on the remaining $d-j$ factors. Expand $(2x-1)^k$ first. This gives the exact rational transform in controls. For each pair, integrate the coefficientwise minimum in this common basis. Its polynomial lies below both lower polynomials. Replace a negative integral by zero since the true positive parts are nonnegative. Sum per pair before minimizing. Omit all Fourier blocks with $|k|>16$ for this lower bound only.

## JXA5 · NUMERICAL · Bounds from the receipt

| Axis | Largest n | b | Pair overlap floor | Calibrated TV ceiling | Frozen TV ceiling |
|---|---:|---:|---:|---:|---:|
| Energy or positive momentum | 92612867 | 23967625 | .376970 | .000024013942 | .000335546397 |
| Time | 23686753 | 4308463 | .379198 | .000004330310 | .000314735803 |
| Position | 11043409 | 3657723 | .386275 | .000010663247 | .000317529232 |

The first two numeric columns are in units of $10^{-12}$ before the tails. The TV columns include the tails and use $m=(\max n+\text{tail})10^{-12}$. These are sufficient upper bounds. The kernels require ideal probability arithmetic for continuous samples. A finite electronic control is specified in the [comparison](CALIBRATION.md).
