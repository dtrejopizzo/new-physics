# Parity readout by a reflected occupied frame
## Record check
[Design](DESIGN.md), [screen](bibliography/), [paths](../phase-2983-overlap-speed/LAW.md), [thermodynamic limit](../phase-2982-kinetic-pulse/LAW.md), [calibration](../phase-2980-positive-zero/LAW.md). Reopen 2983-7. Keep the same aperture mode and split its cost from the other occupied columns. The unrestricted optimization below is a benchmark, not assumed in the numerical experiment.

## PM2984A · CONDITIONAL · Readout
Use OS2983A on the periodic approximants. Let F_t be free one-particle propagation, U_t driven propagation, P the occupied projector and Q the unit spatial interval. Let p be a normalized principal eigenvector of PQP on P with eigenvalue λ, e=Qp/√λ the top local mode. Parity of e lifts the one-particle reflection R_e=I−2|e⟩⟨e|. It acts on p as I−2Q does and fixes every other occupied column orthogonal to p. Use terminal occupied basis p_j with p₁=p and initial basis F_τ* p_j. The fixed tag magnitude is the absolute determinant of the overlap matrix of columns R_e p_j and U_τ F_τ* p_j. All detector modes remain as in OS2983.

## PM2984B · PROVED · Unrestricted benchmark and deficit
For two finite occupied frames X,Y with singular values σ₁≥…≥σ_N of X*Y, the maximum over all unit modes e of |det(X*R_e Y)| is Π_{j<N}σ_j. Indeed the compression changes by rank at most one. Its (j+1)st singular value is ≤σ_j by intersecting the minimizing subspace in the singular min-max principle with the kernel of the perturbation. The largest is ≤1. Choose principal columns with diagonal overlaps σ_j. If σ_N<1, the normalized difference of the last two columns reflects one into the other and leaves the rest fixed. For σ_N=1 any occupied eigenaxis reflection suffices. The difference mode need not be local.
For any fixed tag, write the overlap matrix as M. Then
    |det M| ≥ 1−Σ_j (1−Re M_jj).
Indeed the product of singular values of a contraction is at least one minus their summed deficits, and their sum dominates Re Tr M by the singular decomposition. This lower estimate transfers through the tagged determinant limit. We do not transfer the unrestricted optimizer to a finite aperture.

## PM2984C · PROVED · All columns except the first
Put ψ_j(t)=F_t F_τ* p_j. Compare U_t F_τ* p_j with exp(−iaφ)ψ_j(t) and propagate the final test p_j backwards using exp(i(1−a)φ)ψ_j(t). Here a=a(t/τ) is OS2983A's accumulated area. The kinetic residual is the same differential expression as KP2982B applied to ψ_j. The square sum of residual norms over any subset of columns is bounded by a² C² forward and (1−a)² C² backward, using the Hilbert–Schmidt part alone of OS2983B since the free columns span P. The sum of absolute backward replacement errors is thus at most (τC)²(1/24−1/(4π²)) by Cauchy–Schwarz and OS2983C.
In the leading pairing, integration by parts now leaves, besides −a(1−a)(φ')²|ψ_j|², the current term
    iaφ' (conj(ψ_j)ψ_j'−conj(ψ_j')ψ_j)
under the unit phase. Pointwise the squared column amplitudes sum to w and the squared derivatives sum to at most (πw)²w. Integrating the absolute current terms and using ∫|φ'|=2θ and average a=1/2 costs at most 2πτw²θ. At impulse time the spectator real deficits sum to at most 2(Tr PQP−λ) since 1−cos φ≤2 on Q. Thus their total final deficit is at most
    2(w−λ) + τ[wJ₀(1/6−5/(8π²))+2πw²θ] + (τC)²(1/24−1/(4π²)).
In the continuum w−λ≤π²w³/36 by LP2978D. The finite-ring local kernels converge uniformly by midpoint sums, hence in operator norm. The isolated simple leading eigenvalue and eigenmode converge up to phase by the gap (project the approximate eigenvector onto the limiting orthogonal complement). The tag limit therefore follows from KP2982C.

## PM2984D · PROVED · The measured column
The comparison path ends at exp(−iφ)p. Its distance to R_e p is at most √(w(8h+ε²)) since |p|²≤w by the occupied kernel diagonal, the two edges total 2h and the plateau differs from the sharp sign by at most ε. The one-column Duhamel error is ≤τC/2. Thus its contribution to the determinant deficit is at most
    (√(w(8h+ε²))+τC/2)²/2
by normalization. Together with C this prices the parity insertion directly. The first column pays a squared vector distance, and the remaining columns pay integrated scalar errors.

## PM2984E · NUMERICAL · Matched two-line certificates
[Rational replay](checks/control.py), [output](experiments/control.txt). Same pulse widths, durations, controls and two independent lines as OS2983E. Replace only the proof of tag contrast in PZ2980E. Both real coordinates of complex gain are still estimated with 45000 reference and 55000 target attempts, with coverage above .95.

| Dimensionless duration | Local tag above | Prior radius bound | Current radius bound |
|---|---:|---:|---:|
| 2·10⁻¹² | .913 | .257 | .234 |
| 3·10⁻⁷ | .838 | .385 | .285 |
| 10⁻⁵ | .741 | .840 | .381 |

The three-counter threshold at tuned zeros follows from the same OS2983 winding and SZ2979D field count. The radius is a bound on the disk coordinate fit, not a measured error.

## PM2984F · NO-GO · Aperture restriction
The unrestricted benchmark can fail maximally under a local restriction. With one occupied column on each side, take orthogonal unit vectors both supported outside Q. Every local reflection leaves both fixed, giving zero overlap, while B gives one with a nonlocal mode. This counterexample is about general frames, not the particular driven sea. Thus quoting the unrestricted optimum alone cannot certify the receiver.

## PM2984G · PROVED · Exact local optimization at a zero
Post-design extension. Define the transition operator T on the aperture by ⟨e,Te⟩ equal to the matrix element of n_e between the free bra and driven ket, with their relative phase fixed as in KP2982C. On a ring it is QY adj(X*Y) X*Q by determinant expansion, with X free and Y driven. Its norm is ≤1 by the CAR bound on the polarized matrix element of a creation times an annihilation. At any exact continuum zero the ring determinant tends to zero. Every two-by-two minor of the transition form tends to zero: for N≥2 the product of the largest two singular values of adj(X*Y) equals |det(X*Y)| times the product of the largest N−2 singular values of X*Y, by the singular decomposition and continuity. Contraction by the frames and Q cannot increase this exterior-square norm. Fixed test entries converge by KP2982C and polarization. Consequently T has rank at most one (otherwise two images admit independent testing vectors). The lower bounds above exclude rank zero here.
Write T=c|u⟩⟨v| with local unit vectors and c>0. The free-to-driven overlap vanishes, so parity contrast is 2c|⟨e,u⟩⟨v,e⟩|. Its exact local maximum is
    c(1+|⟨u,v⟩|).
Indeed twice the product is bounded by the sum of the two squared projections, whose maximum is the top eigenvalue of the sum of their rank-one projectors, obtained by diagonalizing the two-vector Gram matrix. The normalized phase-aligned sum equalizes both magnitudes and attains the bound, also for orthogonal vectors. These are structural formulas, not numerical knowledge of u,v. OPEN: determine the price of learning the optimizing mode and sensitivity to detuning.
