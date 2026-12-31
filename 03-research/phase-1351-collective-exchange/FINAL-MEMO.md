# CLOSED · Three is the first sufficient common diagonal block

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Estimate x=|σ₀₂|²+|σ₂₄|² in [1/256,9/1024] for the [EA1349](../phase-1349-exchange-audit/FINAL-MEMO.md) family with diagonal 1/3 and σ₀₄=1/32. Use at most 200000 fresh reference electrons in distinct input rails. Each block of b independent copies receives the same secret diagonal rotation, independent across blocks, with seed unavailable. Independent uniform phases per level suffice. For b=2 the cube-root scheme of EA1349 gives exactly the same channel. The upper bounds below hold even for arbitrary common diagonal rotations, including cube roots at larger b. Radii and widths for numerical examples selected after deriving the tail bound. No source of additional unknown copies or calibration data.

## CX1351A · PROVED · What must change

With the [ER1350A–B](../phase-1350-exchange-resolution/FINAL-MEMO.md) independent pair channel, even a joint measurement on all output pairs cannot attain a strict uniform improvement over midpoint radius d=5/2048 at 99 percent unconditional coverage. The equal-prior endpoint error is at least 0.010240 (a certified lower bound, not an exact optimum). For independent single-copy diagonal twirls only the fixed diagonal remains. This comparison concerns uniform block widths one and two. It does not cover the physically different twirl by a single oscillator angle, which can preserve more matrix elements than independent phases at each energy.

Even if larger blocks are available, first reading only disjoint pairs by the old level-resolved exchange measurement gives the same product experiment for those records. Conditional on each common diagonal rotation the pair output laws are unchanged and factor. Thus neither arbitrary downstream processing of those records nor receiving the old independently twirled pairs can yield the result below.

## CX1351B · PROVED · Coherent sum and noise

On two orbital labels let H swap the two labels with amplitude 1/2 when their difference has absolute value two, and annihilate all other basis vectors. This bounded Hermitian operator has norm 1/2. The standard one-electron-per-rail CAR embedding of [SH1348](../phase-1348-shared-history/FINAL-MEMO.md) identifies these tensor factors isometrically by ordered creation. For b copies, each independently surviving with known probability η>0, flags observed before measurement, take the spectral measure of the single observable

A = Σ_{i<j surviving} H_ij / (C η²),    C=b(b−1)/2.

Missing pairs contribute zero, including blocks with fewer than two survivors. This is not a prescription for measuring all overlapping swaps simultaneously. The operators generally fail to commute. The sum commutes with every common diagonal rotation and preserves each multiset of orbital labels. Thus the block law is independent of the secret phases. Assume independent erasures uncorrelated with the orbital state, and ideal access to this spectral measurement.

For the lossless single term, E H=x and E H²=1/9 by the two informative unordered pairs. To compute the overlapping term let K=Tr₂[H(I⊗σ)]. Its matrix is σ/2 on gap-two entries and zero elsewhere. Tracing the two private factors gives E H₁₂H₁₃=tr(σK²), real, also for the reversed product. The trace is x/6 plus a cross term of magnitude at most |σ₀₄| |σ₀₂ σ₂₄|/2 ≤ x/128. Thus it is bounded above by J=(9/1024)(2/3+1/32)/4. Disjoint products have expectation x². Survival multiplies the same-edge, overlapping and disjoint products by η²,η³,η⁴ respectively. Counting 2(b−2) ordered neighbors per edge and dropping negative covariance terms gives

E A=x,   Var A ≤ V=(1/(9η²)+2(b−2)J/η)/C,   |A−x|≤M=1/(2η²)+9/1024.

The final inequality is in observed outcomes. With N=floor(200000/b) independent blocks and sample mean Y, either one-sided deviation of size t has probability bounded by exp(−Nt²/(2(V+Mt/3))) by the centered exponential series argument of EA1349B with M in place of two.

## CX1351C · PROVED · Finite resolution certificates

For b=3, η=1 take t=0.00237. Write m for the interval midpoint and δ=(d−t)/2. Report m+δ if Y≥m and m−δ otherwise. For x within distance t of m either answer is within d−δ. Farther out only the wrong side can fail and requires a one-sided deviation at least t. The [rational certificate](checks/local.py) proves that probability is less than 0.01, by lower-bounding the exponential with its positive Taylor sum. The resulting uniform radius (d+t)/2=30793/12800000 is strictly smaller than d. This is a small improvement using a two-valued decision on a continuous target.

At width three an explicit analyzer in the orbital tensor basis is available. First resolve the multiset without learning the order. If no exchange is possible the outcome is zero. With two identical labels and a third differing by two, the three permutations form a triangle under allowed swaps. With three distinct labels the two allowed label transpositions generate all six permutations in a connected degree-two graph, a six-cycle. On each graph the unnormalized sum is half the adjacency matrix. A Fourier transform on the cyclic vertex order gives eigenvalues cos(2πj/s) for cycle length s, by the two neighboring shifts. Divide by three. This specifies a projective measurement, not a passive splitter implementation.

For widths four and eight report Y projected into the interval. Both tails are charged. The [exact checks](experiments/local.txt) verify the following unconditional 99 percent radii using only rational arithmetic.

| Width | Particle survival | Blocks | Radius for x |
|---|---|---|---|
| 3 | 1 | 66666 | 0.002405703125 |
| 4 | 1 | 50000 | 0.00210 |
| 8 | 4/5 | 25000 | 0.00198 |

The first row uses 199998 particles. The others use 200000. Survival here is per electron, unlike the pair survival in ER1350C. The width-eight radius is about 19 percent below midpoint radius. This compares guaranteed radii with a deterministic baseline, not optimal risk ratios. For purity multiply radii by two. All rows spend essentially the entire budget on reference measurements.

## CX1351D · NO-GO · Independent dephasing within the block

If instead every rail undergoes its own independent full diagonal twirl before access, the block state is the tensor power of I/3 for every admissible x. No block width recovers the target. If separate twirls are shared only within original pairs, CX1351A applies even after regrouping. The positive result consumes common phase exposure and coherent processing before irreversible pair readout.

## OPEN

Can a finite-bandwidth fermionic network implement the required spectral readout with a certified tolerance, or can a simpler statistic attain comparable performance? The positive-energy embedding does not implement a nondestructive multiset projection. The resource comparison does not certify a device, priority, or closure of any grand gate.
