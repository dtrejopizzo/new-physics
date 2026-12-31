# CLOSED · A fixed-response aperture loader

## Record check

[085 CACT1](../phase-085-capture-action/) gives the passive port and [005 DR1](../phase-005-detector-response/CAPTURE.md) inverts a fixed pair of rows. Here the rank grows and the rows must support [925](../phase-925-local-charge-compiler/) source tomography. [Search](bibliography/), [interpolation check](checks/cells.py), [receipt](experiments/cells.txt). The spectral envelope is for the full incident field. A separate estimate below concerns the source band.

## SALX1 · PROVED · Sharp efficiency orders on the aperture

Use dimensionless time I=[−a,a] of [919](../phase-919-many-electron-aperture-rate/) and the passive line of 085. Register initially empty, zero internal Hamiltonian during capture, one input, arbitrary finite register size. Write b for the coupling column. With r=1 impose u=b; with r=2 impose u=b+τ b' for a fixed τ>0, initially b=0. In either case bound the Euclidean norms of u and its weak derivative by fixed positive U,S. Let C map the L²(I) input to terminal register amplitudes, and s_m be its mth singular value in decreasing order (zero if absent). Then

    sup s_m(C)² = Θ(m^(−2r−1)).

For r=2 the stable convolution gives ||b||≤U, ||b'||≤2U/τ, ||b''||≤(S+2U/τ)/τ. For either r the terminal propagator V(t) from t to a is contractive by dissipation, V'=Vbb*/2. The kernel F(t)=V(t)b(t) thus has bounded derivatives through r independently of register dimension by the product rule. On l equal intervals approximate it by the degree r−1 left Taylor polynomial. The squared Hilbert-Schmidt error is ≤2a sup||F^(r)||² (2a/l)^(2r)/(r!)² and rank ≤rl. For the first m right singular vectors, at least m−rl orthogonal unit combinations lie in the approximant kernel, each with true image norm ≥s_m. Take l=floor(m/(2r)) for large m.

For attainment let h=2a/m, centers t_j=−a+(j+1/2)h for j=0,...,m−1. Choose a real nonnegative nonzero smooth bump ψ compactly supported inside (−1/2,1/2) with L² norm one. In each cell use one site, with desired row f_j(t)=κ h^r ψ((t−t_j)/h). Set

    b_j(t)=f_j(t)/√(1−∫_t^a f_j(s)² ds).

The rows are disjoint and the register decay diagonal. The scalar terminal propagator is exactly the denominator by differentiation and terminal value. Each probability is κ² h^(2r+1). For h≤1 choose κ small enough to keep the denominator ≥1/√2. In cell coordinates its reciprocal is (1−κ² h^(2r+1)∫_x^(1/2) ψ²)^(−1/2), uniformly bounded with its first two derivatives. Thus ||b^(l)||≤Cκ h^(r−l) through l=r. Decrease κ once to meet both caps. Commands vanish smoothly between cells and the pole resets exactly using signed control. This is one serial port, not m simultaneous inputs.

## SALX2 · PROVED · Source-band singular scale

Let R be the Fourier restriction from [−1,1] to I as in 919, with a fixed positive carrier removed. Then for both command classes

    log sup s_m(CR)² = −2m log m + O(m).

Indeed C is a contraction by energy balance. Taylor truncation of the Fourier kernel through degree m−2 has rank ≤m−1 and Hilbert-Schmidt error ≤√(2a/π) a^(m−1)/(m−1)!, proving the upper estimate by testing a kernel vector in the leading m-dimensional subspace.

For the cell design, (CR)* applied to a coefficient vector v equals

    κ h^(r+1) Φ(hω) Σ_j v_j exp(i t_j ω) / √(2π),
    Φ(z)=∫ψ(x) exp(ixz) dx.

