# CLOSED · One static measurement on translated electron bands

## Record check

[408-1](../phase-408-curved-records/FINAL-MEMO.md) reopens by resolving ports. [Search](bibliography/). Priority OPEN. The input is the full density-matrix family on n≥2 translated positive-energy packets of CRV2. Fresh copies are permitted. A single setting is used on every copy. The bounds are for excitation-selective detection with calibrated band shapes, port amplitudes, clock and relative phases. No extra coherent probe, shot selection oracle or sharp energy measurement is assumed.

## PBT1 · PROVED · A passive isometry with a state-independent acceptance rate

Use zero-based labels. On energy band j the column of transmission amplitudes to n ports is

    h_lj = b for l<j,   a_j for l=j,   0 for l>j,
    b²=1/(2n),    a_j=sqrt(1−j b²).

Every column has norm one. At a given energy only one column is specified, so complete it to an n-port unitary there with the other inputs vacuum. Choose constant completions on each band and identity elsewhere. Multiplication by this measurable unitary is unitary on the continuum and commutes with energy. This is a static number-preserving scattering model. Exact step filters are idealizations with no causal finite response proved.

Measure the CRV2 time POVM at each port on the same aperture T=2πℏ/Δ. With u=t/T, q=sinc²(πu/2)/2, v_j=exp(2πiju), the click density is q P_l, where

    P_l(u)=v* diag(h_l) ρ diag(h_l) v.

Include an unknown common independent efficiency η in (0,1]. Retain each click privately with probability c/q(u), c=2/5, valid by CRV3. Otherwise report null, also used for missed or outside clicks. For port l divide the unit interval into L_l=2(n−l)−1 equal cells with centers u_lj=−1/2+(j+1/2)/L_l. The resulting effects are the integrals of ηc diag(h_l) vv* diag(h_l) over the cells. Summing kills all nonzero integer harmonics and gives ηc I by column normalization. Thus null has effect (1−ηc)I. There are n² accepted letters and one null. This is one POVM with compatible classical outputs. It does not assert joint sharp values or compatibility with the unmodified CRV2 measurement. Implementation of thinning uses the time before binning, so output alphabet size is not detector resolution.

## PBT2 · PROVED · Inverse, minimality and phase ambiguity

Let p_lj be the joint letter probabilities conditional on acceptance, equal to the integrals of P_l. For k=0,...,n−l−1,

    y_lk = Σ_j p_lj exp(−2πik u_lj) / sinc(πk/L_l)
         = Σ_{i=l}^{n−1−k} h_li h_l,i+k ρ_i,i+k .

Indeed integrating each exponential over a bin multiplies by its sinc and width, and the distinct frequencies from −(n−l−1) through n−l−1 have different residues modulo L_l. The denominator is at least 2/π by concavity of sine. At each k the system in x_i=ρ_i,i+k is upper triangular with diagonal a_l² for k=0 or a_l b otherwise, and every entry above the diagonal b². Solve by backward substitution and take conjugates below the diagonal. This identifies the whole density matrix, including mixtures. The accepted fraction identifies η separately.

For all static splitters constant on each band using only port and time with a common null, a diagonal input yields at most one intensity per port multiplying the known envelope. With fewer than n ports the map on the open positive cone of unnormalized populations ηρ has a kernel, so two interior inputs with possibly different efficiencies coincide. For lossless routing with all ports observed the intensities sum to one at known unit efficiency, giving the same port lower bound on the simplex. The latter argument does not cover an unobserved dump port at known efficiency. For any fixed finite POVM with common click loss and one null, unconditional probabilities are affine in ηρ. Its positive definite trace-below-one domain has real dimension n². Hence fewer than n²+1 total letters cannot identify both unknowns. Both lower bounds are attained here within the indicated classes.

An unknown common diagonal unitary before the splitter can instead be absorbed into ρ by conjugation. For example a π sign on the second packet exchanges the orthogonal balanced plus and minus states of the first two bands. No data from this apparatus alone can resolve that ambiguity. The efficiency cancellation does not calibrate a phase standard.

## PBT3 · PROVED · Unconditional finite-shot cost

Let H_k denote the triangular coefficient matrix. For a complex vector x,

    Re x*H_k x = Σ_l (diag_l−b²/2)|x_l|² + (b²/2)|Σ_l x_l|².

The smallest diagonal is at least sqrt(n+1)/(2n), since a_l≥b and a_l b≥sqrt(n+1)/(2n). Subtracting b²/2 leaves at least 1/(3 sqrt n) by Cauchy applied to (sqrt n,1) and (2/3,1/2). Thus every inverse norm is at most 3 sqrt n.

For N shots let K be the accepted number, binomial with p=cη. At K>0 use conditional frequencies in PBT2 then project the Hermitian reconstruction in Hilbert–Schmidt norm onto positive trace-one matrices. Projection cannot increase squared error. Each complex harmonic estimate before inversion has variance at most (π²/4) p_l/K with p_l the conditional port probability, by the second moment of a single letter. Summing variances and counting both triangular halves gives conditional expected squared Hilbert–Schmidt error at most

    A_n/K,   A_n=9n(π²/4)(2n−1),

since Σ L_l p_l≤2n−1. No independence of harmonics is required. At K=0 report I/n, costing at most one. Set t=1/[(N+1)p], w=t/[(N+2)p]. The unconditional bound is

    A_n(t+3w)+2w.

Indeed 1/k≤1/(k+1)+3/[(k+1)(k+2)] for k≥1 and the zero indicator is bounded by 2/[(k+1)(k+2)]. The binomial expectations of the two reciprocal products are at most t,w by shifting the count by one and two in the binomial expansion. The estimate K/(Nc) for η is unbiased with variance p(1−p)/(Nc²), and uses the same shots. At N=100000 and η=.8 the [receipt](experiments/bands.txt) gives upper bounds .004168 for two bands and .010419 for three. These are squared matrix errors, not success probabilities.

## PBT4 · PROVED · Independent-copy benchmark

Even granting arbitrary conditional POVMs per fresh n-level input with classical feedback, worst squared Hilbert–Schmidt risk is at least

    D² / [2N n(n−1) + 4π² n² D²],    D=n²−1.

Use Hilbert–Schmidt orthonormal traceless Hermitian coordinates around I/n and independent prior densities cos²(πx/(2a))/a on [−a,a] with a=1/(2n sqrt D). The perturbation norm is at most 1/(2n), so the state dominates I/(2n). For a conditional effect density E relative to the POVM trace measure, Tr E=1, and the sum of squared coordinate derivatives of its probability density is Tr E²−1/n≤1−1/n. Dividing by probability at least 1/(2n) and integrating over trace mass n bounds the Fisher trace by 2n(n−1). Finite-dimensional effect densities exist by taking entrywise Radon–Nikodym derivatives, with positivity on a countable dense set. Conditional scores add in second moment by their zero conditional means. One may use the maximally mixed record law as dominating measure at every step, so bounded conditional likelihoods and derivatives justify differentiation for fixed finite N.

Prior score trace is Dπ²/a² by direct integration. Integration by parts with zero boundary density gives expected inner product of estimation error with joint score equal to D. Cauchy gives the bound, with projection allowing bounded reports. This proves matching order n²/N for N at least of order n⁴ and fixed positive efficiency. It is not a collective or low-rank lower bound, nor an optimal constant claim.

## OPEN

Test causal realizability of the splitter and time acceptance. In particular a nonzero uniform phase or passband tolerance must keep the inverted record stable at finite cost. The single-excitation aperture is not yet a detector above an interacting sea. This result does not meet the macroscopic comparison gate.
