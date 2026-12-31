# CLOSED · Three phase paths with a finite delay cascade

## Record check

[283-1](../phase-283-packet-emission/FINAL-MEMO.md) reopens by trading path width for delay depth. Use [PIF2](../phase-274-packet-interface/FINAL-MEMO.md) and [search](bibliography/). Spectral factorization and lossless filter sections are treated as classical methods. Priority OPEN. The degree obstruction was added after the construction.

## TPR1 · PROVED · Collapse of path labels

Suppose a lossless forward network on a unit delay grid has polynomial amplitudes of degree ≤n for one input. Each outgoing path gets one of k independent phases before delayed adjoint recombination. Its return multiplier up to common delay is Σ p_j(z) exp(iθ_j), with z on the unit circle and p_j the summed squared moduli for label j. Exactly the same multiplier is realizable with k paths at the phase plane and at most n forward and n reverse delay sections.

Indeed the p_j are nonnegative Laurent polynomials of order ≤n summing to one. Factor each as |f_j|² with f_j polynomial of degree ≤n. For completeness, for actual positive order m, clearing negative powers gives a polynomial of degree 2m with nonzero constant. Hermitian symmetry pairs zeros by reciprocal conjugation. Unit-circle zeros have even multiplicity by nonnegativity along the circle. Take one from each pair including multiplicities and half of each boundary multiplicity. The squared modulus of the resulting polynomial has the same zeros after clearing powers, so differs by a positive constant fixed at any nonzero value. Constants and zero are immediate.

Stack the factors into a unit-norm column F(z)=Σ F_j z^j. If its degree is l>0 then F_l*F₀=0 by the highest Fourier coefficient. With P projection onto F_l, multiply by I−P+z⁻¹P. This removes the leading term without introducing a negative power. Iterate to a constant unit vector. Reversing gives a constant splitter and sections I−P+zP, each implemented by a basis rotation, delay on one mode and inverse rotation. The reverse network uses complementary delays in the adjoint sections, adding one common delay per section in the round trip.

This preserves the return multiplier, not the entire bath scattering matrix. EMR3 needs only the multiplier and CAR completion. If each label has nonzero weight somewhere, fewer than k phase paths cannot reproduce all independent phase coefficients in this single-traversal model by Fourier uniqueness.

## TPR2 · PROVED · Width and depth for three bands

Take angular half-width 180, centers jΔ for j=1,2,3 with Δ=1800 and dimensionless delay d=2π/(3Δ). Define the EMR2 majority distribution with 33 ternary digits mathematically. Its order is at most 66 since each digit uses powers 0,1,2. Per-digit error ≤(2/3)·.21² implies wrong weight ≤binom(33,17)[(2/3)·.21²]¹⁷<10⁻¹⁶ by the union bound. TPR1 implements the distribution on three paths with ≤132 delay sections total and common delay ≤66d<.078 in aperture units (even the sum of section durations is <.155). Only one path per phase is needed.

For this grid, any polynomial forward column with the same uniform error target must have degree at least 12. Take one label amplitude, bounded by 10⁻⁸ on both other arcs but exceeding .99 in modulus at its own center. If its degree were ≤11, interpolate at six equally spaced angular nodes including endpoints on each other arc. Each arc has half-angle π/15. Within an arc the chord between indices i,j is at least .08|i−j| by sin t≥t−t³/6 or concavity up to π/15. Between arcs it exceeds 1.4 since angular distance is at least 8π/15. Bounding numerator chords by two, the sum of absolute Lagrange weights is at most

    2 · 50⁵/5! · (10/7)⁶ < 5·10⁷.

Here the factorial comes from summing 1/[i!(5−i)!]. This gives center modulus below .5, impossible. This lower bound is specific to three output paths, this grid and the stated error on entire arcs.

## TPR3 · PROVED · Lower peak and slew certificates

Use EMR1's aperture, taper, δ and Gram construction with the revised bands. Use normalized spectral profile cos^m(πz/2) on |z|≤1 in band coordinates with m=16, zero outside. Derivatives through order m−1 vanish at the boundary. By the binomial Fourier expansion on this interval, orthogonality, and Plancherel, each packet tail outside |x|≤1/4 is bounded by

    (2π/180)^(2m) Σ_j binom(m,j)² (m−2j)^(2m) / binom(2m,m) < 10⁻¹⁵.

Thus the same total tail and gap g=9·10⁻⁸ as EMR1 apply. The untapered kernel column (including the constant Gram inverse) has norm below 14 by Fourier Cauchy. For |x|≥.247 the same Cauchy bound applied after m integrations by parts gives a norm below 14√(10⁻¹⁵)(.25/.247)^m <√g. This already controls the normalized coupling there.

For |x|<.247 and unit v, demodulate v*R by the middle carrier on the preceding length h=.003, wholly in the flat taper. Its order-n derivative is bounded by 14·1980^n by Fourier Cauchy. The degree-25 Taylor polynomial about x has uniform error E≤14(1980h)²⁶/26!. Its endpoint modulus is at most 26/√h times its interval L² norm: shifted orthonormal Legendre polynomials have squared endpoint values (2j+1)/h, so sum and apply Cauchy. Consequently

    |v*R(x)| ≤ 475 (||v*R||_{L²[x−h,x]} + √h E).

The error term 475√h E is below √g. Dividing by √(v*WW*v) as in PIF2 bounds the peak below 476. The same proof works in reversed time.

Finally ||R'||≤14(5580+4) almost everywhere. The PIF2 derivative bound gives dimensionless slew below 3.3·10⁸. Divide peak by √T and slew by T^(3/2) in physical units. The [check](checks/router.py) verifies the sufficient constants in the [receipt](experiments/router.txt). These compare upper bounds, not measured minimum requirements.

## TPR4 · CONDITIONAL · Retained risk

With ideal splitters and grid delays, the EMR2 band error and EMR1 tail premises hold unchanged, so EMR3's upper .000196091 and lower .000196799 rad² for the respective worst-nuisance integrated risks transfer directly at 100000 attempts. This is analytic existence. No rounded rotation list, fabrication tolerance or quantitative splitter-loss allowance is certified here.

## OPEN

Can a finite-precision cascade survive systematic splitting errors and path loss? Separate common loss from phase-dependent leakage before charging either to risk.
