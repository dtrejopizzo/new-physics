# CLOSED · A fixed delay attains the pure-state aperture rate

## Record check

[601-1](../phase-601-moment-minimax/FINAL-MEMO.md) reopens for the minimal delay bank of [600](../phase-600-finite-rank-packet/FINAL-MEMO.md). [Search limits](bibliography/README.md). The fixed-rank extension, large constants and bin schedule follow design. The proof is asymptotic. No novelty inference.

## FDR1 · PROVED · Uniform continuation to a useful horizontal line

Use the MMR1 band [−1,1], aperture [−a,a] and anchored second moment ≤M². Fix k and restrict to rank exactly k with smallest nonzero eigenvalue ≥λ>0. Assume a nonempty class. For k=1 this costs no extra assumption. Take h≤π positive with kh<2a. Compare two class members K and K' with measured slices at 0,h,…,kh. Write K(t,s)=g(t)f(s), g a row of weighted orbitals and f its conjugate column on the real line. Extend each factor separately to complex arguments, so f(z)=g(conjugate z)*. Both have norm at most exp(|Im z|)/√π by Fourier Cauchy–Schwarz. Use primes for the second state.

For z complex let G(z) be the product of the two determinants of the k-by-k matrices K(z+ih,z+jh), K'(z+ih,z+jh), indices i,j=0,…,k−1 (here i is an integer index). These entire determinants are nonzero as functions by FRP1. There is a uniform c>0 with max on [−1,1] of |G| at least c. Indeed the class is trace-norm compact by MMR2 and the eigenvalue floor: ordered eigenvalues are continuous by the min-max bound and the rank cap is closed. Real kernel values are continuous uniformly in trace norm by bounded evaluation on the band. A zero minimum would force a product identically zero. This is where a collapsing rank is excluded.

For all sufficiently large R there is a subset of heights y in [0,R] of length at least R/2 on which

    |G(x+iy)| ≥ exp(−10DR) for every |x|≤R,    D=2^32 k.

Here and below the imaginary unit in x+iy has its usual meaning. To prove this, G is a Fourier integral of a finite complex measure supported in [−4k,4k] with mass in total variation bounded in terms of k: expand determinants and convolve the bounded-band L¹ Fourier densities of each pair of factors. Approximate by its degree d=ceil(DR) Taylor polynomial P at zero on |z|≤2R. The exponential series gives remainder ≤C_k exp(8kR)(8ekR/(d+1))^(d+1). Since 24k/D<exp(−12), this is ≤exp(−11d) eventually. At a maximizing real t₀, |P(t₀)|≥c/2.

For each polynomial root b compare |z−b|/|t₀−b|. Outside |b|≤4R the ratio is ≥1/3. Inside, it is at least |y−Im b|/(5R). The mean over heights of the positive part of the negative log of this latter bound is ≤log 5+2<4, by integrating −log|u| on [−1,1]. The same bound holds for the far roots. Summing and using Markov leaves at least half the heights with total log loss ≤8d uniformly in x. Factor P, then subtract the Taylor error. This proves the claim. The heights may depend on the unknown pair: they are used only to prove a modulus of continuity.

## FDR2 · PROVED · Stable propagation and return to real samples

Suppose the measured slice differences K(z,z−jh)−K'(z,z−jh) are bounded by ε=exp(−200DR) throughout |z|≤3R. Reverse slices follow by conjugate reflection and real translation at the arguments used below. For each good height take all points lh+iy with |lh|≤R. For consecutive k-point windows j write F_j for the matrix of columns f and B_j for the matrix of rows g, and likewise with primes. The full same-window and adjacent-window blocks B_j F_j and B_j F_{j+1} differ from their primed versions by at most kε in norm since index distances are ≤k.

All four factor norms are ≤exp(2R) eventually. All four inverse norms are ≤exp(12DR): the product of their absolute determinants is |G|, so each least singular value is at least exp(−10DR−2R(4k−1)) by bounding the other singular values. Set S_j=F'_j F_j⁻¹. Direct subtraction gives

    ‖B'_j S_j−B_j‖ ≤ kε exp(12DR),
    ‖B'_j S_{j+1}−B_j‖ ≤ kε exp(12DR).

