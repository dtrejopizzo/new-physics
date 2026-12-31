# CLOSED · Moving the calibrated switch with a controlled rotation

## Record check

[224-4](../phase-224-joint-flag-decoding/POLAR-COST.md) permits no coupling between signal and early reference before the Fourier measurement. Here the signal excitation sector coherently controls a rotation of the reference. Use [JFD2](../phase-224-joint-flag-decoding/INTERIM.md), [FPT1–2](../phase-222-finite-phase-test/FINAL-MEMO.md) and the pilot reduction [CPF1](../phase-218-calibrated-phase/FINAL-MEMO.md). [Search](bibliography/). No priority claim.

## CRE1 · PROVED · Score at every rotation

Keep the two early copies at phase x=θ+α, two late pilots at α, independent uniform θ,α, two identical independent reference pairs with half-filled marginals and matched coherence b in [0,1/2], and one fixed-charge qubit transmission. Assume ideal local logical operations. Write X,Y,Z for Pauli matrices and

    p=1/4+4b⁴,    m=1/2−p,    a=√8 b²,    S0=1/(2√2).

Both-pass and both-fail probabilities are each p. Each mismatch has probability m. On early failure send one rotated signal copy with first moment F=(Z+iX)/4 as in JFD2. On early pass choose 0≤q≤1/√2, c=√(1−2q²), and set

    V=c I+i q(Z−X).

Before the four-phase readout apply V†, I, V respectively to the early rail controlled by the number j=0,1,2 of signal electrons in the second logical rail. Do not measure j. This is unitary because (Z−X)²=2I. It is the exponential of i times arcsin(√2 q) times (j−1)(Z−X)/√2, where j denotes the number operator. This commutes with each logical pair's total number. It requires an extra local interaction across signal and reference. Its generator in angle units has norm arcsin(√2 q) on the code, attainable algebraically by two commuting controls using j−1=(n₁−1/2)+(n₂−1/2). No bandwidth or device feasibility is inferred.

For signs u,v=±1 use Fourier labels y with exp(−iy)=(u+i v)/√2, effects with entries exp(i(j−k)y)/4 in the symmetric signal coordinates. After each outcome apply a Pauli U_y carrying the singlet to the Bell projector P_y with XX,ZZ signs u,v. Thus U_y conjugates X,Z to −uX,−vZ respectively. Send the rail. No local number flags are transmitted.

The optimal late score for this prescribed encoder, in units of S0, is

    J(b,q)=p+m q + [a c + √(a²c²+4(m+p q)²)]/2.

**Proof.** With early charge one let ρ denote the normalized rail state, including any late spectator. Integrate against exp(−ix) with normalized uniform phase. In the signal density only the two adjacent matrix units |j+1〉〈j| survive, each with weight 1/(2√2). Including the control and readout gives the first-moment map

    ρ ↦ (A₂/4) Σ_y exp(−iy) U_y [cρ + (i q/2){Z−X,ρ}] U_y†,

where A₂=1/√2 and all operators act on the early rail. In fact the two terms before averaging are ρV and Vρ. The observed Fourier law itself need not be the original law.

For either late charge conditional on early pass the early marginal is maximally mixed. The joint state decomposes as I/2 tensor its late marginal plus terms with a traceless Pauli on the early rail. The anticommutator on these latter terms is a scalar on that rail, killed by the sum of phase weights. On I/2 it yields Z−X. The signed Pauli conjugations then give exactly q F tensor the late marginal. The c term kills the identity contribution and scales the previous correlation moment by c.

For late failure the two number sectors 0 and 2 are equivalent by the half-filled symmetry. Their total pre-pilot moment reduces to (p+m q)F with identical phase in both sectors. For late pass it is

    M=(m+p q) F tensor I/2 + (a c)/(8√2) (XX+i ZZ).

Here double pass supplies both the local and correlation terms, and early failure leaves the late passing rail maximally mixed. By the Pauli anticommutation relations the mixed terms in MM† cancel. The squared singular values are (a c/8)² twice and (a c/8)²+(m+p q)²/16 twice. Thus summing the two late trace norms and multiplying by A₂ gives S0 J. A polar unitary spectral readout and subtraction of the independent Fourier pilot estimate attain this value. Singular endpoints admit a unitary extension. These are full-trial scores, with neither branch discarded.

At q=0 this recovers the Bell value of JFD2. At 0<b<1/2 the derivative there is m+2pm/√(a²+4m²)>0. Thus even an arbitrarily small positive rotation can improve the Bell scheme, though it need not beat bypass. At b=1/2 the derivative argument gives no improvement. Dephasing the reference in the early occupation basis before the controlled gate restores the FPT1 separable ceiling, which permits all local operations including this one.

## CRE2 · PROVED · Certified switch for this family

Set X₀=1−p−m q and Y₀=m+p q. Then X₀≥1/2, X₀−Y₀=(1−q)/2>0 and a c<2X₀. Hence J>1 exactly when

    G=X₀²−Y₀²−a c X₀ <0.

For fixed q the first difference of squares has derivative −(1−q)² with respect to p. The derivative of a X₀ for a>0 is [X₀−a²(1−q)]/a≥0 since a²≤1/2. Thus G decreases strictly, uniformly in q, and its minimum over the compact interval is continuous and strictly decreasing in b. The sign of G equals the sign of the quartic

    (X₀²−Y₀²)²−8b⁴(1−2q²)X₀².

The [exact check](checks/rotation.py) and [receipt](experiments/rotation.txt) bracket the unique switch by

    0.434529725013 < b_rot < 0.434529725014.

For the lower endpoint the polynomial is strictly positive even on [0,1]. The program interpolates the degree-four Bernstein coefficients at five nodes by exact elimination. Midpoint subdivision uses successive averages (expand the binomial basis after affine substitution), preserving the polynomial on each half. All terminal coefficients are positive, which suffices since the basis is nonnegative and sums to one. For the upper endpoint the rational witness q=100501/262144 gives strict negativity within the physical interval. The same check verifies b=0.44, q=9/25, where the entire previous family is below bypass by JFD9. Parameters were selected after preliminary exploration. Certification does not use floating-point estimates.

## Boundary and next dependency

This is a strict separation at identical signal, reference and communication resources, with an additional controlled gate. It is not a global optimum over general joint encoders, an independent priority audit, a finite-shot detection guarantee or a claim that lower peak capture has been implemented. The earlier passive coherence bounds still apply to the matched rows. Phase 224 remains separately open for forced use below its advantage range. Next determine a converse on the general joint encoder by optimizing channels from the signal and passing rail to the single transmitted qubit.
