> **Correction 2027-01-01** · [Physical derivative audit](../phase-2791-priced-response/LAW.md). RETRACTED original control certificates in 2774E. Historical text below. Use the revised assumptions in PC2791B–C.

# A switched receiver with higher midpoint information
## Record check
[Screen](bibliography/), [2773](../phase-2773-coherence-price/LAW.md), [2772](../phase-2772-thermal-retention/LAW.md), [2770](../phase-2770-coupling-price/LAW.md). Reopen CO2773G with a separate information objective. Degree, iteration count, thermal grid and subdivision depth are post-design choices.

## FP2774A · CONDITIONAL · Access
Keep CO2773A–C including the 45000 target, 45000 reference and 10000 off trials, common bias, ideal herald and equal .8 attenuation. Compare a fixed switched two-register design with the full ideal thermal signal-plane algebra at the nominal midpoint. Assume the static temperature and the channel model of TR2772. No physical pulse calibration or global risk claim.

## FP2774B · PROVED · Objective on real planes
Choose two independent columns fixed by conjugate time reflection. In any real orthonormal basis of their span the midpoint covariance is real and the contrast is purely imaginary skew off diagonal by reflection. Thus the two circular combinations diagonalize the contrast for every temperature. Write ±d_L for its unattenuated eigenvalues. The block argument of CO2773B gives attainable and optimal plane information η²d_L²/p₁ with p₁ the common endpoint one-particle probability. This remains valid on the zero-contrast plane with information zero for p₁>0. At zero temperature write G for the raw Gram, A for the raw sea compression, W for the real overlap matrix with b₁,b₃ and M=η(A+WWᵀ/2). Then

    d_L²=det(W)²/det G,
    p₁=[tr(adj(G)M)−2 det M]/det G+η²d_L²/2.

Indeed congruence normalizes the skew form by the inverse square root determinant. The final summand restores the endpoint determinant correction. With one column fixed the squared numerator det(W)² is a squared linear functional of the other. The bracket is a quadratic form in that column and is positive off the fixed line: the sharp sea compression is strictly positive on finite window modes by Fourier analyticity, and attenuation bounds both midpoint eigenvalues below one. Hence maximize the quotient by solving against the linear functional on the complement (Cauchy–Schwarz in the quadratic metric). The rank-one Gram penalty in the [search](checks/search.py) removes the fixed-line kernel. No global convergence is required.

## FP2774C · PROVED · Moment reduction
Put e_n=(−i)^n P_n(y) with Legendre polynomials and y=2t−1. Use columns in the span of e_n+e_{n+2}, 0≤n<N, which vanish at both endpoints. Gram entries are δ_ij/(2i+1). For opposite parity the sea form is

    Re(i^(i−j+1)) / [π(i(i+1)−j(j+1))],

where the base of the power is the imaginary unit. For equal parity it is half the Gram. To see this, set Q_j(x)=PV ∫P_j(y)/(2(x−y)) dy over [−1,1]. Applying the Legendre differential operator −∂((1−x²)∂) in x or y to the Cauchy kernel gives identical expressions (first off the real axis, then take real boundary values). Integration by parts yields the Legendre equation for Q_j. Polynomial division shows Q_j=P_j log((1+x)/(1−x))/2 plus a polynomial. Thus (1−x²)Q_j' tends to P_j at each endpoint. Green's identity gives ∫P_i Q_j=(1−(−1)^(i+j))/(i(i+1)−j(j+1)) for distinct degrees. Parity kills the diagonal. This proves the formula with Paper 02's kernel sign. Rodrigues integration by parts gives the raw monomial moment k!/((k−n)!!(k+n+1)!!) for k≥n of equal parity and zero otherwise, before multiplication by the phase.

## FP2774D · NUMERICAL · Sharp certificate
[Exact control](checks/control.py) treats the selected rounded integer columns as the design. Each Gram minimum exceeds .999 by diagonal dominance. The [output](experiments/control.txt) includes an unsuccessful N=18 competitor. For N=32, d_L²>.139767 and p₁<.499454. For error accounting, the 2771 Taylor bound below 10⁻¹⁹ and column norms below 2 give overlap errors below 10⁻¹⁸. Coefficient one-norms below 20 and the 2769 π enclosure give sea entry errors below 10⁻³⁴. With raw entries below 2 in modulus, M errors are below 10⁻¹⁶ and determinant and trace numerator errors below 10⁻¹³ by expanding products. The Gram is exact with determinant above .998. The stated outward thresholds allow over 10⁻⁷ slack. The resulting sharp information is approximately .17910 versus .17812 for the ideal signal plane.

## FP2774E · PROVED · Physical envelope
The same replay expands the degree 33 columns in Bernstein form. Rodrigues gives the shifted degree n coefficients (−1)^(n+j) binom(n,j), followed by degree elevation via multiplication by (t+(1−t))^(33−n). Split four times at midpoints by repeated averaging. On each subinterval the value is in the convex hull of the coefficients and its derivative in the hull of 33 times successive differences scaled by the inverse interval length. The bounds on squared row norm and squared derivative after dividing by .999 are 8 and 5440. Orthonormalization followed by the circular change of basis therefore fits CP2770C with zero internal Hamiltonian, dimensionless coupling peak 5.7 and slew 241. These are sufficient envelopes, not measured device specifications.

## FP2774F · PROVED · Same warm interface
Use r,a,c of TR2772D. On the fixed competitor the contrast eigenvalue decreases by at most r and p₁ increases by at most c. On the moving oracle plane the contrast eigenvalue increases by at most r and p₁ decreases by at most c+4a by CO2773E. The verified nominal bounds d_L>.37385, d₀<.378 and p₁(signal)>.51337 give throughout θ≤1/85

    I_competitor ≥ .178847 > .178576 ≥ I_signal.

This follows from the outward rational grid at 85 and monotonicity of the error budgets. The same factor 22500 times the common acceptance rate applies to both under the calibrated local contract. Through 1/75 the enclosures overlap. That is not evidence of a crossover.

## FP2774G · OPEN · Size
The finite construction disproves signal-plane optimality for this continuous direction. The sharp relative gain is only about 0.55 percent. It is not the macroscopic gate, a multiparameter reconstruction gain, or an improvement over every two-plane. Next bound the global information ratio, including planes without reflection symmetry, before pursuing hardware refinements.
