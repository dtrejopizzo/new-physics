# CLOSED · An exact stopped decision frontier and a strict departure from its ideal endpoint

## Record check

[Design](DESIGN.md), [screen](bibliography/), [SC1271](../phase-1271-stopped-charge-frontier/FINAL-MEMO.md), [DG1266](../phase-1266-dynamic-gram-rigidity/FINAL-MEMO.md). Keep the calibrated relative rail total, normalized squared error, n survivors, positive reference amplitudes r_l, equatorial phase and invariant operations. Allow storage of all probes and a terminal collective decision. There is one irreversible report (time i and real estimate h in centered normalized units) by M≤n. Other classical decisions may remain private. Write P_j for fair binomial masses of size j. Use zero for invalid combinatorial indices.

## SP1272A · PROVED · Exact finite minimax reduction

Let A_i(l,k;dh) be nonnegative stop measures at prefix weight k and reference index l. Start with b_0(l,0)=1. Impose the linear constraints

    u_i(l,k)=b_i(l,k)−∫ A_i(l,k;dh) ≥ 0,    u_M=0,
    b_{i+1}(l,k)=(1−k/(i+1))u_i(l,k)+k/(i+1)u_i(l,k−1).

Terms of zero coefficient are omitted. For a full weight J define the probability law on the disjoint union of report spaces by

    F_{l,J}(i,dh)=Σ_k C(i,k) C(n−i,J−k)/C(n,J) · A_i(l,k;dh).

The two costs are

    C(A)=Σ_{i,l,k} r_l² P_i(k) ∫ (h−(l+k−i/2)/√n)² A_i(l,k;dh),
    E(A)=Σ_{l,J} r_l r_{l+1} √(P_n(J)P_n(J−1))
                    · ||√F_{l,J}−√F_{l+1,J−1}||²₂.

Use feasible adjacent edges and any common dominating measure. At a feasible charge budget C₀ the minimum worst-case chord risk is exactly the unrestricted collective risk plus min E(A) subject to C(A)≤C₀ and the linear constraints. This is convex in the measures since the geometric mean is concave.

Necessity. Take the diagonal entries of the stopped effects on |l,D_i(k)⟩, including the probabilities of surviving earlier tests in the effects. The aggregated continuation effect before the next probe is the previous remaining effect tensored with identity. Expanding the next symmetric vector over its last bit gives precisely the b recursion, as that bit removes cross terms. The same suffix expansion gives F, including normalization. SC1271 calibration gives C. For phase risk integrate over the uniform phase. Only adjacent harmonics at equal total contribute. On each stopped report the magnitude of the terminal first harmonic between the two inputs is at most the product of their branch norms by dilation and Cauchy-Schwarz, giving E as a lower bound on excess, as in DG1266. Worst risk dominates this average.

Sufficiency. Keep all past inputs coherently. At each step the surviving map takes each prefix basis vector |l,D_i(k)⟩ to an orthogonal vector of squared norm b_i(l,k) in its own charge sector. This holds initially. For each nonzero direction split with square-root amplitudes for A_i/b_i and u_i/b_i, retaining the direction. This instrument acts within charge sectors, extends on the unused complement and uses no measurement of l or k. Tensor the continuation with the next bit. Orthogonality persists since equal last bits require the previous labels to match, and the squared norms satisfy the stated recursion. After stopping keep the untouched suffix. At fixed total and report the full-layer images for distinct l are orthogonal because the prefix labels include l. Their norms are the roots of the F densities. A Fourier phase POVM on their normalized directions, indexed by J, aligns every adjacent overlap simultaneously. Missing directions have zero weight. The resulting risk is independent of phase by covariance and attains the bound. The construction may require large coherent memory.

Existence. Clip h to the compact range of all target values. This reduces charge cost and cannot increase root distance by Cauchy-Schwarz. At each i dominate the vector measure by the sum of its components. Its density vector lies in a finite simplex. On the product of that simplex and the compact report interval preserve the integrals of the component masses, the charge integrand and the contribution to E at i. These functions are continuous, including at zero. Their normalized integral belongs to the convex hull of the compact image, so by finite-dimensional convex combination reduction at most d(i+1)+3 atoms suffice per nonempty time. Merging duplicate h values can only help. Equivalently minimize with separately tagged atoms first, a compact finite parameter problem with continuous costs, then merge. This proves existence even for continuous initial reports.

## SP1272B · PROVED · A tilted observable with explicit asymptotic price

Now M=floor(αn), 0<α<1, c=1−α, sine reference d/√n→D>0. Fix 0≤β≤c and σ>0. At M report from the observation

    U=(k−M/2)/√n + (M/n+β)l/√n + σG

with independent standard normal G, implemented by the square-root instrument above. The later phase decoder may retain U. Put v=αc/4. The exact excess for the full U record satisfies

    lim n E = β²/[4(v+σ²)].

Proof. Compare adjacent layers (l,J),(l+1,J−1). Delete a uniformly chosen one from a uniform J-subset. Given k, the prefix loses a bit I with probability k/J. Thus coupled noiseless centers differ by (M/n+β−I)/√n. For any sequence with l/√n→q and (J−n/2)/√n→x finite, the first center tends in law to N(αx+(α+β)q,v). Indeed Stirling expansion of C(M,k)C(n−M,J−k)/C(n,J) at k=MJ/n+y√n gives (2πnv)^(−1/2) exp(−y²/(2v))(1+o(1)) uniformly on bounded y, by the quadratic entropy expansion at one half. The hypergeometric variance M(n−M)(J/n)(1−J/n)/(n−1) controls the remaining tails. Also k/J→α in probability.

