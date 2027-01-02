# A uniform two-mode ceiling with a hidden clock origin
## Record check
[Design](DESIGN.md), [screen](bibliography/), [stationary train](../phase-2911-stationary-pairs/LAW.md), [independent input limitation](../phase-2914-retained-ports/LAW.md). Reopen 2914-7 by changing where the parameter resides. This is not tomography of a separately supplied spinor.

## PC2915A · CONDITIONAL · Experiment
Each fresh train has the four flat bands and uniform unobserved origin of SP2911A. In each cell vacuum has weight 1−p, otherwise use the two-dimensional density (I+xX+yY)/2 in the ordered pair basis 14,23. The same unknown disk is used throughout. The one-body covariance on the band union is (p/2)I everywhere on the disk. Outside take independent vacuum. Each attempt permits arbitrary passive selection of two orthonormal modes, followed by independent uniform pure loss η, then arbitrary measurement. No origin sensor, active preprocessing of the train or inter-attempt quantum storage. Settings may depend on classical history. Independent vacant ancillary modes before selection merely give a contraction of a two-plane compression in the bands, followed by a vacuum channel commuting with uniform loss. This follows by polar decomposition of the two projected columns and completing an orthonormal pair if rank deficient. It suffices to bound all in-band planes. A subspace chosen jointly across many trains is outside this interface.

## PC2915B · PROVED · Origin overlap
For an orthonormal pair f,g let S be the origin average of the sum of squared norms of their wedge projected onto each same-cell exterior square. Rescale the four frequency bands individually to unit width about zero. The cell amplitudes of f are samples at n+u of its four inverse Fourier components up to unit phases. Hence S≤∫||F(t)||²||G(t)||²dt, with F,G the vector transforms. By Cauchy and the triangle inequality in L² applied to the sum of component intensities, S≤4/(3√3)<.77. The scalar ingredient is ∫|inverse Fourier h|⁴≤4/(3√3) ||h||₂⁴ on width one.

For completeness take absolute values in ||h*h||₂². The resulting integral is 1/2 times surface measure integration of the four factors on the hyperplane z₁+z₂=z₃+z₄ by the coarea formula. On that three-space the coordinate functionals have length √3/2. Their unit directions u_i satisfy Σ (3/4)u_i u_iᵀ=I. For nonnegative integrable f_i the integral of Π f_i(u_i·z)^(3/4) is at most Π(∫f_i)^(3/4). To see this evolve each factor's base function by the one-dimensional heat kernel. Write c=3/4 and b_i for the logarithmic derivative at u_i·z. Differentiating the integral and subtracting the integrated Laplacian gives the product times Σ c b_i²−||Σ c b_i u_i||²≥0 by the frame identity. For bounded compact data of positive mass, at positive time the logarithmic derivatives grow at most linearly and the product decays Gaussianly, justifying integration. Rescaling z by √time at infinity gives the product of powered masses by the same identity and Gaussian domination. Fatou at zero and truncation give the claim. Take f_i(t)=|h(√3 t/2)|^(4/3). The resulting coefficient is (2/√3)³/2; Hölder on width one gives the stated bound. This is a reconstruction of a sharp Young inequality special case.

## PC2915C · PROVED · Pauli sector
Let A,B be the 14 and 23 coefficients of the same-cell projected wedge, of squared norm m. Then (|A|+|B|)²≤m: the Pluecker relation expresses AB up to signs as a sum of the two other complementary products, bounded in magnitude by half the sum of the remaining squares. Let d be the central double probability before loss and b the Euclidean norm of its gradient. Gauge invariance makes the two-mode output block diagonal in particle number. All one-body means are fixed with zero off-diagonal entry. Thus the one-particle block is scalar and the full family commutes.

Across distinct cells contractions factor at fixed origin. The two-body operator on different-cell pairs is (p/2)² times identity because local particle numbers are block diagonal and the single-cell covariance is scalar. On each same-cell sector the operator is just the pair density times p. Consequently d=p²(1−S)/4 plus p/2 times the averaged sum of |A|²+|B|². The double probability is affine on the disk, with b at most p times the averaged sum of |AB|. In particular

    b≤pS/4,    b≤d,    d+b≤pS/2+p²/4.

This uses no assumption that f,g come from the same temporal slot. Frequency and time mixing across the entire train are allowed.

## PC2915D · PROVED · Fisher trace
With d varying affinely, probabilities are η²d, twice the individual cell ηp/2−η²d, and 1−ηp+η²d. Thus the trace of the center Fisher matrix is

    η² b² [1/d + 2/(p/(2η)−d) + η²/(1−ηp+η²d)].

A zero central mass has zero slope and contributes zero. Arbitrary measurements randomize these diagonal records and cannot increase Fisher information by conditional score projection. Set s=.77, u=b/p and g=1/(2η)−s/2−p/4>0. Dividing by η²p gives an upper bound u+2u²/(g+u)+p u²/(1−ηp), increasing for 0≤u≤s/4. This prices information even in the empty and both single outcomes. For adaptive classical histories, conditional scores have zero mean and are orthogonal across attempts, so the bound adds. Known calibration and free knowledge of p,η are granted to the comparator.

## PC2915E · NUMERICAL · Envelope
At p=.04, η=.8 the bound is below .37 η²p, and at η=1 below .45 p by [rational replay](checks/control.py) and [output](experiments/control.txt). These are upper bounds, not an exact supremum. The .04 operating point was chosen after inspecting the analytic scaling.

## PC2915F · NO-GO · Marginal information
Any experiment whose per-attempt law depends only on the one-particle density has identical laws across the disk. Ordered coincidences at different times need not be such a marginal experiment. Access to both arms on the same copy is a different resource from marginal sampling.

## PC2915G · OPEN · Matched comparison
Can a finite window four-counter statistic beat even the lossless two-plane oracle after calibration? Price the additional counters explicitly. No claim about all multi-plane networks, unlimited sequential access to one train or an independently encoded single-electron phase.
