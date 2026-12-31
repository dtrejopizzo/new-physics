# CLOSED · Two real occupations as a phase measurement

## Record check

[978](../phase-978-coherence-information-floor/) excludes a second simultaneous count. [747](../phase-747-signed-memory-algebra/) concerns signed controls after storage. [977](../phase-977-shrinking-phase-budget/) fixes the pulses and loader constants. [Prior work](bibliography/), [rational checks](checks/exchange.py), [receipt](experiments/exchange.txt). No priority claim. The auxiliary design and fixed-plane converse concern different resources.

## RCE1 · PROVED · Reference and one-excitation score

Use the Fourier convention exp(iωt), covariance K_ij=〈a_j† a_i〉, and the real normalized SPB3 pulses a on the left and b on the right. In these modes the negative-frequency sea has diagonal 1/2 by symmetry and off-diagonal i s, where

    s = ∫ a(t)b(r)/(2π(r−t)) dt dr ≥ 1/(3π) > 7/66.

Indeed insert exp(δω) for ω<0 and take δ down to zero in 1/[2π(δ+i(t−r))]. Endpoint vanishing makes the absolute majorant integrable. The normalized pulse weights have means separated by 1/2 and integrals 1/√3 each, so Jensen gives the bound. Reversing Fourier convention reverses the orientation. The sign is fixed by the physical sea convention, not measured by real blank occupations.

Write K=A+H with A the sea matrix and z=Im H_ab. Take an arbitrary gauge-invariant positive-band excitation state independent of the sea, all remaining positive modes empty. Let U be the expectation of the product of the two normally ordered positive-sector occupations, precisely 〈d_a† d_b† d_b d_a〉 with d the annihilators of the positive projections. Expanding the four fields gives

    〈n_a n_b〉 = 1/4−s² + (H_aa+H_bb)/2 − 2s z + U.

The sea-only term is its determinant by filled-mode antisymmetry. Of the six mixed terms two vanish by charge, two are diagonal products and the crossed pair contribute −2 Re(conj(A_ab) H_ab) by fermion interchange. This does not use Wick factorization for the excitation. U vanishes with at most one added particle, including mixed orbitals.

Use two independent empty capture dots, one per disjoint half, each with row √q times its pulse. The SPB3 inverse bounds still apply: there each component had amplitude √(q/2), so for the larger individual rows a separate check is needed below. With independent detection thinning η let ℓ=ηq. Single and joint moments scale by ℓ and ℓ² (vacuum ports and disjoint pulses). For binary clicks X,Y set B=(X−ℓ/2)(Y−ℓ/2). Then

    E B = ℓ²(−s²−2s z+U).

Take q=η=4/5, N=100000, equal blank and signal groups. With known s and ℓ, divide the blank minus signal mean by D=2ℓ²s. For U=0 this is unbiased even with a common additive score offset. Range width is w=1−ℓ/2. Independent copies give variance ≤w²/(ND²), hence expected absolute error <0.025 and worst-path information >1600 by the covariance argument of CIF4. This holds at the very same source where all single-real-row policies have zero floor. It is not a finite-risk superiority proof.

## RCE2 · PROVED · Physical ambiguity in the same plane

With arbitrary positive-band excitations the same two occupations, even with all real rotations of their plane, do not identify z. The projections of a,b onto [1,3] are complex linearly independent by entire continuation and disjoint support. Choose two smooth compactly supported band orbitals giving an invertible overlap matrix T by density and orthonormalization. Populate just these orbitals on top of the sea. For any interior two-mode gauge-invariant density its covariance C and double mass u determine its blocks: vacuum 1−tr C+u, one-body block C−uI and double u. Then H=T C T* and U=|det T|²u by exterior multiplication (take overlap coordinates consistent with K).

Start at C=I/2, u=1/4. Change H by a Hermitian matrix with zero diagonal and ab entry i t, pulling back by T inverse. Change u by 2s t/|det T|². All blocks stay positive for sufficiently small |t| by strict interior. Thus z shifts by t while the full double probability and real covariance stay fixed. Any real orthogonal basis in the plane preserves the double event and reads only the real covariance on its diagonals. The entire law is unchanged, including known losses. These are finite-duration positive-band states with variable particle number, outside the one-electron promise. This does not rule out other aperture planes.

## RCE3 · PROVED · Independent reference removes the four-point ambiguity

Add an independent gauge-invariant sea line R with the same A. On the two halves measure the modes

    (a_signal+a_R)/√2,   (b_signal+σ b_R)/√2,   σ=±1.

This needs two real counters, a second line and real signed mixing. Both settings have identical single means. In the joint occupation the odd part in σ comes only from multiplying the two exchange terms. Terms with unmatched charge vanish. Moving the reference operators together and using orthogonality gives odd contribution −σ Re(K_ab conj(A_ab))/2. Hence the difference (minus setting less plus setting) of joint expectations is s(s+z), independently of signal fourth moments. This holds for any gauge-invariant signal with K its total covariance, even if its sea and excitation do not factorize.

Use equal groups at the two signs. For B'=(X−1/2)(Y−1/2) the same difference is ℓ²s(s+z) after loss. Divide by ℓ²s and subtract s. With a known reference, sign-independent score offset and width 1/2 the same variance argument gives error <0.037 and worst-path information >750 at 100000 copies. No blank trials are counted in this known-reference design. If synchronized blank subtraction is required use four equal groups, difference the two contrasts and omit the final subtraction of s. This doubles the standard deviation ceiling at the same total budget. Relative signed mixing is a control resource even though all coefficients are real.

## RCE4 · PROVED · Calibration scope

When s is unknown but positive, blank B has mean −ℓ²s² in the absence of offsets. Clip −blank mean/ℓ² into [(7/66)²,1/4] then take its square root. The map is Lipschitz with constant 33/7 on that interval. Substitution into either blank-subtracted estimator costs O(1/√N) by bounded scores and denominator separation. This requires a separate real unmixed blank group for the auxiliary scheme, e.g. fixed positive fractions for all five groups. The numerical bounds above use known s. Unknown arbitrary blank offsets invalidate this calibration argument. No independent sign drift or realistic device validation is assumed.

## RCE5 · NUMERICAL · Certified inverse caps

[Exact script](checks/exchange.py) uses only rational arithmetic. In dimensionless local coordinate x twice elapsed aperture time on one half, the row is √(64/15) sin²(πx). Its first two time derivatives have magnitudes ≤14 and ≤164. Partition x into 200 equal cells. The degree 11 sine polynomial on π_low min(x,1−x) underestimates the endpoint sine by at most 0.00001 by the alternating next term and 3.14159<π<3.14160. Concavity gives the endpoint minimum as a lower bound and Lipschitz continuity allows adding 0.017 to the larger polynomial for a cell upper bound. Accumulate lower rectangles of squared row with time width 1/400 starting from 1−q. This lower bounds the inverse denominator squared everywhere in each next cell. Apply the differentiated SPB3 bounds cellwise with these local magnitudes and reciprocal square-root upper bounds rounded upwards to hundredths. The check proves drive <4 and slew <60 with response 1/100. Each half starts and ends at zero with zero slope. In the auxiliary design a fixed real unit mixing vector per half preserves these norms. Storage through readout is lossless apart from the specified thinning. The reference line, two dots and calibrated routing are extra resources.
