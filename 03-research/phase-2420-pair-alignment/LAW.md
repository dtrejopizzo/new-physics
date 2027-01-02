# Phase alignment with no common orbital
## Record check
[Design](DESIGN.md), [search](bibliography/). Reopen [CP2419F](../phase-2419-capped-pairing/LAW.md) with two different measurement ensembles and an independent projected fit. All random settings are drawn before any signal is observed.

## PA2420A · CONDITIONAL · Class
Keep CP2419A's full capped class, including arbitrary parity-invariant nuisance states, matched pilots, visibility γ≥b and preassigned two-counter readout. Specify the previously free even-slot enumeration by increasing maximum index, then smaller index. Write x for the conjugated anomalous column. Retain D odd entries (0,j), j≤D, and the complete wedge on modes 1 through m, with L=m(m−1)/2 the least triangular number ≥D. Thus D≤L≤3D, all first 2D entries are retained and squared truncation error is at most (2D)^(−2s). No coefficient is assumed zero. Regularity still depends on the enumeration.

## PA2420B · PROVED · A passive wedge ensemble
Partition the m modes uniformly into ordered sets of sizes p=floor(m/2), q=m−p. On each set take an independent real vector with independent fair signs divided by the square root of set size. Their ordered exterior product a has unit norm. Sign averaging eliminates different unordered edges, and each edge crosses with probability pq/L, giving E aa*=I/L.

For every complex unit h, E|h*a|⁴≤9/(pq)²≤36/L². Indeed at fixed partition the unnormalized contraction is a bilinear sign sum with coefficient matrix H of squared Frobenius norm ≤1 (each crossing edge once). Conditional on right signs ξ the fourth moment is ≤3‖Hξ‖⁴ by the sign expansion of AR2418D. Expanding the squared sum of row energies and applying Cauchy and the same fourth moment bound gives E‖Hξ‖⁴≤3‖H‖_F⁴. Divide by (pq)². Each individual orbital has averaged projector I/m by signs and uniform partition.

## PA2420C · PROVED · Noise of the full wedge score
Independently choose wedges a,c on the two rails. Mix corresponding first orbitals, and corresponding second orbitals, by RP2416B with uniform cube root z. The two outputs are orthogonal within this setting. For coincidence C the score Z=4L² z C a c* has mean γ x_B x_B* on the wedge block B by real isotropy and the exchange filter. For any unit h write H(a)=|h*a|². Then
    E|h*Zh|² = 16L⁴ E[H(a)H(c) C].
To bound the last expectation let T be the two-particle density compressed to B and R the one-particle occupation matrix on these m modes. Their traces are ≤1 and ≤2 respectively. Averaging z removes exchange. In the annihilation product there are four terms with coefficient of modulus 1/2. The two same-rail terms give a*Ta and c*Tc before the factor 1/4. The two split terms together cost at most twice the sum of products of the respective orbital occupations by squared triangle and conditional independence. Odd cross terms vanish by parity.

Now E H=1/L and E[H(a) a*Ta]≤36/L² by spectral decomposition, B and Cauchy. For either individual orbital u, E[H(a) u*Ru]≤64/(Lm): the orbital fourth moment against a unit vector is ≤3/p²≤27/m² by conditioning on the partition, then apply Cauchy and trace ≤2. The preliminary constant 36 omitted part of the trace cost and is withdrawn on 2027-01-01 since 2√(36·27) exceeds 36 but is below 64. Independence across rails therefore bounds the weighted coincidence by
    (72/L³ + 4·64²/(Lm)²)/4.
Since L≤m², the quadratic score second moment is O(L) uniformly, even when the neutral pair density is concentrated in one direction.

## PA2420D · PROVED · Two estimated lines
Split N into three nearly equal batches. Use CP2419E–F on the first batch for the odd block A. Its variance proof used only the partner occupation bound and remains valid with other pairings because each wedge contains orbital zero. On the second use the same median net construction with dimension L and C's absolute variance constant. For each block j the fitted rank-one matrix approximates γ x_j x_j* in operator norm to O(D/√N) outside probability O(exp(−cD)) for N≥C₀D, with positive absolute c,C₀. Choose its range line, arbitrary fixed unit line for zero fit. Compressing the error to the perpendicular complement shows the squared missed component is at most the operator error divided by b, even for a vanishing block. Let U have these two orthonormal columns in the retained space. Expected squared projection loss is O(D/(b√N)+exp(−cD)) using total norm ≤1.

## PA2420E · PROVED · Alignment from independent records
In the third batch independently sample ordered indices i,j uniformly with replacement from all K=D+L retained entries. Use their basis wedges on different rails, uniform z and the same coincidence filter. Then W=4K² z C e_i e_j* has expectation γxx* on the retained space. For any fixed unit vectors f,g,
    E|f*Wg|² ≤16K² Σ_ij |f_i|² |g_j|² =16K².
Conditional on the first batches this applies to each entry of U*WU. Average, Hermitianize and fit the nearest positive rank-at-most-one matrix in Frobenius norm. The expected Frobenius error to γ(U*x)(U*x)* is O(D/√N) by independence, contraction under Hermitianization and the triangle inequality. By RD2417C the fitted vector has squared orbit risk O(D/√N) for √γ U*x. Divide by the independent clipped pilot square root and lift by U. RD2417C adds O(1/(Mb²)) and multiplies the preceding risk by at most 2/b. Projection and truncation losses add by orthogonality for every common phase. The measurement settings never depend on U. Only data processing does. No division by a small block amplitude occurs.

## PA2420F · PROVED · Full profile
Taking D=floor((Nb²)^(1/(4s+2))) for large Nb², using zero for small budgets, yields upper order
    min(1,(Nb²)^(−s/(2s+1)) + 1/(Mb²)).
For s≥1/2 this is also a lower order by CP2419B–D, whose alternatives still occupy only odd slots. Thus allowing all pairing entries leaves this minimax order unchanged for the stated ordering and regularity. Below 1/2 the lower signal exponent remains 1/4. The result does not settle arbitrary permutations, adaptive controls, energy constraints, computational efficiency or the physical origin of pairing.

## PA2420G · NUMERICAL · Checks
[Exact enumeration](checks/control.py) checks wedge isotropy and fourth moments for deterministic complex test vectors. The analytic estimates above cover all dimensions.
