# CLOSED · A sharp cost for keeping two phase questions open

## Record check

[Design](DESIGN.md), [search](bibliography/), [certificate](checks/shared.py), [receipt](experiments/shared.txt). Reopen [1059](../phase-1059-plane-score-selection/FINAL-MEMO.md) route 2. Access closes before task disclosure. Quantum memory remains available. Thermal parameters selected after the nominal proof. Priority OPEN.

## SOG1060A · PROVED · Common-phase upper bound

Use one projected pair, 0<d<1, at the common origin of the paths (t,t) and (t,−t). A finite classical tree may choose any complex first partner direction from the planes, keep quantum memory and refine its record differently after task disclosure. Demand full pointwise information separately. Zero grants have zero probability by PSS1059D. We prove that one grant has probability at most 9d²/16 even allowing informative stops.

For each prefix choosing a first direction S let D denote its orthogonal complement in label space. The prefix effect F on the planes acts on s orbitals alone by PSS1059B for the common phase. We can twirl by total charge as in CHB1055A. Refine one-grant stops using the final common-phase measurement. Each resulting effect E acts trivially on j′_D. Write T=√E. For real score l,

    T L P = l T P,

where L is the common score, invariant under simultaneous unitary rotation to S,D. In this basis it replaces c_i by i√3 b_i/2 on occupied support, with i in the coefficient denoting the imaginary unit. Use the orbitals of OSS1054A. The other occupied orbital f_i is perpendicular to c_i in span(s_i,a_i). By [CHB1055A](../phase-1055-collective-hole-bound/FINAL-MEMO.md) at zero deficit, T kills all support vectors missing c_D. This also follows by commuting the hidden annihilator through the leaf equality.

Order modes by S then D with j′_D last. Fix either spectator occupation f_S. For either occupation of c_S, T kills the D vacuum and f_D. Projecting onto hidden vacuum shows that it kills the accessible orbital perpendicular to m_D, since f_D projects onto that line. Thus on these S inputs T factors through n(m_D) on the D sector. The same conclusion holds with c_S replaced by b_S: apply the leaf equality to inputs containing c_S with D vacuum or f_D. The D score acts as zero there, leaving only the replacement by b_S. Hidden slicing again gives the claim. These arguments use independent exterior factors and do not assume that E factorizes.

Fix both f occupations. If c_D is present, replacing it by b_D multiplies the T image by 1/√3 on the stated S inputs, since n(m_D) projects the c_D,b_D plane onto m_D=(√3 c_D+b_D)/2 and leaves the f factor untouched. If c_S is absent, the leaf equation now reads (i/2−l)T x=0, so T kills this support input too.

Let x contain both c orbitals and let x_S denote replacement of c_S by b_S in the same wedge position. Then

    T x_S = (−1/√3 − 2i l/√3) T x.

Replace c_S,c_D in x by v_S=(√3 c_S−b_S)/2 and m_D respectively to obtain y. The preceding identities imply

    T y = (2/√3)(2/√3 + i l/√3) T x.

Consequently ‖T x‖² ≤ (9/16) ‖T y‖². Average over the two independent f occupations with probability d. Calling the resulting mixture of y vectors τ_S, we have Tr ρ E ≤ (9d²/16) Tr τ_S E. Sum over one-grant leaves under this prefix using their sum ≤ F.

Crucially, the restriction of τ_S to the s bank is independent of the chosen direction. It is a product state in the rotated S,D coordinates with each occupation 1/2+d/3, since the squared s overlaps with v_S or m_D are 1/2 and with f are 1/3. Equal independent occupations give a density scalar on each total-charge sector, invariant under bank rotations. Thus every prefix is evaluated in the same restricted state. Summing F over prefixes proves the bound, without assuming an independent orientation coin.

## SOG1060B · PROVED · Attainment with delayed task disclosure

Choose real symmetric S and antisymmetric D. After S access stop on the projection B onto exactly one particle in the c_S,b_S plane occupying v_S, and m_D occupied. Equivalently use n(v_S)(I−n(v_S perpendicular in that plane)) n(m_D). This uses only the first partner. The nominal probability is (3d/4)². For common phase, inputs missing either c cannot contribute after a score replacement. With both present the two projected replacements have coefficients −1/√3 and +1/√3, which cancel. For differential phase the score replaces c_S by b_D or c_D by b_S. These leave the S plane empty or the D memory empty respectively. Thus B L P=0 for either score.

On continuation K=I−B open D. The support compression P B P is 9/16 times the projection within support onto both c occupied, by the same overlaps. Hence K restricted to support has minimum singular value at least √7/4 even though K is a projection. The map Kx ↦ Lx on support inputs lands orthogonally to KP because P L P=0 and B L P=0. Extend by its adjoint as in PSS1059A. After disclosure measure the extension for the chosen task and give stops value zero. The norm is bounded by 8/√7<4. Each score is retained exactly. At d=4/5 this gives maximum one-grant probability 0.36 and minimum mean rank 1.64 per pair under the shared rule. It does not claim that a single final classical statistic is optimal for both.

## SOG1060C · PROVED · Same access schedule on two thermal paths

Use the [1052](../phase-1052-mixed-bank-frontier/FINAL-MEMO.md) Gaussian scale 0.005 truncated at ±0.1, N=100000 slots, hard cap 85000. Pair opposite labels and use the same preceding access procedure for either path. After all first grants abort with estimate zero if the continuations exceed 35000. The projected stop probability is even by real conjugation and at least 0.36−2t² on either path, since both generators have diameter two. The independent-pair overflow probability is at most exp(−160) by the 0.04 stop fraction margin and the 1053 bounded tail calculation.

The continuing extensions are imaginary because the support and K are real and the score is imaginary. Their squares are real. Thus the [1054](../phase-1054-optimal-silent-skip/FINAL-MEMO.md) moment estimates apply with n=50000, J=60000, mean remainder coefficient 32n/6 and variance correction 32n. Use the clipped sum divided by 100000. For fresh access even with prior disclosure, MBF1052A gives the differential ceiling, while common phase has Z=I and zero cross block for every choice, hence ceiling k·3/5+(N−k)·2/7. The certificate integrates the truncated Gaussian bounds, charges overflow and transfers each risk by 1600·0.005²·10^−30 via RCF1051D. It reports nominal stop probability, cross coefficient and outward risk endpoints in trillionths.

| Path | Shared access MSE below | Fresh MSE above |
|---|---:|---:|
| Common | 0.000010020002 | 0.000010494752 |
| Differential | 0.000010020002 | 0.000010263929 |

Units are rad². These are separate one-parameter families through a known origin. No uncontrolled second phase, actual storage cost or simultaneous two-parameter optimality is covered. The next question is whether retaining only a classical record after access forces an additional loss.
