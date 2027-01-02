# Stacked contractions with separate noise control
## Record check
[Design](DESIGN.md), [search](bibliography/). Reopen [CA2475F](../phase-2475-contraction-area/LAW.md) with independent centers and a common coefficient vector. A lower bound on the stacked frame alone would allow cancellation of large individual energies.

## ST2476A · CONDITIONAL · Class and target
Keep CA2475A's continuum experiment, ordering, cap, visibility floor, known channel and unit efficiency. Allow T=S+E with positive summands, rank S≤q for any fixed known positive integer q and tr E≤C ε. Write μ=‖M‖ for its full clique pair marginal norm. Set
    α=ε √(1+μ/δ),   δ=ε+1/m,   ε=D^(−2s).
The two-batch estimator does not use μ, α or the decomposition. We prove expected squared orbit loss O_q(α) with the same D and N as CA2475. Thus μ=O(δ) suffices for benchmark order. Constants may also depend on the fixed class and design constants.

## ST2476B · PROVED · Weighted frame fluctuation
Work on V=ran S, dimension d≤q, with projector Q. For an independent Haar center let B=√m J_u, C=Q B and G=C C* acting on V. In an orthonormal eigenbasis of bivectors F_a with eigenvalues λ_a, G_ab=m z* F_a* F_b z in CA2475B notation. Thus EG=2I. For A=F_a* F_b the same fourth moment gives
    E|G_ab−2 I_ab|²=(m tr(A*A)−|tr A|²)/(m+1) ≤ tr(A*A) ≤ 2 ‖F_a‖op² ≤ 4.
Since the contribution of the ath eigenpair to M has norm λ_a ‖F_a‖op²≤μ, summing yields
    E‖G−2I‖_F²≤4q²,    E‖√S(G−2I)‖_F²≤2q² μ.
These estimates do not divide by small eigenvalues.

Take k=ceil(64q²) independent centers in a group. With probability ≥15/16 their average G differs from 2I by at most one in operator norm by independence and Markov. Simultaneously with probability at least 1/2 the following all hold, using a sufficiently large fixed C_q and union bounds on the preceding moments and the trace means 2 tr T, 2 tr E:
    I ≤ average G ≤ 3I,   max_i ‖√S(G_i−2I)‖ ≤ C_q √μ,
    max_i tr(B_i* T B_i) ≤ C_q,   max_i tr(B_i* E B_i) ≤ C_q ε.
Zero rank needs no synthesis. These are analytical success events.

## ST2476C · PROVED · First batch and stacked inverse
Repeat groups independently for j=1,...,ceil(log²(2D)), spending fixed multiples of N/(k j²) per center in batch one. Use CA2475C's median fit of H_i=B_i* T B_i with rank constraint q instead of two. The feasible comparison B_i* S B_i has rank ≤q. The same quadratic variance O_q(m²) gives error O_q(j ε) simultaneously in a good group outside exponentially small probability in m. Let P_i retain q fitted eigenvectors including zero completions (for large m). Thus
    ‖√S C_i(I−P_i)‖² ≤ C_q j ε.
Write D_i=C_i P_i C_i*, Dbar=average D_i on V. The frame bound gives ‖C_i‖≤√(3k), so
    ‖√S(D_i−2I)‖ ≤ C_q(√μ+√(j ε)).
Furthermore √S Dbar √S ≥ S−C_q j ε I by subtracting the omitted positive terms from the average frame. Crucially, the last inequality alone does not bound the cost of lifting the individual columns.

## ST2476D · PROVED · Common coefficients
Let L map the direct sum of partner spaces to V with blocks √S C_i P_i/√k. Then LL*=√S Dbar √S. As in CA2475D write x=√S a+√E b with combined squared coefficient norm ≤1. Let R project onto eigenvalues of S larger than 2C_q j α, increasing C_q to dominate C. Then RLL*R≥R S R/2 on R. Choose
    y=(RLL*R)^+ R a,    w=√S R y,    v_i=P_i C_i* w/√k.
These are proof coefficients only. With v=L* R y, we have RLv=Ra and ‖v‖²=⟨Ra,y⟩≤C/(j α). Also ‖w‖²≤2‖v‖² by the compression inequality. Empty R gives zero coefficients. Since Dbar≤3I, ‖(I−R)L‖²≤C_q j α and ‖Lv‖≤C_q. Hence
    ‖x−Σ_i T B_i v_i/√k‖² ≤ C_q j α.
Indeed √S(a−Lv) lies on the low spectrum with this squared bound. The E columns cost at most C_q ε²‖v‖² by B and ‖E‖≤C ε, and the remaining √E b costs O(ε).

For noise, Lv=√S Dbar w. By C each √S(D_i−Dbar) has norm O_q(√μ+√(j ε)). Subtract the average before squaring to obtain
    Σ_i v_i* H_i v_i ≤ C_q [1+(μ+j ε)/(j α)].
Here the S terms are precisely the average of ‖√S D_i w‖² and the E terms sum to O_q(ε ‖v‖²). This controls independent errors even under cancellation of large components.

## ST2476E · PROVED · Second batch and risk
For each fitted axis e in P_i estimate T B_i e with fresh NP2469C trials of order N/(k q j²). The CA2475E argument gives conditional squared error
    C_q j² (D²/N) (e*H_i e + μ + 1/m).
The mixed terms involve only the pair marginal because all polarization orbitals stay inside the clique. Diagonal weighting in the fitted eigenbasis differs from v_i*H_i v_i by at most O_q(j ε ‖v_i‖²), comparing both to the fitted matrix. By squared triangle over fixed kq and D the conditional synthesis noise is at most
    C_q j² (ε²/δ) [1+(μ+δ+j ε)/(j α)] ≤ C'_q j² α
since α²=ε²(μ+δ)/δ. Projecting onto all observed columns costs no more than using those proof coefficients. Charge the first good group as in CA2475E. Success probability per independent group is bounded below, so geometric summation costs O_q(α) and total failure is negligible. All trial fractions fit by summability of 1/j².
Concurrent independent PA2420C validation on the O_q(log² D) span, reduction to one line, RL2464 star estimation and RR2465E joint validation add O_q(ε) exactly as in CA2475E. The FD2460 star family has T=0. Consequently for μ≤C δ the two-batch minimax order is ε, also optimal with sequential feedback when s≤1/4. For concentrated marginals only the stated upper bound is claimed.

## ST2476F · NO-GO · The fluctuation estimate cannot ignore concentration
Take S=T=|12⟩⟨12|/4 and remaining vacuum with zero pairing. Here μ=1/4. For its single eigenvector G=m(|z₁|²+|z₂|²) and E|G−2|²=2(m−2)/(m+1). Thus the weighted second moment tends to 1/2, excluding an O(δ) replacement uniformly. This tests B only. The true risk on the example need not pay that cost. Unbounded effective rank and the sharp price of concentrated marginals remain open.

## ST2476G · NUMERICAL · Controls
[Exact grids](checks/control.py) check moment arithmetic, group budgets and the noise balance. The continuum rate relies on the proof above. Independent priority remains open.
