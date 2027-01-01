# What is the price of early disclosure?
## Record check
[Design](DESIGN.md), [priority screen](bibliography/), [source](../phase-2246-shared-bath-axis/LAW.md), [adaptive converse](../phase-2249-signed-risk/LAW.md), [pilot lemmas](../phase-2252-finite-chiral-risk/LAW.md). Numerical settings and sign test selected after design.

## NM2254A · CONDITIONAL · Access
Use SR2249A with exact triples, survival q=.85 and stable quadratures. Before interval j is disclosed, apply an arbitrary one-qubit instrument to the bath tag with free classical output. Pass its qubit through fixed unital noise with Bloch matrix D. After disclosure measure that qubit, then analyze the surviving signal individually. No joint signal-tag gate or cross-copy quantum storage. For local design assume calibrated unit axes a and local phase lock. For any induced tag effect E, the signal's signed radius is v tr(E a·σ)/tr E by SR2249B. Perpendicular parity achieves squared radius as phase Fisher information. Since E occurs with probability tr E/2, the fraction of qv² retained conditional on the interval is exactly the readout Fisher information at t=0 for synthetic input (I+t a·σ)/2. This auxiliary parameter is only a calculus device.

## NM2254B · PROVED · Branch metric
Refine each operation to single Kraus labels. For general records take the finite Choi matrix density against its trace measure and use columns of its positive square root. Forgetting refinement cannot increase Fisher information by conditional Jensen. Write K*K=w(I+r·σ), s=|r|², with w the central probability density, and extend the polar isometry to a unitary with rotation R. Branch score is r·a. Before rotation the normalized state has center r and derivative Ba with C=I−rrᵀ and B=√(1−s)√C. Indeed in the eigenbasis the diagonal contrast transforms as (√s+t a_parallel)/(1+t√s a_parallel), while transverse components acquire √(1−s)/(1+t√s a_parallel).
For s<1 put L=DR. At center z=Lr and tangent u=LBa the symmetric logarithmic derivative is y·σ−(z·y)I with y=(I−zzᵀ)⁻¹u by the Pauli anticommutator. Effectwise Hilbert-Schmidt Schwarz on the real trace of effect times derivative operator times state bounds information by its mean square u·y, attained by spectral readout after disclosure. Conditional scores center to zero. Thus the branch contributes w times
    H=rrᵀ+(1−s)F,   F=√C Lᵀ(I−LrrᵀLᵀ)⁻¹L√C.
At s=1 the prepared state is constant and only rrᵀ remains.

## NM2254C · PROVED · Dominance
For invertible L and A=LᵀL,
    F⁻¹=I+C^(-1/2)(A⁻¹−I)C^(-1/2).
The added matrix has the spectrum of √(A⁻¹−I) C⁻¹ √(A⁻¹−I) by swapping square factors in Z*Z and ZZ*. This dominates A⁻¹−I since C≤I. Eigenvalue monotonicity and inversion give λ_i(F)≤λ_i(A) in descending order. Approximate zero singular values by positive ones ≤1 for continuity at fixed s<1. Align the eigenvectors of DᵀD to those of F by a pre-rotation, adjusting a sign for determinant one. Thus H is dominated simultaneously in all directions by tossing a coin of probability s for a sharp classical measurement along r and otherwise storing a rotated intact qubit. Ignore zero-weight terms. Average using w independently of input. Compactness of the convex hull also permits finite mixtures.

## NM2254D · PROVED · Sharp worst direction
Let G range over the convex hull of aaᵀ for a compact nonempty set of disclosed axes. With descending d_i=λ_i(DᵀD), optimal worst fraction is
    min_G max{λ₁(G), Σ d_i λ_i(G)}.
Indeed bilinear minimax applies to the compact convex hull of sharp projectors and rotations of DᵀD against G. The classical support is Rayleigh's maximum and the rotation support follows from rearrangement since squared orthogonal entries are doubly stochastic and alignment attains equality. Branch choices are recorded. Equality requires and suffices that an achievable optimized metric cover every axis at this value or higher, hence average exactly this value against a minimizing G. This is local scalar information after disclosure.

