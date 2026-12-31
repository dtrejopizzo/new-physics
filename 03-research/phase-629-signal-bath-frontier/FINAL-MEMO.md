# CLOSED · A fixed-plane simplex and its adaptive replacement

## Record check

[628-1](../phase-628-connected-port-law/FINAL-MEMO.md) reopens with a common bath across all designs. [Search limits](bibliography/README.md). The branch-dependent converse and asymmetric stress point were selected after design. [Rational check](checks/frontier.py) verifies [population and determinant identities](experiments/frontier.txt). No priority clearance.

## SBF1 · PROVED · A positive decomposition for every passive plane

Fix two signal and two bath orbitals, all orthonormal. The signal is an arbitrary one-electron qubit σ. The independent gauge-invariant bath τ_h has probabilities (1−2m+h,m−h,m−h,h) in empty, two single and double words, diagonal in this basis. Assume known 0<m<1 and max(0,2m−1)<h<m. The connected parameter is h−m². The bath is invariant under every passive two-mode rotation. It can be classical even at nonzero connected moment.

Choose any complex two-plane in these four modes and discard its complement. Diagonalize the compression of the signal projection on that plane. Its two orthonormal basis modes have the form √x s₁+√(1−x)b₁ and √y s₂+√(1−y)b₂ with signal and bath orthonormal bases separately, by orthogonality of their two component projections. Zero components allow arbitrary orthogonal completion. Use these bases throughout. Put R=(1−x)(1−y). The output is exactly

    R τ_h + Λ(σ),

where Λ is completely positive, independent of h and of trace (1−R)Tr σ. To see this, write σ₁₁=p, σ₂₂=1−p. The double probability is R h + m[x(1−y)p+y(1−x)(1−p)] by expansion against the diagonal bath. The mean first occupation is xp+(1−x)m and similarly for the second. The single-sector coherence is √(xy) σ₁₂ by the one-body transfer. Subtracting R τ_h gives the following three blocks of Λ:

* Empty: (1−m)[(1−x)y p+(1−y)x(1−p)].
* Single: entrywise product of σ with the matrix of diagonal x(1−m)+ym, y(1−m)+xm and real off-diagonal √(xy).
* Double: m[x(1−y)p+y(1−x)(1−p)].

The scalar blocks are positive effects. The entrywise multiplier is positive semidefinite since its determinant is m(1−m)(x−y)². Factoring it into outer products gives diagonal Kraus operators. Summation gives the trace identity. This is a channel extension with an artificial branch label, not a claim that the physical apparatus observes that label.

## SBF2 · PROVED · Exact fixed-plane frontier with the same input

Use the [625](../phase-625-hole-access/FINAL-MEMO.md) fair tag i and equatorial electron phase β+iθ (i here denotes the bit). The tag is supplied separately and not one of the two mode counts. At fixed m the full bath Fisher for h is

    J=1/(1−2m+h)+2/(m−h)+1/h.

Normalize the efficient collision information by 1/4 and the efficient h information by J, writing the fractions as X and Y. Each efficient score removes the other target and the unknown intercept β. Use ordinary pointwise information, with recorded random settings independent of unknowns. For any preselected plane, even with an arbitrary POVM on its output,

    X ≤ 1−R,     Y ≤ R,     X+Y ≤ 1.

Indeed grant the branch label. The bath branch has only the h score and no more than J by classical data processing on its diagonal words. The other branch has no h score. Its phase information is at most one by the pure equatorial derivative bound and channel contraction. Using the β subtraction coefficient 1/2 makes the θ derivative ±1/2 in each tag. This gives the stated upper bounds before any further nuisance subtraction. Average R over recorded planes and tags if randomized.

The upper edge is attained by recorded random allocation between the whole signal plane (uniform equatorial readout) and the whole bath plane (both occupations). The scores have disjoint supports and the β projection is exactly the half subtraction. Independent discarding fills the lower triangle. Thus the triangle is the exact randomized region, not necessarily the performance of a single mixed plane. The bound also applies per attempt with fresh copies and classical adaptation between attempts by the conditional score identity. The direct end-point records identify the phases modulo 2π when both tags occur and the allocation gives positive signal weight.

## SBF3 · PROVED · Sharp two-step frontier

Now first count one passive mode and, after its bit z, choose a second orthogonal mode in the same four-mode space. No extra input or coherent preprocessing beyond passive mixing. Let

    p₀=1−m, p₁=m,
    j₀=1/(1−2m+h)+1/(m−h),    j₁=1/h+1/(m−h).

The exact downward information region is the union over 0≤r₀,r₁≤1 of

    X ≤ 1−p₀r₀−p₁r₁,    Y ≤ (j₀r₀+j₁r₁)/J.

Proof. Fix the tag and any random seed, sampling both potential second settings in advance. Each branch is a joint plane count restricted to first outcome z since the chosen occupations commute. Apply SBF1 to that plane with R_z. In the artificial bath branch the restriction has mass R_z p_z independent of h and information contribution R_z j_z, since τ_h has the same table in the physical first and second basis. The residual signal effects are positive by SBF1. Summing them over both branches gives (1−Σ R_z p_z)I on the input qubit: the true adaptive experiment is normalized on every σ and the removed probabilities are constant on σ. Thus together they are a rescaled signal POVM, even though the branch planes differ. Revealing the artificial label and projecting as in SBF2 proves the bounds with r_z the seed and tag average of R_z.

For equality first read a pure bath mode. Given z, with probability r_z read the other bath mode, otherwise count one equatorial signal mode at a recorded uniform angle. One electron makes the complementary signal sign known from that single count. The first bit has no h score. The h information from completed bath records is exactly Σ r_z j_z. The signal allocation is independent of angle and tag and gives exactly the stated X. The two scores have disjoint supports. Scores can be independently thinned by ignoring the second result within either type. Equivalently the upper envelope spends the available cost 1−X on the branch of larger j_z/p_z first and then on the other, by exchanging equal cost between branches. At m=1/2 the triangle survives. For m≠1/2 the two ratios differ (their ratio for z=1 versus 0 is (1−2m+h)/h, which equals one only if m=1/2 in the allowed interval).

At m=1/4,h=1/16 choose r₁=1,r₀=0. Then X=Y=3/4. This is at the independent bath point and concerns sensitivity to nearby correlations, not a nonzero correlation detected there. Both schemes count exactly two modes per attempt. The adaptive scheme additionally needs storage and conditional switching. The sum 3/2 is not a violation of either single-parameter quantum ceiling.

## SBF4 · CONDITIONAL · Continuum scope and falsification

The planes can be realized as subspaces of continuous lead fields, for instance with one normalized smooth compact-time pulse on each of four independent rails in a common aperture. Prepare the specified state on those smeared modes and an independent even field outside. Every unit combination has the same finite derivative norm for identical pulse shapes on distinct leads. The attainments assume lossless capture, an already accessible tag and, for SBF3, delay preserving the unmeasured modes. They require neither a new bath for each setting nor simultaneous sharp time and energy support. More generally SBF1 applies to an arbitrary larger bath when its fixed two-mode restriction has the given table and is independent of the signal, provided no other modes are admitted to the interferometer.

This is not a universal uncertainty principle. Measuring a third mode allows both bath counts and one signal count, giving X=Y=1. Unknown m changes the nuisance projection. The construction does not identify h as an interaction strength or exclude a classical bath. Real finite capture of the earlier positive-energy swap, extra ancillary modes and unknown detector losses require independent analysis.

## OPEN

Does the adaptive gain survive when m must be inferred from the same records and switching requires lossy storage? Test the efficient information matrix rather than using oracle bath scores.
