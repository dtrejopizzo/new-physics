# The price of a preassigned multiscale schedule
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [RF2457](../phase-2457-replica-floor/LAW.md) with one procedure for the whole scale interval. Use [BR2456](../phase-2456-blind-rate/LAW.md) for the finite readout groups.

## AP2458A · CONDITIONAL · Comparison
Keep RF2457A with fixed b>0, M=N, 0<s<1/2. Visibility pilots are separate, with no access to the signal control channel. No preliminary access beyond SC2450's center-only probe with the usual plus input. All remaining electronic settings are preassigned conditional on those data and independent randomness. Decoding may store qubits. Put a=s/(2s+1), h=3s+3/2, β=2s/h=4a/3 and T=NI. Fix 0<l<r<3/4. Over all admissible source, nuisance and channel sequences at a given N with N^l≤T≤N^r (including θ=π), the infimum over blind procedures of the supremum of
    T^β times expected squared pairing orbit loss
has order (log N)^β. This is a simultaneous normalized risk. A procedure told a constant-factor lower scale has bounded normalized risk by RF2457C since B=O(N^(−a)) and rβ<a.

## AP2458B · PROVED · Schedule and independent selector
Use a fixed fraction of trials for passive estimation of ηx as in ST2452E before efficiency division, with independent pilot normalization. Its squared orbit loss has expectation O(B). Write W for the squared norm of this estimate, R=‖x‖². Except on an event of probability ≤C B/R for R>0,
    η₀²R/4 ≤ W ≤ 4R.
Indeed norm error is at most orbit distance, and apply Markov at squared threshold η₀²R/4.

Use the replica calibration of RF2457B at every dyadic L from one through the first power of two ≥N. At each scale take equal group sizes n of order N/log N in the 87 groups of BR2456D, for example floor(N/(200(1+ceil(log₂ N)))) per group. These settings are fixed before observing W. In decoding select the smallest such L with L^(−2s)≤W/8, using the largest on failure. On the good event if R≥32η₀^(−2) N^(−2s), then
    R≥2L^(−2s),    L≤C R^(−1/(2s)).
Only the selected scale needs decoding. Conditional on the passive data its groups have their original laws. No electronic setting is reselected.

## AP2458C · PROVED · Upper bound
The single-scale proof of RF2457C with n trials per group bounds weighted efficiency error on the good event by
    C L^(3/2)/(n I √R) ≤ C (log N/T) R^(1−1/β).
It is also at most R by clipping. Splitting at R=(log N/T)^β gives a bound C(log N/T)^β. Failed norm selection costs O(B) by bounded efficiency error multiplied by R. Small R excluded in B costs O(N^(−2s)). Division of the passive estimate by the clipped selected efficiency costs at most a constant times passive loss plus weighted efficiency error, even though the estimates are dependent. This proves the upper claim.

## AP2458D · PROVED · Localized hard alternatives
Use disjoint orbital blocks m+1 through 2m with m powers of two, m≥2. Replace RF2457D's first clique by the full clique in one such block. Put L=m(m−1)/2. Since every edge now lies before shell index 4m², use pair probability r_m=(4m²)^(−2s)/64, single weight w_m=√r_m/m on each orbital and pairing amplitude √r_m/2 on the signed unit pair vector. This satisfies the original tail bound: for truncations below 4m² total squared mass is at most (4m²)^(−2s), and above it the tail vanishes. The uniform loss image, positivity and fixed-efficiency separation of RF2457D are unchanged in order. In particular separation squared is comparable to L^(−2s), and w_m³ is comparable to L^(−h).

Let P_m project onto the block on both copies. For a setting let Q project onto the retained input slots including any empty ancillas in the ambient space. For the noisy Y flag of RF2457D the conditional per-trial KL averaged over signs is at most
    C ρ² w_m³ tr(P_m Q).
Indeed for one click the bound RF2457E contains J, the sum of projected squared lengths in the two passive branches. Summing J over output slots gives twice this trace since both bases span Q. For three or more incident particles, retain one projected factor in RF2457D's triple estimate: annihilation on a unit slot f acts by P_m f on the supported input, so multilinearity gives an extra ‖P_m f‖² in the triple probability upon normalizing that projection. The moment argument there uses only bounded norms, requiring no orthogonality of normalized projections. Sum over triples of an orthonormal slot basis. The remaining zero-click change vanishes. This establishes the trace factor even for slots spread across many blocks.

## AP2458E · PROVED · Allocation lower bound
Choose interior exponents l<l'<r'<r. Keep blocks with N^(l')≤L^h≤N^(r'). There are K comparable to log N by geometric growth. On each such block set
    ρ_m²=c K L^h/N
for a sufficiently small fixed c>0. Eventually ρ_m≤1/4 and RF2457D gives T comparable to c K L^h, inside the required interval. The schedule law is common across blocks: the center is empty, the unshifted plus state gives a fair Y flag for all ρ_m, and pilot laws are identical. The two efficiencies within each comparison also leave those preliminary laws unchanged. No signal-channel label is supplied.

For every trial Σ_m tr(P_m Q)≤4 by orthogonality. Thus some block has expected total trace at most 4N/K. Reveal its signs after scheduling. By D the KL including this reveal is ≤C' c, since conditional KL adds and the flags are classical even with stored outputs. Choose c to make it ≤1/8. The two-point loss comparison in RF2457F forces worst squared risk at least a constant times L^(−2s). Multiplying by T^β gives at least a constant times K^β because hβ=2s. This proves A. The adversarial block may depend on the procedure and budget.

## AP2458F · PROVED · Scope
For s=1/8 the simultaneous price is (log N)^(2/15). The proof excludes a bounded normalized risk on any fixed positive-width polynomial interval inside (0,3/4) under A. It does not impose a logarithm on each fixed sequence or on schedules allowed general signal feedback. In particular the selector in B uses data only to interpret already collected records. With one additional signal-dependent scheduling decision, the logarithm can be removed from the upper bound. First collect the passive data of B. Choose its same L and spend all calibration groups at that L with n comparable to N. Independence of fresh trials conditional on W preserves the single-scale estimate. Replacing log N/T by 1/T in C gives O(B+T^(−β)) uniformly, without knowing T. This is a strict separation in simultaneous normalized performance. No adaptive minimax lower bound follows, since W can convey support information.

## AP2458G · NUMERICAL · Controls
[Exact checks](checks/control.py) test exponent cancellation, shell coverage, allocation and trace sharing on rational mixed slots. They do not certify a finite-budget asymptotic constant.
