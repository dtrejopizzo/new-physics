# A finite coherent correction and its line cost
## Record check
[Design](DESIGN.md), [screen](bibliography/), [metric](../phase-2146-cubic-residual/LAW.md), [full value](../phase-2147-spectral-width/LAW.md), [radial approximation](../phase-2145-radial-control/LAW.md), [charge operations](../phase-2113-charge-switch/LAW.md). Mesh and fourth-order composition selected during analysis.

## PK2148A · CONDITIONAL · Interface
Use CR2146A's weak experiment and order of limits. Assume storage of all n retained triples, the adjacent primitive model of LR2114A, ideal classical control, and the same ideal final X pointers and sphere rule. Price the added rotation only. The circuit depends on the specified scaled radius H. This does not implement the input aperture, bath preparation or the final continuous pointers.

## PK2148B · PROVED · Two-species target
Use CR2146G's normalized x,p, with t=w/(4a), B=1+2t−3t². In its real ordered metric the projection of R on U,V is

    −√a w (U+3t V)/(180 B).

This follows by multiplying by the two-by-two Gram in G. In the limiting word calculus i[f,X_i]=√w ∂_{p_i} f since X=√a x. Hence the desired control symbol is

    f=−√(aw)/(60 B) (x·p) [ |p|²−5 + 3t (|x|²−5) ].

Differentiate to obtain the Wick vectors above, including both linear subtractions. All polynomials denote symmetric ordering. For j=1,2 set y_j±=(x±j p)/√(1+j²), P(y)=|y|⁴−10|y|². Then the factor after the prefactor in f equals

    Σ_j λ_j [P(y_j+)−P(y_j−)],   λ₁=4t−1/3,   λ₂=25(1−3t)/24.

Indeed each difference is 8j/(1+j²)² times (x·p)(|x|²+j²|p|²−5(1+j²)). Each triple separately commutes in the limiting metric. Combining the four at amplitude level is essential: classical randomization among single triples only averages their sphere risks, each bounded by RC2145E at this order for fixed finite mixtures.

## PK2148C · PROVED · Finite mesh
Replace |y|² by q=Σ_i 2(1−cos(τ y_i))/τ² in P with τ=1/25. Discard constants. Each triple needs at most twelve cosines: three fundamentals, three doubles, and six pair sums and differences. Their absolute coefficient sum before weighting is bounded by (12/τ²)²+120/τ² by convolution. [Replay](checks/control.py) bounds the total after weighting.

Let E be the squared gradient bound in RC2145F for P/4. The correction Q=i[f,X]/3 changes in norm by at most

    √w/3 · √(aw)/(60B) · 8 (|λ₁|+|λ₂|) √E.

Indeed each triple has identity Gaussian covariance, its own gradient cost is classical by commutation, and differentiation with respect to p costs a factor at most one on its argument. The triangle bound alone would not guarantee quadratic gain loss if the approximation error paired with the unprojected residual. To check this, only its third Wick degree can pair with R or the target. In each triple the cubic projection of the radial mesh gradient is a combination of symmetric tensors. The mesh is invariant under signed permutations rather than all rotations. Average this pairing over simultaneous spatial rotations, which preserve R, U, V and the metric. The averaged cubic gradient in that triple is proportional to the Wick vector :y |y|²: by rotation symmetry (an equivariant homogeneous cubic vector is radial, and Wick centering fixes lower terms). The opposite signs in each ridge difference become equal signs after p differentiation. Thus the averaged pair of cubic gradients is in span(U,V), by expansion of :y_j+ |y_j+|²: + :y_j− |y_j−|²:. Consequently the residual pairing vanishes. CR2146F gives a fractional loss relative to the two-species value at most

    64 (|λ₁|+|λ₂|)² E / (90 B).

The sum of weights in absolute value is ≤1/3+25/24 in both designs. Using the outward bounds of SW2147F gives the fractions in G.

## PK2148D · PROVED · Replacing a collective cosine by local passes
At finite n write each harmonic as c cos Z with Z a normalized sum of local Hermitian charge-block matrices. Let W=exp(i Z) and C(W) apply W on branch one of a dual-rail bit. Conjugating the bit flip by C(W) and by C(W*) gives two Hermitian involutions whose average is bit flip times cos Z. Sum these terms with weights c/2. The bit starts in its positive flip eigenstate, so exact evolution for time H² implements the desired kick. All controlled W factor into site gates exactly.

