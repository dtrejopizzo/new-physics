# CLOSED · Coherent benchmark and the statistical price of a blind pilot

## Record check

[838](../phase-838-sea-trine-swap/FINAL-MEMO.md) gives the Fourier trine. [741](../phase-741-adaptive-information/FINAL-MEMO.md) handles a different adaptive comparison. [846](../phase-846-flag-decoupling/FINAL-MEMO.md) prices isolation. Here the benchmark knows the response and can access the original three-dimensional input before processing. [Priority limitations](bibliography/). This is an informational comparator, not equal hardware synthesis.

## DIC1 · PROVED · Sharp weighted Fisher bound

Write x=(Re z,Im z) for the [836](../phase-836-edge-grating/FINAL-MEMO.md) disk. Every one-copy POVM has law

    dP_x(y) = (1+s(y)·x) dP_0(y),    ||s||≤1,    E_0 s=0.

Indeed the center is full rank, so the two signed derivative measures are absolutely continuous there. Affinity and positivity on a countable dense subset of the disk give the representation and bound simultaneously. For every interior point the classical Fisher matrix F satisfies

    tr[(I−xxᵀ)F] = E_0 [(||s||²−(s·x)²)/(1+s·x)] ≤ 1.

The deficit equals E_0[(1−||s||²)/(1+s·x)], so equality at one interior point is equivalent to unit score length almost surely and implies equality everywhere. The three orthogonal modes of STS1 give probabilities (1+u_j·x)/3 with u_j the three unit roots as plane vectors. They attain equality. At the center F=I/2, maximizing the smaller eigenvalue and the determinant by the trace bound. The inequality alone is not a characterization of all feasible POVMs.

A fixed source channel, parameter-independent sea, pointer interaction, and subsequent readout pull back to a POVM on the three-dimensional input by the adjoint unital positive map. Equivalently for the filled sea, wedging one positive orbital with the same occupied sea preserves inner products by the Slater determinant, and limiting outcome probabilities remain affine and positive. Thus no such apparatus can outperform the class of all input-span POVMs on any decision problem. The same holds stagewise with classical feedback, known ancillary laws and fresh independent inputs, by matching conditional kernels. A quantum register correlated with previous unknown inputs is outside this reduction.

## DIC2 · PROVED · Finite and asymptotic disk risk

Let R_N be minimax expected squared Euclidean error on the closed disk for N fresh copies, classical adaptation and arbitrary biased reports. For k>0 and h=1/(k+2),

    (2−h)² / [N+(2k+3)² h] ≤ R_N ≤ 4/(sqrt(N)+1)².

For the upper bound take twice the sample mean of trine unit vectors. This is unbiased and has variance trace (4−||x||²)/N. Shrink by sqrt(N)/(sqrt(N)+1) and project to the disk. The squared bias cancels the radius term in the risk before projection.

For the lower bound use normalized prior density proportional to (1−||x||²)^k. Polar integration gives mean squared radius h. Write G=I−xxᵀ and S for the full transcript score. The score is a sum of conditionally centered terms, so DIC1 gives E||G S||²≤N by G²≤G and conditional orthogonality. The row divergence of G is −3x. The prior log derivative multiplied by G is −2kx. Integration by parts therefore gives

    E[(estimate−x)·(G S−(2k+3)x)] = E tr G = 2−h.

Indeed relative to the center transcript law the likelihood is a product of N affine factors for a fixed transcript, with bounded derivatives for finite N. Integrate row by row on concentric disks tending to radius one. The bounded projected estimator and vanishing prior remove the boundary term, and the weighted score is square integrable by the preceding bound. Cauchy–Schwarz with the zero score cross term gives the lower bound. Taking k=sqrt(N) proves N R_N→4. This does not require local unbiasedness.

## DIC3 · PROVED · A finite cost of calibration even with disclosed keys

Consider the specific [844](../phase-844-blind-disk-calibration/FINAL-MEMO.md) balanced pilot implemented by [845](../phase-845-qubit-disk-pilot/FINAL-MEMO.md) and exact FDC3 isolation. Only the coded disk and independent ancillas reach the receiver. Give it the classical p,q keys, ideal response knowledge and arbitrary one-copy POVMs after coding. Conditional on keys the new vector y represents q(1+pz)/2, with derivative an orthogonal map divided by two. Therefore

    tr F_input ≤ 1/[4(1−||y||²)]

by DIC1 applied at y. On the square |x_i|≤7/50, the radius is below 1/5 so ||y||≤3/5 and the trace is at most 25/64. This also holds with classical feedback.

Use independent coordinate prior densities cos²(πu/(2a))/a on [−a,a], a=7/50. Each integrates to one and has score variance π²/a² by differentiating. The previous integration by parts with identity weight gives expected error-score inner product two. Consequently for every coded strategy the worst risk is at least

    4 / (25N/64 + 2π²/a²).

At N=100000 this exceeds 0.000099, whereas the direct trine has worst risk below 0.000040. Thus even an oracle decoder of the particular balanced pilot pays a factor greater than 2.475 against a calibrated direct trine in minimax risk. This is not a comparison of two identically uncalibrated devices. It isolates information lost at the source. The proof fails if discarded memory correlated with the input is restored or the pilot is applied to only a subset of shots.

## DIC4 · PROVED · Remaining collective question

At the center D=diag(1/4,1/2,1/4), let T_i be the two density derivatives. The self-adjoint symmetric logarithmic derivatives solving (D L_i+L_i D)/2=T_i are L_i=(8/3)T_i by adjacent support. Their real Gram is (2/3)I: each row of L_i has one or two entries of magnitude 2/3 and the cross products are imaginary. The mean commutator vanishes since the two outer diagonal commutator terms cancel and the middle term is zero. For N copies the sums of single-site derivatives solve the product equation with Gram (2N/3)I by zero means. In each direction the derivative of any effect probability is the real part of the state pairing with that score and the effect. Cauchy–Schwarz using the effect square root bounds the classical information by the corresponding Gram value. The locally unbiased covariance trace is therefore at least 3/N by classical score covariance Cauchy–Schwarz for finite-variance estimators (the density is full rank). This is a lower bound only. It leaves room between 3/N and the single-copy locally unbiased 4/N achieved by the unshrunk trine.

## OPEN

Test an explicit coherent joint measurement on several injections with fermionic charge, memory and calibration priced. No unrestricted coherent advantage can be credited to a fixed independent sea on this prepared family. A genuine matched-hardware claim requires specifying which input measurements the competing apparatus can actually implement. All four program gates remain open.
