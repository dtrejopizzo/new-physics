# CLOSED · Rigidity of the shared information endpoint

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [1818](../phase-1818-intact-score/FINAL-MEMO.md) and [1819](../phase-1819-shared-disk/FINAL-MEMO.md) with a single pooled plane for both axes. Compare [1417](../phase-1417-fixed-interferometer/FINAL-MEMO.md) on mode transfer and [1718](../phase-1718-collective-balance/FINAL-MEMO.md) on asymptotic compatibility. The slope estimate is deliberately loose. Priority OPEN.

## SR1824A · PROVED · Geometry of near-optimal planes

Use N independent two-electron coherence disks on disjoint positive-band chiral rails restricted to the common vacuum aperture, η=4/5, at x=y=0. Allow fixed passive pooling, vacuum extensions, 2N retained modes and arbitrary joint decoding. Normalize Fisher matrices by Nη². Write X,Y for the normalized diagonal informations in orthogonal directions of the same experiment. The bounds also hold for separately optimal decoders on the same plane. Rotate the first direction to the real diameter.

In IS1818C keep the unused slack of the p² term. Write Q_c for each copy compression of the rank 2N missed signal projection R there, Z_c for its upper off-diagonal branch block and p_c=4 Re det Z_c. With D_x=1−Σ p_c²/N, cost C=72/11 and γ=10/121 we have

    X ≤ 1−2/(C−γ D_x) ≤ 25/36 − (5/1296)D_x.

Indeed the coefficient of Σ p² was γ, and the remaining slack 12δ/121 dominates γδ. The second inequality is the tangent at zero. For the perpendicular direction rephase one rail by i. This rotates the determinant by a quarter turn, so D_x+D_y≥1 by |det Z_c|≤1/4. Concavity gives (X+Y)/2≤545/787. These are also bounds for mixtures of recorded fixed designs by averaging.

For each copy choose a balanced local plane with projection having diagonal blocks I/2 and top right U/2 for unitary U with real determinant. It can be chosen so Re Tr U*Z_c ≥ |p_c|. Indeed take a unitary polar factor and adjust its scalar phase to bring the determinant to the nearest sign. The trace becomes the sum of singular values times cos(φ/2), where |φ|≤π/2 is the determinant adjustment angle. This dominates four times their product times cos φ because both are ≤1/2. At zero determinant the claim follows by choosing the free polar phase. If u_1,u_2 are orthonormal missed candidates spanning each chosen plane, then

    Σ_{c,i} ||(I−R)u_i||² = N − Σ_c Re Tr U*Z_c ≤ N D_x.

Here u_i are physical orbital vectors (annihilation conjugates coefficients). This calculation uses the same R for the two tests, even if more than 2N modes are missed.

## SR1824B · PROVED · Transfer to an orthogonal score

On each copy choose branch bases e_i,f_i so u_i=(e_i+f_i)/√2, r_i=(e_i−f_i)/√2. The relative branch determinant is real by A, so the y score is still the imaginary diameter up to sign. With juxtaposition denoting ordered wedges set

    w=(u₁u₂+r₁r₂)/√2,    v=(u₁r₂+r₁u₂)/√2.

These are the sum and difference of the two determinants divided by √2. For any Hermitian number-preserving T on one copy,

    ⟨v|T|w⟩ = −Σ_i ⟨a(u_i)v|[T,a(u_i)]|w⟩
                − (1/2) Σ_i conjugate(⟨0|[T,a(u_i)]|r_i⟩).

Indeed v has exactly one missed occupation. Insert the missed number operator on the left, commute annihilation through T, and use a(u_i)w=±u_{3−i}/√2 and a(u_i)v=±r_{3−i}/√2 with matching signs. Hermiticity gives the second term by annihilating the retained single. Thus the transverse signal is controlled by annihilator commutators alone.

Apply this identity to the local slice of the lifted record score T for y, averaging other modes in their central state. Gauge averaging effects is harmless. Slices are Hermitian and number preserving. For a local transition F=|out⟩⟨in| lowering charge by one, the corresponding matrix entry of the sliced commutator equals ⟨F,[T,a(u_i)]⟩ρ divided by the local input probability. Here F is extended as an odd CAR operator. To see the identity order this copy first and use the ordinary product partial expectation on the rest. Both odd factors then act locally. Since T commutes with missed annihilators, replace u_i inside each commutator by d_i=(I−R)u_i.

