# CLOSED · Matching transfer entropy and index compression
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1528-4 and 1527-2. The extension to uniform simulation, explicit optimum and check grid are post-design. Keep the precise sequential resources of [1526](../phase-1526-memory-reuse/FINAL-MEMO.md): one retained register, arbitrary joint charge-preserving unitaries on D and memory, spectator untouched, free independent random schedules and block controls, no other information sink or feedback. Use base-two logs except in tail exponentials. Rates are asymptotic log dimension per trial with vanishing joint error. No computational, geometric or thermodynamic cost for within-sector permutations is implied.

## IR1529A · PROVED · Rate statement
Let s=sin²τ, p=1−s, y=p/s. In a fixed D charge sector let the larger and smaller dimensions be M and m, sectors A and B, and t=M/m. For 1/2<s<t/(1+t) set

    u(x)=x+(1−x)y²,
    f_t(x)=(p−x) log(ty) − s D₂(u(x) || y),

where D₂ is binary relative entropy. Define f by continuity at s=1/2, giving (1/2−x) log t. The following are exact rates.

* For the [1528 disk](../phase-1528-disk-memory/FINAL-MEMO.md) at radius 0<R≤1 and 1/2<s<2/3 the rate is max over β(R)≤x≤p of f_2(x), where β=min(1/4,3/8−R/4).
* For the [1527 product channel](../phase-1527-compressed-erasure/FINAL-MEMO.md) on all inputs at charge r≥2 and 1/2<s<r/(1+r) the rate is max over 0≤x≤p of f_r(x).

Both vanish at and above their passive thresholds. For each active t, f_t(p)=0 and f'_t(p)=−log(ty)<0. Strict concavity follows from binary divergence. The maximizing x is obtained by clipping the root of
    u/(1−u) = [y/(1−y)] (ty)^(−1/[s(1−y²)])
to the feasible interval in u and inverting u(x). As s decreases to 1/2, the divergence tends uniformly to zero since 1−u=(1−x)(1−y²), with (1−u)/(1−y) bounded and v log v continuous at zero. As s increases to the passive threshold, the maximum is between zero and p log(ty). Thus the endpoint values agree with 1527 and 1528. The disk rate can have an interior maximizer. Optimizing solely at the smallest attainable B weight is not assumed.

## IR1529B · PROVED · A quantum entropy inequality
In one sector supply independent input (1−x) I_A/M ⊕ x I_B/m to an arbitrary current memory state ω. Condition on the independent schedule. Let transitions be t_A,t_B and a=(1−x)t_A, b=x t_B, x'=x+a−b. Both transitions are ≤s by the angular bound in 1524 A. Define

    J_s(a,b)=(a+b)/s [h₂((p a+s b)/(a+b))−h₂(a/(a+b))],

zero at the origin. The output memory entropy minus S(ω) is at least

    h₂(x)−h₂(x')+(x'−x) log t + J_s(a,b).                       (1)

First dephase the outgoing electronic sector A versus B; this preserves the memory marginal. The entropy increase of this pinching equals the relative entropy of the state to its pinching, by taking the trace against the block diagonal logarithm on the support. The full unitary admits paired rotation bases, separately in input and output sectors: diagonalize the A-to-B transition effect on A, normalize its images in B and its complementary images in A. Orthogonality of these images on each side follows from unitarity. The orthogonal complement in each resulting two-plane is the image of a B basis vector. Complete zero-angle pairs arbitrarily and leave surplus directions fixed in adapted bases. Each squared sine z_i≤s by the norm bound.

Dephasing into these output pairs and singletons commutes with sector pinching. Relative entropy data processing therefore lower bounds the original pinching cost by the sum within pairs. In the input basis each compressed pair is diagonal with masses A_i,B_i, since the input is block diagonal. Its cost is

    (A_i+B_i)[h₂(((1−z_i)A_i+z_i B_i)/(A_i+B_i))−h₂(A_i/(A_i+B_i))].

By concavity in z_i this is ≥J_s(z_i A_i,z_i B_i). The perspective J_s is convex: for v in (0,1), the second derivative of h₂(s+(1−2s)v)−h₂(v) is nonnegative because the transformed Bernoulli variance is ps+(1−2s)²v(1−v). Homogeneity and summation give J_s(a,b). Finally the emitted electron entropy is at most h₂(x')+(1−x')log M+x' log m. Subadditivity now gives (1). The argument allows coherent memory and arbitrary pre-existing correlations with earlier systems through their current marginal.

## IR1529C · PROVED · Necessity
When t_A=p and t_B=s the right side of (1) equals f_t(x). One way to verify the identity is to split the larger-sector unit mass into a paired fraction y and unpaired 1−y. Before rotation the coarse probabilities are ((1−x)y,(1−x)(1−y),x), after rotation (s u,s(1−u),p). Their entropy difference is J_s((1−x)p,xs). Substituting and expanding gives A's expression.

For x≤p and t_A+t_B=1 one has t_A≥p, x'=t_A≥p>1/(1+t). The electronic term in (1) increases with x' in that region. Also a≥b there and J_s increases with a and decreases with b on a≥b by convexity, homogeneity and its zero diagonal (hold one coordinate fixed). Hence (1) is at least f_t(x). The right side of (1) is continuous and convex in the two transitions, so mean transitions suffice by Jensen.

For universal simulation use the extreme sector k=1 with t=r. At each slot mix the uniform A and B inputs with probabilities 1−x,x, retaining the choice privately. The product target has B probability p conditional on either choice. Testing mean flagged frequencies forces mean t_A→p and t_B→s for fixed 0<x<1. Telescoping the entropy and taking limits gives the claimed lower rate, including x=0 by continuity. Initial mixedness cannot improve the bound since the summed increase is ≤log d−S(ρ_initial).