Let f_n,g_n be the two smoothed densities. Both converge locally uniformly to the normal density f of the indicated mean and variance v+σ². Taylor expansion of the Gaussian kernel with bounded second derivative gives √n(g_n−f_n)→−β f' locally uniformly, since the conditional mean of I tends to α. Hence n times the squared root difference integrates on compacts to the integral of β² f'²/(4f). For tails use pointwise convexity of squared root difference under the coupling. For two kernels separated by h, the squared difference of their roots is bounded by h² times the average squared root derivative along their joining segment by Cauchy-Schwarz. Here nh²≤4. The squared root derivative is integrable and the centers tight, giving uniform tail control and also a global bound depending only on σ for all edges. The normal integral gives the displayed coefficient. The sequential argument is uniform on compact scaled central ranges. Binomial tail concentration, Cauchy-Schwarz and total edge weight tending to one finish the sum.

## SP1272C · PROVED · No positive threshold for improving charge precision

Let Q have the sine density of SC1271, X independent normal of variance α/4, Z=Q+X. Use the limiting posterior mean of Z given (α+β)Q+X+σG as the charge report. This is a continuous function with at most linear growth by Gaussian regression and bounded Q. Joint convergence and uniformly bounded fourth moments give convergence of normalized charge risk to its Gaussian-experiment value. As σ decreases to zero this value tends to

    C_β=(c−β)² mmse(Q | (α+β)Q+X),

where mmse denotes expected posterior variance. Indeed adding noise cannot improve the error and applying the noiseless continuous posterior mean to the noisy variable attains the limit by dominated convergence. A diagonal choice σ→0 sufficiently slowly after n grows realizes simultaneously C_β and scaled phase excess β²/(αc). These are limits, not finite shot guarantees.

The posterior variance factor is nonincreasing in β: scale the larger signal coefficient down and add independent Gaussian noise to restore the original variance. Therefore C_β≤(1−β/c)² V_α with V_α from SC1271. For any fixed allowed scaled excess ε>0, choosing β=min(c,√(αcε)) gives

    lim charge risk ≤ V_α [max(0,1−√(αε/c))]².

In particular every positive allowance improves the ideal endpoint strictly. At β=c the normalized charge error tends to zero at scaled excess c/α. This does not assert exact identification of the integer charge. The square-root improvement is achievable. Its optimality for intermediate ε remains OPEN.

## Scope

The variational formula allows adaptive stopping. The explicit interior curve uses a deterministic deadline and unrestricted coherent retention. Neither an electron-device bandwidth bound nor universal priority follows. Next seek a matching converse at zero normalized error or an improvement by nonlinear encoding. The [checks](checks/stopping.py) cover finite mass conservation, deletion and bridge variance identities.

## SP1272D · PROVED · Matching converse at vanishing normalized error

Post-design endpoint test. Even adaptive stopping cannot achieve vanishing normalized charge error with liminf scaled phase excess below c/α.

For fixed l,J, the law F is realizable by drawing a uniform J-subset and stopping its cumulative count k_i with hazard A_i(l,k_i;dh)/b_i(l,k_i), arbitrary on unreachable states. Conditional on k_i and before checking survival, all arrangements of those k_i ones in the prefix are uniform. Thus survival conditional on k_i obeys precisely the b recursion by removing the last bit. This auxiliary classical representation is used only for the stopped likelihood. The bridge variable

    M_i=(k_i−iJ/n)/(√n (1−i/n))

is a martingale through the deadline, also with the independent stopping coins, by the next-bit probability (J−k_i)/(n−i). It starts at zero. Its stopped second moment is at most its deadline second moment

    [M/(n−M)] [n/(n−1)] (J/n)(1−J/n) ≤ α/(4c)+o(1).

Here M without subscript is the deadline. This follows by the finite population variance and orthogonality of martingale increments.

Write q=l/√n, t=(l+J−n/2)/√n, τ=i/n and define the report statistic Y=(h−τt)/(1−τ), common along each fixed-total line. Then Y−q=M_i+(h−Z_n)/(1−τ). With weights w_{l,J}=r_l² P_n(J), the weighted mean absolute conditional bias of Y−q tends to zero and its aggregate second moment is ≤α/(4c)+o(1) by vanishing charge error and the martingale estimate.

Choose a smooth cutoff 0≤χ(q,t)≤1 compactly supported in 0<q<D and bounded t. Write v_l=w_{l,J}χ(q,t) along each fixed total, δ=1/√n, and μ_l=E_{F_{l,J}}[Y−q]. Suppress the total index. Then

    Σ v_l ∫ (Y−q)(dF_{l+1}−dF_l) = δ Σ v_l + Σ (v_{l−1}−v_l) μ_l,

summing over lines and sites. The final sum is o(δ) since |v_{l−1}−v_l|≤Cχ δ w_{l,J} on the enlarged compact support by the sine and binomial ratios (Cχ denotes a cutoff-dependent constant). The sum of v_l converges to the limiting cutoff mass.

Factor the density difference into the difference and sum of square roots. By Cauchy-Schwarz the absolute left side is at most √E(A) times the square root of

    Σ [v_l²/√(w_l w_{l+1})] ∫ (Y−q)² (√F_{l+1}+√F_l)².

This quantity is ≤4[α/(4c)+o(1)] by the adjacent weight ratios tending uniformly to one on the support, the two-square bound and changing q to q+δ in the neighboring second moment (an o(1) aggregate change). Divide by δ and exhaust the limiting probability by compact cutoffs to get liminf n E(A)≥c/α. SP1272B–C attain equality. In particular the minimum total asymptotic chord coefficient at vanishing normalized error is π²/D²+1/α, including the reference term. Simply estimating phase from the prefix alone also explains this endpoint: a collective prefix Fourier measurement within its total sectors can record the exact total and ignore the suffix. The converse proves the later probes cannot lower that coefficient under the stated error constraint.