## NM2254E · PROVED · Noise controls
Write γ for the classical value. Depolarization D=λI gives max(γ,λ²). Flagged independent erasure with survival h gives max(γ,h) by B with ideal F=I on survival and zero conditional information otherwise. Dephasing diag(λ,λ,1) gives λ²+(1−λ²)γ. For signed triples permutation averaging minimizes the convex symmetric objective since permutations are orthogonal conjugacies. The uniform G has the Gram eigenvalues divided by three, giving γ=3/5 and 7/15 respectively for overlaps +.4 and −.4. Thus λ=.72 helps only minus under depolarization. Independent random dual-rail Pauli rotations with probabilities (1+3λ)/4 for identity and (1−λ)/4 each otherwise implement this channel if the seed is lost.

## NM2254F · PROVED · Unknown orientation
Use minus with supplied handedness, unknown proper rotation, three unrestricted phases, v in [.89,.91] and static depolarizing λ in [.94,.96]. Use 24000 attempts equally across three laboratory tag axes after storage and two parity quadratures. Take the first n=900 surviving signs per setting and interval, with no standards. FC2252B applies with v replaced by vλ, d=.30, μ=24000q/18 and x=nd². Denote its failure bound by F₀. Combined normalized matrix error is below .36 on success. FC2252C gives acute left and right sines ≤w_j, the individual normalized Frobenius errors. Total squared left vector displacement ≤2Σw_j²/1.93<.14.
Choose paired singular vector signs minimizing distance to a proper rotation of the template U. For two flipped signs S the matrix USUᵀ has eigenvalue −1.4 along the flipped difference and residual sum .4 and product −.28 by trace and determinant. Its nuclear norm is 1.4+√1.28. For odd flips the proper rotation trace is at most 3−2(.2) since nuclear norm ≤3 by the column decomposition and least singular value ≥.2. Indeed the residual improper orthogonal factor in singular coordinates has trace ≤1. Thus wrong orbit squared distances exceed .56 by expanding the squared norm. Triangle inequality recovers the acute signs.

Read remaining stored tags along their estimated interval axes. Add to each pilot angle the mean signed perpendicular parity divided by g=.855 over its surviving trials. With δ true minus pilot angle and α left tilt the conditional mean update is vλ cos α sin δ/g. Absolute gain mismatch before division is ≤.019+.874 w_j²/1.93. Using FC2252D,F with lower scale .8366, write M(k,b) for their b-dimensional moment norm and D_k=M(k,1)+1.3 M(2k,6)². Hölder and the cubic sine remainder bound the good-event RMS bias by
    B=(.019 D₂+.874 M(8,6)² D₄/1.93)/g+D₆³/6.
Use full moments to dominate restricted ones. As in FC2252G, squared chord is bounded by squared angle and by four. With m=76000q/3 the mean squared chord risk is at most
    B²+(1/m+3/m²)/g²+4(F₀+exp(−m)).
SR2249B–C with exact axes lower bounds every early classical adaptive individual minimax risk by 1/(1+100000 q (.91)² 7/45), even supplying calibration.

## NM2254G · NO-GO · Scalar quality
Equal tr(DᵀD)=1.5 permits dephasing λ=.5 or depolarization λ²=.5. On plus their values are .7 and .6. Total squared transmission alone fails.

## NM2254H · NUMERICAL · Separation
[Rational replay](checks/control.py) gives [bounds](experiments/control.txt) .000066926 above storage risk and .000091321 below classical minimax risk. This guarantees at least 26 percent reduction under F. Memory is an added resource. No hardware bandwidth, collective converse or novelty claim follows.

## Correction 2027-01-01
RETRACTED prior upper table due to using an eighth root for the twelfth moment. Preliminary upper bound was .000066733. Recomputed above with integer bisection and direct power checks. Decision unchanged.
