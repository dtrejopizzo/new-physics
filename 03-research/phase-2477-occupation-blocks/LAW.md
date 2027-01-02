# Occupation blocks remove the marginal penalty at fixed rank
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [ST2476F](../phase-2476-stacked-contractions/LAW.md) by estimating occupations before contracting. The extra batch changes the comparison class. Use [BT2468B](../phase-2468-band-training/LAW.md)'s marginal measurement and [NP2469C](../phase-2469-neutral-pairs/LAW.md)'s polarization.

## OB2477A · CONDITIONAL · Experiment
Keep ST2476A's combined ordered continuum shell, two-particle cap per copy, independent trials, unit efficiency, known visibility bounded below and FD2460 fixed informative flag with passive alternatives. Allow three batches. On the retained clique assume T=S+E with both positive, rank S≤q fixed and known as an upper bound, tr E≤C ε. There is no marginal or spectral ratio condition. Keep D comparable to N^(1/max(4s+3/2,2s+2)), 0<s<1/2, ε=D^(−2s), m comparable to √D. We use
    m³/N ≤ C ε²,    m⁴/N ≤ C ε.
We prove squared orbit risk O_q(ε).

## OB2477B · PROVED · Orthogonal allocation
Use OB2466B's batch-one fit of the one-particle clique density R to operator error 1/m with exponentially small failure. Sort the fitted eigenbasis by decreasing occupation. For k=1,2,4,...≤m take ranks k through min(2k−1,m). Write d for their count, U for that band and W for all ranks from k onwards, n=dim W. Then R on W has norm ≤2/k+1/m≤3/d by fitted trace. Discard n=1. Assign to this block all edges from U to W, counting internal edges once. These coordinate spaces partition the clique orthogonally. Compress T,S,E,x to each such space (x by projection), writing the same letters locally. Thus xx*≤T, ranks do not increase, and the local traces e=tr E sum to at most C ε. Off-block coherences do not enter pair populations supported on a single block.
Put t=d/m, weight w=t^(1/4), local tolerance a=ε w+e. The sum of w is bounded by a geometric series plus one truncated block. Thus Σa=O(ε). No estimator uses e.

## OB2477C · PROVED · One frame for internal and crossing edges
For a Haar unit u in U take B=√d J_u Z on W perpendicular to u, with J_u v=u∧v and Z multiplying internal partners by 1/√2 and external ones by one. Then E BB*=I on the block by counting the two possible internal contractions and one external contraction. Let Q project onto V=ran S, C_i=Q B_i for independent centers and G_i=C_i C_i* on V. For an eigenvector F_b of S, the scaled contraction B*F_b is √d A_b conjugate(u), where A_b is its skew contraction matrix restricted to center columns in U, partner rows in W and weighted by Z (extend Z on all U by the same scalar). Its squared Frobenius norm is one. Moreover λ_b ‖A_b‖²≤3/d in operator norm. Indeed for any center the unweighted contraction against S is bounded in trace by that against T, at most the center occupation because every such wedge lies in the block. The Haar moment in ST2476B now yields
    E‖G_i−I‖_F²≤q²,    E‖√S(G_i−I)‖_F²≤3q²/d
by bounding each entry variance by ‖A_b* A_c‖_F²≤‖A_b‖². Use h=64q² independent centers per group. With probability bounded below uniformly, the average G is between I/2 and 2I, every weighted deviation is O_q(1/√d) and tr(B_i*E B_i)≤C_q e. This follows by Markov and a union bound as in ST2476B since E tr(B*E B)=e. Also tr H_i≤3 for H_i=B_i* T B_i by the occupation bound.

## OB2477D · PROVED · Row training and synthesis
Repeat groups for j=1 through ceil(log²(2D)). Per center allocate a fixed small multiple of Nw/(h j²) trials in batch two. RF2473B applied to the unweighted row with trace ≤3/d has quadratic variance O(m/d). Conjugate its score by Z and multiply by d, giving O(md). The rank-q median fit with 32m blocks therefore has error
    O_q(j √(m²d/(Nw))+e) ≤ O_q(j a)
