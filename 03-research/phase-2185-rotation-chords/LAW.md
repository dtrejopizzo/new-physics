# Rotation chords, control noise and a sharp source-audit transition
## Record check
[Design](DESIGN.md), [screen](bibliography/), [common-phase reflection](../phase-2184-orbital-orbit/LAW.md), [audit definition](../phase-2181-lossy-audit/LAW.md), [assignment](../phase-2173-random-routing/LAW.md), [cube mean and embedding](../phase-2167-exchange-standard/LAW.md). The detector changes and model enlargements below are explicit. Internal proofs, independent priority open.

## RC2185A · CONDITIONAL · Access
Retain the compact positive-band orbital pair embedding of OO2184A, with independent pairs, common marginal Bloch vector s on the radius .15 ball, fixed tensor T physical throughout this ball, h=−tr(T)/3≥.65 and trusted terminal axes. At each site an independent Bernoulli p occupation, .47≤p≤.53, triggers a rotation. The physical switch randomly permutes the two spectator detectors, with assignment logged. Given occupation there is a click with fixed probability η_i in [.95,1], no false clicks. Both orbital registers survive independently with probability .9702 each. The new experiments below use complete pairs and bypass the clicked correction gates. They require the ability to disable those gates, with no residual action on a bypassed signal. No downstream choice changes the earlier collision.

A silent detector i has conditional vacancy probability g_i=(1−p)/(1−pη_i)>.94. Clicks certify occupation. First take two fixed, possibly different, z angles π+δ_j with |δ_j|≤.2. Later allow arbitrary fixed one-qubit unitaries and then fresh unobserved phase noise. These are distinct parameter classes. We do not carry the earlier numerical risk bounds over to the modified measurements.

## RC2185B · NO-GO · The old reflection is not invariant
Take perfect clicks on occupied sites, s with positive real transverse component v, and δ₁=θ, δ₂=−θ, 0<θ≤.2. With the old clicked π correction the double-click mean is cos(θ)v. The pooled single-click mean is (1+cos θ)v/2. Reflection returns cos(θ)v, strictly too small. For comparison, take δ=0 with identical extra π-gate error ε. The corrected double and pooled single means are exp(iε)v and (1+exp(iε))v/2 at unit efficiency. Here the reflection still works, because the two means differ by exactly the right half angle. With symmetric opposite errors ±ε it again shrinks by cos ε. These controls distinguish a common offset from differential offsets.

## RC2185C · PROVED · A feedback-free cube inverse
Use the fair conjugate cube with its singlet retained, with no clicked corrections. Let v=s_x+i s_y, x=−exp(iδ₁)v, y=−exp(iδ₂)v. The double-click transverse mean is w=(x+y)/2. For single clicks, group by the silent source site, using the logged assignment. The physical detector of the silent site has the same conditional distribution in the two groups: the weight for silent detector i is proportional to (1−pη_i)pη_{3−i}. Hence its averaged vacancy g is common. By the antipodal first moment in ES2167E,

    u₁=w+g(v−x)/2,     u₂=w+g(v−y)/2.
    B=u₁+u₂−2w=g(v−w),     D=u₁−u₂=g(y−x)/2.

The unchanged axial coordinate is read directly from the double-click mean. Write the real plane inner product as a dot. Because |x|=|y|=|v|, the parallelogram identity gives

    |B|²+2g w·B=|D|²,    g=(|D|²−|B|²)/(2w·B),    v=w+B/g.

Indeed w·v≤−.98|v|² and |w|≥.98|v|, so −2w·B≥3.6|v|². When w=0, v=0 and there is no need to estimate g. No singlet-quality input, exchange pilot or phase correction enters this inverse. It uses the assignment label that was deliberately averaged out in OO2184C.

For two feasible triples with maximum component difference ε and V the larger transverse magnitude, |w|≤V, |B|≤2V, |D|≤.2V (the half difference of the two phases has modulus at most .2). Their differences are bounded by ε,4ε,2ε respectively. Evaluate the quadratic identity on the larger triple using the other g. Its residual is bounded by (16+.8+12)Vε by the difference of squares and product rules. Thus |g−g'|V≤8ε when V>0. The formula v=(1−2/g)w+(u₁+u₂)/g gives |v−v'|≤(4/.94−1+16/.94²)ε<22ε. This proves uniform vector stability even where g itself cannot be learned. A closest feasible triple to the empirical means exists by compactness and doubles the error at most. All three selection probabilities are uniformly positive, hence this gives squared risk O(1/n) in n independent pairs by the sample argument in E.

