# Calibration error as a conditional sampling problem
## Record check
[Design](DESIGN.md), [screen](bibliography/), [capture model](../phase-2210-local-equalizer/LAW.md), [tag model](../phase-2208-role-tags/LAW.md), [decision rule](../phase-2207-blind-windows/LAW.md). Internal derivations, independent priority open.

## CL2211A · CONDITIONAL · Routing and uncertainty
Use LE2210's two weighted packets F=xf and G=yg on the full line. In each window all four blocks, including dummies and skipped positions, use F on the data side. The hidden controls use G. Every reference uses F regardless of assignment. Even an unstable sign must leave the same temporal packet. Keep private rail randomization, identical release modes, inaccessible dump, independent incident preparations conditional on role, perfect trusted upstream writing and no feedback. The only public role information beyond uniform rails is whether a particle was captured. The actual complex capture drive v differs from nominal u by at most d in L²[0,D]. Condition on an exogenous calibration path, common to all roles and lanes within each window, possibly changing between windows. The estimates are dimensionless and do not constrain the derivative of an arbitrary perturbation.

## CL2211B · PROVED · Exact stability identity
Write R_u(t)=exp(−∫_t^D |u|²), k_u=u√R_u extended by zero, and z_u=(√R_u(0),k_u) in the direct sum of one scalar and the full time space. This is a unit vector by LE2210B. Then

    ||z_u−z_v||² = ∫₀ᴰ |u−v|² √(R_u R_v) dt ≤ d².

Indeed (√(R_u R_v))′=(|u|²+|v|²)√(R_u R_v)/2. Integrate and subtract twice the real cross term. The uniform Lipschitz constant one cannot be reduced, as seen by comparing zero with a vanishing drive of norm d, for which the squared distance is 2(1−exp(−d²/2)). This bound needs no pointwise error or division by a small terminal loss.

## CL2211C · PROVED · Common perturbation suppresses role contrast
Embed packets with zero scalar coordinate. The nominal overlaps are the same positive amplitude A by LE2210E, including phase. Put a₀=.96262, a₁=.96264. The replay checks a₀≤A≤a₁, √(y²−A²)≤.232 and ||F−G||≤.141. For 0≤d≤.08 each actual overlap magnitude lies in

    [L,H]=[a₀(1−d²/2)−.232d, a₁+.232d].

Project the packet onto z_u and its orthogonal complement. The new unit row has real parallel coefficient at least 1−d²/2, modulus at most one and perpendicular norm at most d. Apply the triangle inequalities. Moreover the complex overlap difference is <z_v−z_u,F−G>, so the two survival probabilities differ by at most w=2H·.141d. The factor .141 uses a common perturbation and exact nominal phase matching. For separately perturbed rows the elementary bound becomes d(x+y) on amplitudes by Cauchy. Replacing the common drive silently would therefore invalidate the certificate.

## CL2211D · PROVED · Charge observation and posterior odds
Let p≥s denote the larger and smaller survival probabilities. The ratio of occupied to empty likelihood ratios is bounded by

    p(1−s)/(s(1−p)) ≤ Ω = 1 + w/((H²−w)(1−H²)).

Indeed s≥p−w, and (p−w)(1−p) decreases over this range since L²>(1+w)/2. A reversed ordering simply interchanges which observation favors a block. Even a collective reader cannot extract more routing information here than the full occupancy pattern: conditional on those flags the released, randomly swapped labels and all remaining public states are independent of assignment. Include fictitious uniform labels for lost particles as in ME2209A. Condition on the flags, labels and the relative response table. The conditional distribution of the table given flags and labels does not depend on routing. Masks remain independent since dummies have the block packet.

## CL2211E · PROVED · Local comparison instead of a whole-window ratio
Fix a bank and the unordered union of its n positions and m controls, and condition on all outside assignments. The posterior weight of a block subset is proportional to the product over its members of their flag likelihood ratios (block versus control). All weights are positive and the largest single-position ratio divided by the smallest is at most Ω. With k wrong entries in the union, an accepted wrong bank needs at least h=max(j,k−l) wrong entries in its block. A sharp upper envelope for this counting event given only the weight range is

    V(k)= Σ_{i≥h} b_i Ω^i / Σ_i b_i Ω^i,
    b_i=choose(k,i) choose(n+m−k,n−i).

To see this, let W_i be total posterior weight at count i. Exchange one correct block member for a wrong outside member. There are (n−i)(k−i) forward choices per subset and (i+1)(m−k+i+1) reverse choices at level i+1. Each exchange increases weight by at most factor Ω. Thus W_(i+1)/W_i ≤ Ω b_(i+1)/b_i on the feasible range. Normalized masses relative to the displayed law are decreasing, so their upper tails are no larger by the single-crossing property. Setting all wrong positions to maximal weight and all others minimal attains equality for the counting event. This does not establish joint attainability for all banks. The replay uses the equivalent coefficients choose(n,i) choose(m,k−i), proportional by factorial cancellation, and maximizes over all k. Comparing entire permutations would instead allow up to 72 exchanged control positions at 192 lanes and thus a factor Ω^72.

## CL2211F · PROVED · Transfer to the decision
Use v_wrong=max_k V(k) in α=.05−4N v_wrong−δ with capture allowance δ from BW2207D. The four visible charges need only marginal bounds. The selected sign vector stays independent of the retention masks under the null by A and D. Hence the minority randomization still controls size against arbitrary joint downstream reading. For endpoint power use the separate honest blank-on-vacuum reader of LE2210H. Each constant product survives with probability at least L⁴. By independent captures conditional on the calibration path, a bank's failure probability is bounded by the binomial lower tail below 18 out of 30 at L⁴. Controls never report a wrong sign. Use the same other-pair argument with B=0 and conservative wrong charges even though honest constant votes are error-free. Uniformity conditional on the exogenous path permits averaging over paths.

## CL2211G · NO-GO · Hidden-mask boundary
Identical block and dummy preparation is essential. If an orthogonal marker identifies skipped early blocks, a reader can erase all parity inputs except on eligible pairs. With perfect remaining signs, equal null sign mixing and independent pairs, a nonempty minority then lies entirely on eligible positions. Its probability tends to one as the eligible count grows, and the rejection probability is at least α/.05 for a nonempty minority by the rule of SQ2202G (for minority size at least two it is one here). This violates nominal size even with no false visible mismatches. Conditioning on flags cannot repair a mask disclosed by the apparatus.

## CL2211H · NUMERICAL · Calibration allowance
[Replay](checks/control.py), [results](experiments/control.txt). At d=.050 survival is at least .902151 and Ω<1.288762. Power is at least .991851 versus visible upper .991808 for 100000 pair cycles and 76800000 attempted pointers. The sufficient certificate fails at d=.051, not a necessary threshold. Since ||u||²=−log(1−||k_u||²)≤log 100<4.61, a common constant multiplicative gain deviation of at most .023 suffices. The replay bounds the logarithm via the positive exponential series. For this gain model reserve 1.023 times the nominal peak and slew bounds. No experiment or inference of d from data is included. Differential gain, release-mode leakage, actual calibration costs, and a macroscopic advantage remain open.