on good centers except with exponentially small probability. Indeed √(t/w)≤w, and B_i* S B_i is feasible with bias O_q(e). Keep the fitted axes up to q, completing zeros or taking the whole partner space if smaller. Let P_i denote their projector.
For clarity the ST2476C–D argument with this normalization is as follows. D_i=C_i P_i C_i*, and L has blocks √S C_i P_i/√h. Omitted row energy is O_q(j a), so LL*≥S/2−C_q j a I. Also ‖C_i‖≤√(2h) and ‖√S(D_i−I)‖≤C_q(1/√d+√(j a)). Write x=√S f+√E g with combined coefficient norm ≤1 by the vacuum minor. For R' projecting onto S eigenvalues above 4C_q j a, set
    y=(R'LL*R')^+ R'f,    z=√S R'y,    v_i=P_i C_i* z/√h.
Compression dominates R'SR'/4. Thus R'Lv=R'f, ‖z‖²≤4‖v‖²≤C_q/(j a), and ‖Lv‖≤C_q since the low part of L has squared norm O_q(j a). The low part of √S(f−Lv) costs O_q(j a) squared, and the E columns cost O_q(e²‖v‖²). Consequently
    ‖x−Σ T B_i v_i/√h‖²≤C_q j a,
    Σ v_i* H_i v_i≤C_q(1+1/(d j a)).
For the second bound subtract the average Lv of √S D_i z from each term before squaring, using the weighted deviations and the E trace control. These are analytical coefficients only.

## OB2477E · PROVED · Local lift pays for concentration
For each fitted axis p use h₀=J_u Zp. Draw c=f∧g from a uniformly chosen basis edge in the block, oriented with f in U. Write l for the number of edges, at most dm. Apply NP2469C with c,h₀ and factor l to estimate T h₀, then multiply by √d. The Gram determinant score remains valid for the shortened partner Zp since its norm is ≤1. Every term in (f+zu)∧(g+z' Zp) is in the block. Uniform c has second moment I/l. After phase averaging the random term costs ≤1/l, the reference term p*H_i p/d. Each mixed population averages to O(1/d²). Indeed each endpoint has maximal atom ≤n/l≤4/d since l=d(n−(d+1)/2) and n≥2. Summing populations over the varying endpoint costs at most the fixed orbital occupation ≤3/d, also for nonorthogonal partners by antisymmetry. Since l≥d²/4, the second moment is at most
    C l² (p*H_i p+1/d).
With a fixed small multiple of Nw/(h q j²) fresh batch-three trials per axis, diagonal weighting as in ST2476E and D give synthesis noise at most
    C_q j² (dm)²/(Nw) [1+1/(d j a)] ≤ C'_q j² a.
Indeed the first term without j² is O(ε t²/w) and the second O(ε² t/(w a)), both O(a) since t≤w³ and a≥εw. All allocations fit by summability, with integer rounding harmless as w≥m^(−1/4). The first good group in each block has geometric survival, so expected missed squared mass per block is O_q(a) plus exponentially small failure in log² D. Project onto the union of all columns, summing by orthogonality. Independent concurrent PA2420C validation on this O_q(log³ D) span costs O_q(log³ D √(D/N))=O_q(ε). Keep one line and combine with concurrent RL2464 star estimation and fresh RR2465E validation. Clipping handles failures. This proves A. The FD2460 star lower family matches even sequentially for s≤1/4. For larger s no three-batch optimality is inferred.

## OB2477F · NO-GO · Scope
The cap does not imply a fixed-rank approximation. On all L clique determinants give T=I/(2L), remaining vacuum and x=0. Any positive rank-q subtraction leaving positive remainder leaves trace at least (L−q)/(2L) by compression to its kernel. The shell holds trivially. This tests the assumption only. Diffuse neutral populations could require a different residual norm.

## OB2477G · NUMERICAL · Controls
[Exact checks](checks/control.py) test block counting, endpoint bounds and the summable rate inequalities on finite grids. Independent priority is open.