## RC2185D · PROVED · A state-space inverse for arbitrary static rotations
Change the terminal to local informationally complete tomography, for example independent uniform Pauli axes per register and both signs retained. No unknown terminal axis drift is allowed. Condition on a fixed detector assignment. Let U_i denote the local unitary conjugation at site i as an isometry of Hermitian matrices in Hilbert–Schmidt norm. A silent site acts by G_i=g_i I+(1−g_i)U_i. Write C_ab for the full two-register conditional state when the flags are a,b. In particular C=C_11=U₁U₂ρ and D₁=C_01−C, D₂=C_10−C. Each endpoint C+D_i/g_i has the same norm as C. Consequently

    β_i=1/g_i=−2⟨C,D_i⟩/‖D_i‖²       if D_i≠0.
    ρ=Σ_{a,b=0,1} l₁(a) l₂(b) C_ab,   l_i(0)=β_i, l_i(1)=1−β_i.

The second formula expands β_i G_i+(1−β_i)U_i=I on both sites. If D_i=0 then U_iρ=ρ since the other conjugation is invertible and commutes. The corresponding difference vanishes also in the other column or row. Any β_i in [1,1/.94] works there. The proof holds for arbitrary finite local dimensions with independent occupation labels and unitary actions. It recovers the entire incident pair without reconstructing the unknown gates.

## RC2185E · PROVED · Uniform stability and rates
Let ε be the maximum Hilbert–Schmidt difference between corresponding cells of two feasible models. Then ‖ΔD_i‖≤2ε, ‖C‖≤1 and ‖D_i‖≤2. Use the identity β_i‖D_i‖²+2⟨C,D_i⟩=0 at the two models. Subtraction gives

    |β_i−β'_i| ‖D_i‖² ≤ (8/.94+8) ε < 22 ε.

In the signed inversion first change one coefficient at a time at fixed cells. The norm of the difference of the two rows after weighting the other site is at most (2/.94−1)‖D_i‖: changing the other site from clicked to silent replaces an isometry by a convex mixture of isometries. Finally moving the cells costs at most (2/.94−1)² ε. Since |β_i−β'_i|≤1/.94−1, this gives an O(√ε) inverse. If both chord lengths are bounded below, it gives O(ε).

For qubit pairs with h≥.65, every unit b satisfies −bᵀTb≤.70 by parallel product positivity at s=−.15 b. Completing b to an orthonormal basis therefore gives −bᵀTb≥3h−1.4≥.55. Thus the least singular value of T is ≥.55. For rotation matrix R_i of principal angle θ_i,

    ‖D_i‖ ≥ (.94/2) × .55 × ‖I−R_i‖_F
            = .94 × .55 × √2 sin(θ_i/2).

This follows by retaining just the correlation block in the Pauli expansion, whose Hilbert–Schmidt contribution is half its Frobenius norm. The rotation need not be about z. A fixed positive lower angle bound restores the Lipschitz regime.

For each conditional cell the finitely many Pauli coefficients are means of bounded variables (multiply the relevant signs by 3 or 9 and the axis selection indicators). The probabilities of survival, assignment and each flag combination have uniform positive lower bounds. For any one such probability b the empty probability is ≤exp(−nb) and the expected reciprocal positive count ≤(1+3/(nb))/(nb) as in SA2180C. Thus the maximum cell error has second moment O(1/n), by bounding the maximum square by the sum. Fit a closest feasible tuple, including the angle constraint when applicable. The finite sample space permits a fixed minimizer for each record. Its discrepancy from the true tuple is at most twice the empirical error. The inverse gives squared risk O(n^(−1/2)) without an angle floor and O(1/n) with one, also for the marginal by bounded partial trace. The latter order cannot be improved uniformly: the known-input prior argument OO2184G with retention one is a lower bound even granting the unrotated inputs and known channel.

## RC2185F · PROVED · Small coherent angles attain the slower rate
Here the enlarged class includes rotations near identity. Take x=pη=.48 at both sites. Compare p₀=.48,η₀=1 with p₁=.50,η₁=.96, giving g₀=1,g₁=25/26. Let t=.2 n^(−1/4), θ_i=t/g_i for hypothesis i (the same on both sites). Start from the isotropic OO2184A state σ with h=.686 and marginal (.10,0,0). Under hypothesis i rotate both incident registers back by θ_i, then apply the model. These inputs belong to fixed-tensor whole-ball families. Every double click yields σ. Relative to σ a silent site acts by

    I+g_i(Ad(exp(iθ_i Z/2))−I),

where Z is Pauli z. The first derivative terms agree since g_i θ_i=t. The conjugation generator i[Z/2,·] has Hilbert–Schmidt operator norm at most one by the triangle inequality. Taylor's integral remainder is ≤θ_i²/2, since the group is isometric. Thus a silent map differs between hypotheses by at most t²(1/g₀+1/g₁)/2. Products on two sites differ by less than 3t² by telescoping contractions.

