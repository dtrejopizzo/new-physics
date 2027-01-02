# A passive mixing ratio for unrestricted pair populations
## Record check
[Design](DESIGN.md), [screen](bibliography/). Bypass [RF2473F](../phase-2473-reference-frames/LAW.md) by changing the physical exchange settings of [BT2468E](../phase-2468-band-training/LAW.md). Its balanced column used an extra population assumption. Here only the training bounds B–D of that proof are needed.

## AX2474A · CONDITIONAL · Statistical experiment
Keep the ordered continuum shell PA2420A, parity-invariant input states with at most two particles per copy, independent matched replica trials, unit efficiency, known visibility γ bounded below by a fixed positive constant, and [FD2460A](../phase-2460-feedback-depth/LAW.md) fixed informative flag experiment with passive settings available. Loss is squared ℓ² pairing error modulo one common phase. Allow three electronic batches. No restriction on clique T beyond the physical class. For fixed 0<s<1/2 set
    p=max(2s+2,4s+7/4), D=ceil(A N^(1/p)), ε=D^(−2s).
Use fixed sufficiently large A, D star coordinates and L=m(m−1)/2 clique coordinates with m minimal for L≥D. Thus m comparable to √D and
    D²/N ≤ C min(ε,√m ε²).
The second inequality follows from N≥cD^(4s+7/4). The proposed risk O(ε) is tested below and remains open.

## AX2474B · PROVED · Selection before changing mixers
Write x for the clique column and r=‖x‖². In batches one and two run BT2468B–D with this D. Those steps only need trace bounds, the cap, N≥cD² for marginal learning and m³/N≤Cε² for row fitting. In detail the band ceilings b_i obey Σk_i b_i≤11 and Σ1/(m b_i)≤1. Four Haar centers per band with partners from the same and lower bands give a row of mass at least r b_i Z in one band, with E(1/Z) bounded conditional on successful marginal learning for r>0. This follows by assigning each edge to its higher band and applying BT2468C's four independent lower tails. Each center uses order N/(m b_i) trials with quadratic variance O(m b_i), so the 32m-block fits have operator error ≤C b_i ε except with exponentially small failure in m. Select by fitted leading eigenvalue divided by ceiling. Rayleigh comparison twice gives a unit wedge h=u∧v, ceiling b≥1/m and
    A_h=|h*x|² ≥ b(r Z−C ε).
Both orbitals have occupation ≤b. Consequently t=h*Th≤b by event inclusion, regardless of the other occupied pair directions. Charge r when rZ≤2Cε or r=0.

## AX2474C · PROVED · Unequal mixing
For each fresh third-batch trial use a PA2420B sign wedge c=f∧g on rail one. On distinct rails mix the two corresponding orbital pairs with output annihilators
    (a_f+√w z b_u)/√(1+w), (a_g+√w z b_v)/√(1+w),
in the conjugate convention of RR2465D. Here z is a uniform cube root and w>0 is the reference to probe intensity ratio. These outputs remain orthonormal. For coincidence C_hit the score
    L (1+w)² z C_hit c /(γ w)
has conditional mean x conjugate(h*x). Indeed [RP2416B](../phase-2416-replica-pairing/LAW.md)'s second harmonic now carries w/(1+w)² instead of 1/4. Parity removes odd harmonics, phase averaging selects the exchange product and E cc*=I/L.
Averaging the raw probability over z and c bounds it by
    (1/L+w² t+C w b/m)/(1+w)².
The first two contributions are same-rail populations. The two split amplitudes cost at most twice their squared sum individually, each involving a reference occupation ≤b and an averaged random occupation ≤2/m. Thus for 0<w≤1 the squared norm second moment is at most
    C L² (1/(L w²)+t+b/(m w)).
This expression retains the entire inverse response cost. In particular simply attenuating the reference does not suppress t after rescaling.

## AX2474D · PROVED · Pointwise noise floor
Let p be the z-averaged coincidence probability at fixed c,h. With a=c*Tc and S≥0 the squared split amplitude averaged in the state,
    p=(a+w S+w² t)/(1+w)².
The raw second moment divided by L²/γ² equals
    (1+w)²(a/w²+S/w+t) ≥ a+4S+t.
At w=1 it is 4(a+S+t). Thus even oracle tuning per wedge gains at most a factor four on the raw moment. The conditional mean given c is independent of w, so the same comparison holds for raw projected moments by multiplication with any fixed squared projection. The reference term alone survives for every w. The tempting square-root balance from minimizing a/w+w t drops a factor (1+w)²/w in the second moment and is withdrawn here. No benchmark upper bound follows from that balance.

## AX2474E · PROVED · Adaptive ratios and unequal outputs
Even with separate positive ratios u,v on the two output ports the exchange response is g=√(uv)/((1+u)(1+v)). The same-rail probabilities sum to (a+uv t)/((1+u)(1+v)), and the split probability is nonnegative. Hence p/g²≥a+t. This holds conditionally on any past record when ratios are fixed before z. The fresh score still has the same mean. For independent fresh wedges and predictable ratios (possibly functions of the fresh wedge), centered score increments have zero conditional mean, hence are orthogonal in expectation across trials. For the ordinary mean over n trials the variance is at least
    (L² t/γ²−r A_h)/n.
The same reference floor holds for deterministic real averaging weights summing to one by Cauchy. This concerns the inverse-response coincidence score only.

## AX2474F · NO-GO · Even a matched reference can have large transverse fluctuation
Use an integer m large, D=m(m−1)/2, and put h=12, t=1/m, T=t hh*, x=√(t/4) h, remaining mass vacuum. The Schur cost is 1/4, and only slot two is occupied in the pairing profile. For s=1/8 we have ε comparable to m^(−1/2), so this first example has r<ε and cannot test a resolved signal. Replace it by the following family to test the desired uniform estimate.
Take t fixed at 1/4, r=√ε/16 and x=√r h. Vacuum mass 3/4 suffices and the ordered tail holds for large D. Use N comparable to D^(2s+2). Then r/ε diverges and the reference is exactly aligned. Projecting every score off h gives zero mean and retains a fraction 1−1/L of the reference floor by isotropy. Therefore the transverse variance of the ordinary mean divided by A_h=r is at least
    (1−1/L)L² t/(γ² N r) ≥ c ε/r,
which exceeds O(ε). More generally for any preselected wedge with A_h>0 on this state its population equals t A_h/r, so the same divided lower bound holds. This rules out the proposed uniform second-moment argument even for history-dependent ratios within the lift. It does not lower-bound normalized line risk or exclude other processed records. In fact NP2469 handles this aligned state. The unrestricted minimax question remains open.

## AX2474G · NUMERICAL · Controls
[Exact grids](checks/control.py) check response factors, both floor inequalities and the failed rate comparison. The next route should use measured neutral columns to cancel dominant directions before selection.