For the disk use z=+R and −R and the private probe test of 1528 C. At +R any desired x in [β,p] is achieved as an averaged conditional B weight in both spectator sectors by mixing the minimizing setting with the same-plane assignment (weight 1/2), then applying F. Add fractions α each of fair-polarity real probes, same-plane calibration and split-word calibration, with the trial types privately randomized. The electronic input averaged at +R remains uniform in each sector, with weight x_α→x. Conditional on schedule, earlier settings are averaged out; the current input is independent of memory. Average (1) over the spectator by concavity of memory entropy.

A single signed probe comparison as in 1528 C would be insufficient: the slope can now be negative. Let g_± be the average of 1−t_A−t_B over slots, schedules and the two equiprobable spectator sectors at the respective hypotheses. The mean signed-probe statistic (zero off probes) has expectation ±2H R α g_±, H=1/25. The mean collected parity times the difference of the two calibration indicators has expectation αH g_±, since the two input parities differ by 1/2 and the collection slope is 4H. These identities use 1524 D and common conditional memory before the fresh choice, not equal memories at opposite hypotheses. Vanishing joint distance forces both g_++g_−→0 and g_+−g_−→0. Hence at +R the limiting mean transitions sum to one. Apply Jensen, telescope and take subsequences of the compact transition square, then send α to zero to obtain the lower bound from (1).

## IR1529D · PROVED · Reindexing the outputs
Use 1527 A's ordered pairing on the nonnegative index j with separate independent hidden randomization per trial. In inactive sectors ty≤1 use its memoryless construction. In active sectors enumerate A positions Mj+i. Select a fraction y by the random shifted floor rule and pair selected positions in order with B positions mj+i. Rotate through τ. Now permute the A output positions **before** the final F, mapping paired positions in order onto a fixed fraction u of all A positions, and unpaired ones in order onto the complementary fraction. Use the same floor rule with deterministic shift zero for the destination. B positions are unchanged. This is a bijection on the infinite list. F destroys the cross-sector terms after rotation. Each sector emits B with probability p and A with probability s, independently of input and memory. The internal word is uniform after F. The unconditional product channel follows as in 1527, since fresh shifts are independent and the update is diagonal on a classical index after averaging.

For each possible trajectory j'≤γ j+C with a finite constant depending only on the fixed dimensions and fractions. The multipliers and conditional probabilities given the input sector are

| Transition | γ | Probability |
|---|---|---|
| A paired to B | ty | p |
| A paired to A | y/u | y p |
| A unpaired to A | (1−y)/(1−u) | 1−y |
| B to A | 1/(tu) | s |
| B to B | 1 | p |

Indeed a fraction f with shifted floor counts has prefix discrepancy at most one, and its n-th position differs from n/f by at most 2/f with zero-based indices. Composing the two indexings and dividing by the destination sector dimension gives the bounds. No rotation outcome is read by the controller.

For B weight x the mean log γ equals

    G_t(x,u)=(p−x)log(ty)+s[u(x) log(y/u)+(1−u(x)) log((1−y)/(1−u))].

Choose u=u(x*) for the maximizing x* in A. Then G_t is the tangent of f_t at x*: it agrees there and the difference is s D₂(u(x)||u). Its slope is zero for an interior maximum and nonpositive at a left endpoint. Thus G_t≤f_t(x*) for every x from the allowed lower endpoint through ONE, even though C used only x≤p. For universal simulation optimize each sector separately: the maxima increase with t on x≤p, so t=r bounds all. For the disk t=2 in both sectors. Their identical multipliers depend only on A or B, and the total B probability is ≥β for every allowed encoder by 1528 A.

## IR1529E · PROVED · Finite implementation and uniform error
Let V be the claimed rate, and bound |log γ| by a common finite constant K≥1, taking γ=1 in inactive sectors. Conditional expected log increments are at most V. For universal simulation one can fix the entire classical sector input string after the independent F averages, since they remove coherences of distinct D words while leaving reference operators. For the disk condition only on previous transitions and the current encoder before drawing the fresh sector. In either case bounded differences give, except on probability at most

    N(N+1)/2 exp(−N^(1/3)/(2K²)),

every interval log sum ≤NV+N^(2/3), by conditional Hoeffding and union bound. Starting at zero and iterating the affine inequality gives j≤C N 2^(NV+N^(2/3)) on this event, since every product is over a suffix of some prefix.

Let J be the ceiling of that last index bound. Use a finite register of size c(J+1) rounded up for sufficiently large constant c. For each shift keep every paired rotation touching a source index ≤J on either side. Both endpoints have index O(J+1) by the forward and inverse floor bounds. Prescribe the A permutation on every A position reached from these sources, including the unpaired ones. The destinations are O(J+1) by the same bounds. Taking c large enough fits all these distinct positions uniformly over shifts; extend the partial injection to a permutation of the finite list. This finite direct sum respects the same action. All shifts induce only finitely many relevant patterns. The simulation matches the infinite list up to an exit above J, so joint trace distance is at most the displayed tail (twice it for comparing two disk values). Log capacity is NV+o(N). This proves A without a free memory measurement or an infinite retained register.

## Decision
Both intermediate rates close for the stated ideal block-control model. Next test whether the index rearrangement survives bounded local controls or whether the entropy frontier requires unrealistically strong permutations. Priority, implementation and all program gates remain open.

## NUMERICAL · Example
At r=2, R=1 and s=3/5 the unconstrained root has odds 27/32 in u. The disk clips to x=1/8. The [rational check](checks/local.py) bounds the disk rate between .071157 and .071158 and universal rate between .076653 and .076654 bits per use. It uses 32 terms of the odd atanh expansion with a geometric remainder.