Multiplication by the inverse of B'_j bounds each change of frame by 2kε exp(24DR). Summing at most 2R/h+1 increments, then using B'_j F'_l=B'_j S_l F_l, bounds **every** entry difference on the line by exp(−150DR) eventually. There is no product of conditioning factors over the lattice length.

For any two lattice indices consider the difference at these two points as an entire function of their common imaginary shift y. On the complex circle |y|=8R its magnitude is ≤2 exp(16R). Interpolate at m+1 good heights with m=ceil(20R) and spacing at least R/(4m), obtainable by equal mass quantiles of the closed good set of length ≥R/2. At zero the sum of absolute Lagrange weights is at most (8m)^m/m!≤24^m by ordering the nodes and bounding denominators by spacing powers times the two factorials. The contour remainder at zero is ≤2 exp(16R)7^(−m−1): integrate the function divided by the nodal polynomial and the contour variable, then multiply by the nodal polynomial at zero. If zero is a node the remainder vanishes. Thus real entry errors are ≤exp(−R) for large R.

The map taking a band function u to the sequence √h u(lh) is isometric by Parseval on [−π/h,π/h] after zero extension. The same identity for t u bounds the mass outside |lh|≤R by M²/R² for each state. The sampled density matrix entries are h times the kernel values. The central block difference has rank ≤2k so its trace norm is at most √(2k) times its Hilbert-Schmidt norm, at most √(2k) h(2R/h+1) exp(−R). Each omitted tail costs ≤2M/R in trace norm by MMR2. This proves trace distance O(1/R).

## FDR3 · PROVED · Paid data and minimax conclusion

Choose a fixed closed time interval of positive length strictly inside (−a+kh,a). Take n+1 equispaced nodes there with n=floor(log N/(32 log log N)). On independent copies use the FRP2 quadratures and the time diagonal. Estimate node densities from bins of half-width N^(−1/4) by dividing signed means by bin width. The fixed number of lag settings can be split evenly over nodes. All real slices have bounded derivatives by band support, so the bias is O(N^(−1/4)). Expected maximum sampling error is O_k(n N^(−1/4)) by the root sum of variances. As in MMR2 reserve a fixed fraction for the zero-delay complex reference in a fixed bin, normalizing to remove an unknown common phase. Its expected contribution is O(N^(−1/2)) by compactness. With probability 1−O(n N^(−1/8)) all corrected node errors are ≤N^(−1/8) by Markov. This assumes independent copies, known band, time origin, delay and loss response, with the same offset in both quadratures and all delays.

Choose a state within N^(−1/8) of the minimum maximum node discrepancy using a countable dense subset of the compact class. The true and fitted node predictions differ by ≤3N^(−1/8) on the good event. On |z|≤3R Lagrange amplification for each slice difference is ≤(C R)^n for a fixed C depending on the chosen interval, by the same spacing and factorial argument. A contour of radius n gives remainder at most 4 exp(2n)(8R/n)^(n+1) for R≥a and 3R<n/2, by the same nodal product estimate. Choose R=cn for fixed c>0 so small that 8c exp(2+201Dc)<1 and 3c<1/2. The remainder is then below half ε eventually. The noise term also is, since n log(CR)=(1/32+o(1)) log N and DR=o(log N). Apply FDR2 and charge distance at most one on the bad event.

For pure packets and M>π/2 this upper bound and MMR1 prove minimax expected trace distance

    Θ_{a,M,h}(log log N / log N)

with one fixed positive delay. For fixed mixed rank k with the eigenvalue floor we have proved the upper bound only. No uniformity as λ decreases is claimed. The finite [arithmetic checks](checks/line.py) and [receipt](experiments/line.txt) are consistency checks, not numerical validation of the asymptotic onset. At critical spacing π, the second Dirichlet mode has a time sample zero at the origin by oddness and rms π<4. Dividing along that real lattice would disconnect the two sides. This is why exact noiseless propagation on a generic lattice alone would not justify this rate.

## OPEN

Can one remove the nonzero eigenvalue floor for rank at most k without losing the rate? Does a fixed timing resolution, as opposed to a fixed delay, change the conclusion? This proof uses increasingly fine timing and a nonconstructive minimum-distance fit. It does not price a realizable detector.