For clarity, the following estimate justifies summing over copies without a factor of N. The dual vector for this pairing is

    G(F,d)=Fρ a(d)*ρ⁺ − a(d)*F

as in [1815](../phase-1815-pooled-deficit/FINAL-MEMO.md). Annihilation preserves support. Its state norm is ≤4 ||d|| ||F||ρ: left multiplication costs ||d|| and right multiplication costs at most √8 ||d|| by the local ratio and odd anticommutator argument of [1814 B](../phase-1814-loss-flags/FINAL-MEMO.md) (the adjacent positive weight ratio is at most four). This is the adjoint bound for the commutator on the state Hilbert space. Group all duals by donor copy supporting F. Different donors are orthogonal. Indeed a recipient outside the donor produces a distinct ordered charge change. Same-copy terms have zero mean by pairing with identity, and their products factor across copies. Vacuum extensions can be included unchanged. Conjugation in the identity above is handled by taking the imaginary part and reversing its coefficient sign.

Let h=η²/2. The first term for each i costs at most 4||d_i||/√(2h) in dual norm after division by h. The second costs 4||d_i||/√h since the single weight is h/4. The derivative of the expectation of T is the signed sum of the imaginary entries multiplied by 2h, by the input density. For a conditional record score this derivative is I_y and ||T||ρ²≤I_y by PD1815A. Triangle within a donor, Cauchy on its two modes and orthogonality across donors give

    I_y ≤ 2h · (4/√h)(1+1/√2) √(2ND_x) √I_y.

Thus Y≤192 D_x and, in particular,

    Y ≤ (248832/5)(25/36−X).

The transfer estimate is useful at the endpoint only. It passes to recorded random planes by linearity and to arbitrary outcomes by common finite refinements. Even a sequence with growing batch size approaching the directional optimum necessarily loses all perpendicular information per copy. This is stronger than excluding exact equality for each finite N.

## SR1824C · PROVED · Simultaneous benchmark

The best asymptotic minimum eigenvalue in these units lies in [5/9,545/787]. The upper bound follows from A. For the lower bound use the rank-three flag construction of SD1819B. Its uniform disk risk bound gives asymptotic squared error 45/(8N), but for a local information argument use its unprojected unbiased reports directly. At zero both variances are at most (1+o(1))/(Mb) with M=floor(2N/3), b=8/15. Randomize by recorded quarter turns and rotate the reports back, making covariance scalar. Cauchy–Schwarz against each directional score gives minimum normalized information at least Mb/(Nη²) asymptotically, tending to 5/9.

More precisely the asymptotic optimum equals the supremum over finite pooled planes of half their normalized two-axis symmetric logarithmic derivative trace. For the converse use the two directional bounds before averaging. To attain the supremum in the limit, repeat any fixed plane with a conjugate partner as in CC1718D. Exchange the two complete branch rail pairs on every partner input, which interchanges the words without relative sign and conjugates the disk. Use conjugated passive optics in occupation coordinates. Equal real vacuum attenuation commutes with this operation. The two outputs are conjugates at every parameter, so their real score Grams agree and imaginary parts cancel. Support is constant near the center by input domination. CC1718B–C then recover both diagonals per input in the limit of repeated identical pairs. A recorded quarter-turn mixture isotropizes the classical matrix, and unused copies can be ignored. This gives a variational characterization, not an evaluated interior optimum. It requires ideal collective decoding and does not transfer the finite hardware guarantee of 1823 to arbitrary preprocessing.

## SR1824D · NUMERICAL · Checks
[Replay](checks/local.py) checks the wedge identity on all 70 real Hermitian basis directions preserving charge, and verifies the rational constants in the [output](experiments/local.txt). Next decide whether a pooled finite plane exceeds the rank-three normalized trace per axis 5/9 or prove a matching upper bound. All gates OPEN.