All conditional states have minimum eigenvalue ≥.025 by the spectrum of σ and convexity of mixtures of unitary images. For two such states A,B the square roots differ in Hilbert–Schmidt norm by at most ‖A−B‖/(2√.025): use row eigenvectors of A and column eigenvectors of B in the identity A−B=√A(√A−√B)+(√A−√B)√B. Their square roots vectorize to unit purifications with nonnegative overlap. Giving these purifications and all flags only helps. Conditional on any flag sequence, product trace distance (half norm) is at most √n times the maximum one-pair vector difference, since the pure-state distance is √(1−overlap²) by diagonalizing the two-vector span and 1−∏a_j²≤Σ 2(1−a_j). This is at most 3√n t²/(2√.025)<1/2. Flags have identical laws. Independent erasure cannot increase distinguishability.

The two marginal vectors are separated by .20 sin(t/50)≥.002t, using sin u≥u/2 here. Nearest-point testing from any estimate gives maximum squared risk at least separation squared times (1−TV)/8, since a wrong decision requires half the separation in error and the sum of testing errors is at least one minus total variation. Thus the minimax squared marginal risk is Ω(n^(−1/2)) even allowing collective readout. Together with E this gives a sharp order, not a sharp constant. This construction would be excluded by a near-π promise.

## RC2185G · NO-GO · Unlogged phase jitter can hide the source
Return to z rotations near π. Let each occupied rotation include an independent fresh symmetric offset ±arccos c about π, with .984≤c≤1. Its unobserved average on a transverse Bloch component is −c. This is noise in the collision itself, before optional feedback. In model A take p=.50, η=.96 at both sites, isotropic T=−.70I and marginal s. In model B take a deterministic π collision and set

    x=.48,   g_A=25/26,   g_B=g_A(1+c)/(2c),   p_B=1−(1−x)g_B,   η_B=x/p_B.
    L=diag(c,c,1),    s_B=Ls,    T_B=L T L.

The rates are admissible throughout by monotonicity and the endpoint check. Both tensors are physical on the entire marginal ball: in B the zero-marginal eigenvalues are (1+.70±1.40c²)/4 and .075 twice, so the minimum is ≥.075. In A use OO2184A. The marginal perturbation has norm ≤.075. Also arccos(.984)<.2 by the cosine Taylor upper bound.

All clicks have identical law. On the transverse plane the clicked maps agree on the two inputs because −c=−1×c. The silent maps agree because g_A−(1−g_A)c=c(2g_B−1). Both preserve the axis. The same fact acts on both indices of T, so every conditional joint density agrees, including assignment. Consequently no downstream control or collective measurement distinguishes these models. At transverse radius .15 and c=.984 the squared marginal minimax risk is at least 9/6250000 for every n by the midpoint argument. Any c<1 in the interval gives a positive floor. This construction varies the unknown source tensor and rates. It does not apply if those quantities are supplied separately.

## RC2185H · PROVED · Sharp uniform consistency threshold for the quality test
Take independent site jitters symmetric about a common mean occupied angle, independent of flags and signals, with offsets bounded by b≤.2 radians. Their real transverse attenuations c_i satisfy cos b≤c_i≤1. In the double-click subensemble the observable correlation trace parameter is

    h_obs=(z+2k c₁c₂)/3,    z=−T_zz,    k=−(T_xx+T_yy)/2.

Common rotations cancel from the trace. Under h≤.686 we have h_obs≤.686 when k≥0 and h_obs≤.70/3 otherwise. At h=.70 each negative diagonal is .70 by E. Thus the worst endpoint h_obs is .70(1+2 cos²b)/3. A strictly positive gap exists precisely when cos²b>.97. With a gap, threshold the double-click singlet frequency halfway between the induced probability bounds (1+3h_obs)/4. Conditional Bernoulli variance ≤1/(4K) at count K and the positive lower availability bound of E imply uniform vanishing errors by Chebyshev. A cube readout without feedback suffices.

At or beyond b*=arccos √.97 choose c=√.97 in G. The alternative h=.70 and null h=.686 then have identical complete laws. Every size .05 test has power at most .05 there, even with unlimited pairs. This proves necessity as well as sufficiency for the specified model. It is an asymptotic boundary for certification, distinct from exact recovery of the marginal, which already fails for arbitrarily small nonzero allowed jitter. Neither is a universal limit for externally calibrated apparatus.

[Exact replay](checks/control.py) and [output](experiments/control.txt) check representative chords, rate constants and the matched channel identity. Next test whether repeated spectator observations or an independent loading calibration remove the ambiguity while preserving the finite budget. No finite-speed or bandwidth guarantee and no independent priority claim.