For the at most 96 terms use a forward and reverse sweep with half times to form S(h). Compose S(αh) S((1−2α)h) S(αh), α=1/(2−2^(1/3)), h=H². Near zero the logarithm of the symmetric sweep is odd by inversion, with linear term the desired skew generator. The composition is symmetric and its cubic log coefficient vanishes by 2α³+(1−2α)³=0 (linear parts commute). Therefore the unitary error is O(H¹⁰), uniformly in n. Explicitly with A the absolute coefficient sum and b=(2|α|+|1−2α|)A, both power series tails from fifth order are bounded together by 2 exp(bh)(bh)^5/120 by multiplying exponential series. H²-scaled risk range is 4H², so this has no eighth-order effect. For nonasymptotic use the bound may be vacuous. The numerical A is a sufficient bound, not a required coupling.

## PK2148E · PROVED · Serial layout
Allocate seven rails per site (four auxiliary, three data) and one extra dual-rail bit. Read each total charge by CS2113C. All gates preserve site charge in logical coordinates and the final pointers commute with it, so forgetting these readings changes no ideal probabilities. Per site two four-rail rotations cost at most 20 adjacent orbital or onsite gates by LR2114C's elimination argument (six eliminations and four phases each), crossing and restoring four rails costs 24 swaps, and nine density phases suffice. Count 53 unitary primitives plus separate load and count operations.

After emptying the probe rails, pass the logical-one rail through the bank and return. Per site charge one or two requires at most six orbital or onsite gates for a diagonalizing rotation, six for its inverse, three controlled occupation phases by CS2113D, and fourteen rail swaps. During a crossing pair each required phase with its swap before crossing. On the return restore order, and undo the basis rotation on the restored contiguous triple. Fermionic swaps implement mode relabelings and the reverse cancels permutation signs. Singleton sectors use at most one branch phase. Hence each controlled pass including its return costs ≤29n. Each of 576 involution exponentials uses two passes and one bit rotation. With two bit basis changes the unitary count is bounded by

    M=53n + 576(58n+1) + 2.

There is one auxiliary electron per site and one bit electron. This serial upper bound allows empty rails, no parallel speedup, and classical feedforward of charge. The site-by-site charge measurements are separate from the unitary count.

## PK2148F · CONDITIONAL · Time and tolerance
Assume each counted gate admits a normalized Hermitian generator of norm one with angle ≤π (allow arbitrary adjacent orbital logarithms and reduce scalar phases modulo 2π). With angular rate cap Ω and slew cap S in radians per second and radians per second squared, respectively, ramp at S from zero and back with a plateau if needed. A sufficient duration per gate is 2√(π/S) for π≤Ω²/S, otherwise π/Ω+Ω/S. Reserve M such intervals plus loading, counting, switching and feedforward latency for the added serial stage. Memory must also cover accumulation and final readout. This prices amplitude and first derivative, not a hard spectral cutoff. The assumed generator and rate availability have no device validation.

If the summed half-diamond error of these gates and all other added operations including storage is ε, telescoping bounds the normalized risk change by 4H² ε. Keeping it below a fraction q of a nominal coefficient gain G H⁸ requires only ε≤q G H⁶/4 as a sufficient prescription. With equal allocation solely among M gates and otherwise perfect hardware this gives q G H⁶/(4M) per gate. This is an adversarial guarantee, not a necessary precision threshold or a finite-shot guarantee that the nominal gain exists.

## PK2148G · NUMERICAL · Checks
[Output](experiments/control.txt) uses rational radial moments, upward square roots and conservative intervals from RC2145G and SW2147F. At .90 and unit capture respectively the guaranteed retained fractions exceed .981575 and .979033 of the full asymptotic correction. The Fourier coefficient budgets are bounded by 116614 and 130900. At n=99600 the schedule allows 697202 rails and 3332716178 counted unitary primitives. This size is a resource example, not an evaluation of attained risk.

## PK2148H · OPEN · Decision
At fixed mesh the serial coherent protocol preserves the weak coefficient with finite overhead per retained site. Finite shot errors, realistic coherence times and the capture bandwidth frontier remain open. Seek a smaller protocol or a resource lower bound, and audit prior art independently.
