# CLOSED · Incomplete records reverse a continuous phase ordering

## Record check

[Design](DESIGN.md), [screen](bibliography/), [matched determinant proof](../phase-1238-matched-fisher-gap/FINAL-MEMO.md), [fringe integration](../phase-1237-pentagon-fisher-ceiling/FINAL-MEMO.md). Keep the independent equatorial probe, hidden matched two-electron convex Gaussian controls, cyclic target and fixed pentagon. Thin every occupied port independently with known common probability η of retention, retaining every record including empty ones. Compare uniform phase-averaged classical Fisher information per launch in inverse radians squared. First solve the perfect capture problem.

## LF1239A · PROVED · Stronger triple gap

Retain MF1238A notation. Since a is real decomposable, a and Ja are orthogonal of equal norm. Thus |⟨a,z⟩|²+|⟨a,Jz⟩|²≤||a||² by Bessel, giving A≤4/5 as before (in fact the same bound already follows from the row norm). We use a sharper estimate for the determinant sum via the orbit.

For K nonzero put L=K/||K||HS. Then Tr HL=√(1−r²). Write L=Q diag(w) Q with Σw=0. Expanding the four projections in the cyclic trace gives

    Tr L²=(3/5)Σw²=1,
    Tr L⁴=(1/5)Σw⁴+(2/25)(Σw²)².

Indeed only the two opposite double insertions of the constant projector survive among terms of order two or higher. For five real zero-sum entries, Σw⁴/(Σw²)²≥7/30. Minimize on the unit sphere of the zero-sum plane. The multiplier equation is a cubic without quadratic term. Two distinct values with multiplicities m and 5−m give ratios 13/20 or 7/30 by substitution. Three distinct roots sum to zero, so multiplicities 3,1,1 force the tripled root zero, and 2,2,1 force the singleton zero. These give 1/2 and 1/4. Hence Tr L⁴≥19/54.

Write the two largest eigenvalues on V as s/2±u and the others as −s/2±v. Then s≥Tr HL since the diagonal entries of P in this basis are in [0,1] and sum to two. Also s²+2(u²+v²)=1. Consequently

    Tr L⁴−1/4 = s²(1−s²)+(u²−v²)² ≤ 1−s² ≤ r².

Thus r²≥11/108, also true at K=0. MF1238A gives Σ|D|²≥2r². Pair disjoint edges jk and mn in the two orders, keeping l the unused vertex. The determinant moduli coincide by Hermiticity. The corresponding a forms are (q_k−q_j)∧q_l and (q_n−q_m)∧q_l. Both squared norms are 8/5. Their normalized forms have a common orbital q_l/||q_l|| with orthogonal partner orbitals. The sum of the two pair projectors is dominated on charge two by the common orbital occupation projector. By matching, A+A'≤(8/5)/2=4/5. For nonzero determinant the reciprocal sum is therefore at least 5. Zero determinants require no estimate. Summing the MF1238A deficits |D|²/(40A) in these pairs gives

    Δ = 1/2 − I_triple ≥ Σ|D|²/16 ≥ 11/864.

Convexity extends this to the full matched Gaussian hull. No preparation labels are observed.

## LF1239B · PROVED · Exact loss law and unique ideal crossover

For a background density ρ let B_ij be the mean squared skew entry on distinct rows in any pure decomposition. Then Σ_{i<j} B_ij=1 and 0≤B_ij≤3/10 since ||q_i∧q_j||²=3/5 and a normalized pair has probability at most 1/2. The cyclic target has all B_ij=1/10.

Zero and one clicks carry no phase because all port means are blind. A given pair alone has probability η²(1−η) times the ideal joint occupation, since the input has exactly three electrons. Same-side pairs are phase blind. For left i and right j the joint occupation is

    1/25 + B_ij/4 − Q_ij cos θ /20,

taking B_ii=0. Indeed the background pair contributes B_ij/4 by the two equal embeddings. The signal diagonal is 1/10 on each port and background diagonal 1/5, giving two direct terms. Antisymmetrizing the signal-background product subtracts twice the real part of the signal coherence exp(±iθ)/10 times the background coherence Q_ij/4. This uses only the background one-body matrix for the mixed term, with no Wick assumption.

Put g(b)=a−√(a²−1/10000), a=1/25+b/4. Integrating as in PF1237A gives the pair coefficient 1/5+2Σ_{i<j}g(B_ij), including five equal-index fringes. Thus the cyclic minus control information equals exactly

    η² [η Δ − (1−η) E],     E=2Σ_{i<j} [g(B_ij)−g(1/10)].

The strictly convex g (second derivative positive by differentiation) gives E≥0, with equality only at uniform B. Its endpoint chord gives E≤20[(2g(0)+g(3/10))/3−g(1/10)]<0.0044.

For strict reversal take the equal hidden Slater pair whose first plane consists of zero-sum vectors on the first three rows, with second plane its complement in V. The latter is spanned by the normalized last-two difference and the normalized contrast (2,2,2,−3,−3)/√30. Squaring the two-row minors and averaging gives B=1/6 on the first three edges, 3/10 on the last edge and 1/30 on six cross edges. Thus E>0.0016.

The exact ideal transition is η*=max E/(Δ+E) over matched controls. The maximum exists by compactness of the finite convex hull of the compact family of complementary pairs (finite-dimensional Carathéodory), continuity of integrated fringes and the positive denominator. Equivalently maximize over complementary pairs alone since mixing decreases E and increases Δ relative to their averages. For 0<η<η* some Gaussian control wins, at η* the best ties, and above it the cyclic target strictly wins. The bounds above and Δ≤1/2 imply 0.0087<η*<0.26. For the tighter lower endpoint, the post-design check evaluates the explicit control directly. Its first determinant has cyclic entries 1/√3 within the first three rows and zero elsewhere. The second has entries (c_j d_k−c_k d_j)/√60 for the contrast c above and d=(0,0,0,1,−1). In each mixed triple the two unnormalized minor coordinates therefore use inner-product weights 1/6 and 1/120 after mixing. Summing the PF1237A fringes with square roots rounded upward to multiples of 10⁻¹² gives information above 0.3158. Substituting this and the directed lower enclosure for E into the ratio gives the stated lower endpoint. The precise optimizer is OPEN. At zero all records are empty.

## LF1239C · PROVED · Finite positive-band examples

Use MF1238B with normalized sine to power eight in place of power four. The first seven derivatives vanish at the endpoints including order zero. The eighth derivative norm is bounded by (8π/T₀)⁸ by the finite Fourier expansion. At ΩT₀=200π the ten-channel total variation error is ≤10/25¹⁶. RMS angular frequency is ≤√(Ω²+(8π/T₀)²). Thinning contracts total variation. PF1237C therefore changes each information by less than 2·10⁻¹⁰. With the [rational checks](checks/loss.py) and [output](experiments/loss.txt), the cyclic advantage exceeds 0.0059 at η=0.8 and 0.00013 throughout η≥1/3 (the lower polynomial increases there). At η=1/500 the explicit control wins by more than 2·10⁻⁹. The ideal unique-root assertion is not extended to perturbed capture.

The first check run mixed integer division with rational input at zero and stopped before producing bounds. Explicit Fraction conversion fixes it. Square roots now use directed integer enclosures. No hardware feasibility, finite-sample significance, unknown-efficiency guarantee or priority is inferred. Next test attainable phase risk with a paid reference and a receiver-independent comparator.