Φ is bounded away from zero on |z|≤2h for large m by continuity and Φ(0)>0. For ||v||₂=1 let μ_l=Σ_j v_j t_j^l. Some l<m has |μ_l|≥exp(−C_a m). Indeed the jth Lagrange polynomial at the centers has coefficient sum ≤(1+a)^(m−1)/(h^(m−1) j!(m−1−j)!)≤exp(C_a m), using the binomial bound and factorial estimate. Pairing coefficients against the moments recovers v_j. For the exponential sum Taylor polynomial through 2m, a coefficient thus has modulus ≥exp(−C'_a m)/m!. The polynomial L² norm on [−1,1] is at least that coefficient times exp(−C m) by expansion in the orthonormal Legendre basis and the coefficient bound in 919 MEAR2. The remainder is ≤√2 √m a^(2m+1)/(2m+1)! in L², negligible relative to this lower bound. This proves the claim by the least singular value of the adjoint into the band. The two spectral results refer to different domains. Neither number is itself a tomography risk.

## SALX3 · PROVED · Synthesis without an ideal mode-transfer assumption

For each desired B>0 and d large, choose m=ceil(Hd) with a sufficiently large constant H. For each sine s_j of 919, j≤d, seek a vector v with ||(CR)*v−s_j||₂≤exp(−Bd) and ||v||₂≤exp(C_B d log(d+1)). Put

    G(z)=√(2π) s_j(z)/(κ h^(r+1) Φ(hz)).

On |z|≤2 it is analytic and bounded by C h^(−r−1) exp(πd) for large d. A direct degree m Taylor fit to G can have excessive factorial cost in the remainder. Instead prescribe μ_l=i^(−l) l! [z^l]G for 0≤l≤floor(m/2), and zero for all remaining l<m. Solve the Vandermonde equations by the Lagrange bound in SALX2. Then

    ||v||₂ ≤ exp(C_a m+πd) C h^(−r−1) floor(m/2)!,

enlarging constants. On the band the discarded G series is bounded by C h^(−r−1) exp(πd) 2^(−floor(m/2)) by Cauchy. The exponential-sum remainder is at most √m ||v||₂ a^m/m!. Multiplying both errors by the common prefactor gives the desired estimate by choosing H large and then d large. This argument does not require resolving a band singular value to relative precision by measurement.

Use these vectors in place of the aperture tests of 920. With vacuum outside the source band and empty registers, a normally ordered product of terminal fields has expectation given by substituting (CR)*v in every slot: all terms involving complementary vacuum fields vanish. This applies to unbalanced even products as well. The CAR telescoping estimate, inverse norm budget and charge differences of [923](../phase-923-charge-block-calibration/) therefore survive. The [924](../phase-924-harmonic-charge-paths/) and 925 register operations now use m=O(d) captured modes per copy, changing constants in exp(C d² log(d+1)) and O(d³) only. For sufficiently small c in d=floor(c√(log N/log log N)), the O(1/d) upper risk and O(d) charge width follow with fixed U,S,τ. Capture adds 2a per copy in the scaled clock for serial independent exposures. The construction assumes known exact transfer, synchronized preparation, ideal storage, and no uncontrolled drift or occupied background.

## SALX4 · PROVED · Calibration sensitivity of the constructed inverse

If the actual passive vacuum transfer differs in operator norm by δ, each substituted vector changes by ≤δ exp(C_B d log(d+1)). Choosing δ≤exp(−C' d log(d+1)) for sufficiently large C' keeps the synthesis error exponentially small in d. This is sufficient, not a lower bound. For example, a uniform coupling error ε≤1 gives transfer error O_(a,U)(ε): integrate the difference of the two propagators by variation of constants between contractions, bounding generator difference by (2U+1)ε/2, then integrate the row error in L². For a pole with identical initial data the same command error bounds coupling error by convolution. No calibration copies have yet been charged. A finite slew bound does not enforce a hard Fourier cutoff. Next replace exact transfer knowledge by a calibrated nuisance model or exhibit a nonidentifiability obstruction.
