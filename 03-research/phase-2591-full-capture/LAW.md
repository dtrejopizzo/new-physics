# The complete detected state and the price of the fifth electron
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TP2590](../phase-2590-triple-price/LAW.md), [ST2589](../phase-2589-sea-triangle/LAW.md), [HE2574B](../phase-2574-hidden-exchange/LAW.md). Reopen the discarded-branch result by including all gate outputs, even their internal packet labels.

## FC2591A · CONDITIONAL · Channel boundary
Keep the three-slot preparation of PT2587A, X then identity then Z on the independent sea as in ST2589D, and the offsets and phase drift of TP2590A. The common baseline and independent slot quarter-turns are averaged without a log. Model capture as the identical time projection and optional uniform transmission in each of the six orthogonal input banks A_i,B_i before any receiver action. Each one-electron spinor has capture probability η independent of label and path. Arbitrary collective operations after capture are allowed. Bath, rejected field and preparation record are inaccessible. No pre-gate re-encoding is included.

## FC2591B · PROVED · Orthogonal sectors
Per-bank particle number after tracing the lost field is a classical flag: the original number is one, so different captured numbers leave orthogonal lost sectors. In each slot the private quarter-turn removes every off-diagonal rail word except 10 versus 01. Losing either electron kills that coherence since the lost arms are orthogonal even after time restriction. With both captured the two odd histories have identical packet factors ordered by rail, independent of which source occupies the rail. Sorting by rail is an isometry on the odd subspace with a fixed fermionic sign adjustment. The label state then factors out even when truncation makes distinct bands nonorthogonal. Since the sea gate is frequency blind and draws are independent across slots, the same factorization holds in products of odd sectors.

Three mutually orthogonal types remain per slot:

* Q, probability w=η²/2: both captured and odd. The logical qubit survives.
* R, probability η−w: A captured but outside Q. The bit of A is readable; it is fair. This includes both even words and A alone.
* L, probability 1−η: A lost. Its bit is an unobserved fair bit, even given the entire B output. Indeed the diagonal input populations are independent fair bits for every pair of packet indices and the conditional B packet depends on B's bit alone. The loss probability for A is label independent. The bath trace can change coherences of the other slots, but B carries no extra conditioning data about A's bit.

These flags are independent across slots because their diagonal probabilities are unaffected by the controlled bath. R and L residual labels and populations, conditional on the indicated readable bits, carry no additional parameter dependence. In particular, the L averaging must be applied to the other slots' coherences, not replaced by a recorded bit.

After the common baseline average fewer than two Q slots cannot carry either angle. With Q on 0,1 and R on 2, a two-dimensional sector of relative weight 1/2 has radius x and sign determined by the recorded bit. With L on 2 the two signs cancel. Q on 0,2 gives radius y on the same relative weight for either R or L on 1. Q on 1,2 gives zero by ST2589D. The remaining QQQ sector is exactly TP2590B.

## FC2591C · PROVED · Full information and calibrated rates
In the notation of TP2590 the exact one-block symmetric score matrix is

    J_all = w³ D H⁻¹ D + (w²/2) diag((η−w)x²,(1−w)y²).

This follows by adding the conditional information of the orthogonal sectors, using angular information equal to squared radius for each active qubit. For standard and signal replicates with no differential drift the nuisance-adjusted Holevo functional is tr(W J_all⁻¹)/N. Indeed the real-basis scores on logical sectors have real Gram, and orthogonal parameter-independent flags and tensor factors preserve this property. Transporting phase scores to a common origin and projecting off common shifts gives N=nm/(n+m) exactly as in TP2590B. No finite-sample attainment of this functional is assumed.

Put P₁=w²η=η⁵/4 and P₂=w²=η⁴/4. In quadratic form order J_all lies between 1/2 and 2/3 times diag(P₁x²,P₂y²), using TP2590B's H bounds. For the 01 setting of TP2590C keep every captured A₂ and correct by its measured rail, whether or not B₂ survives. This uses P₁. The other setting is unchanged and uses P₂. Thus the same moment estimator and two-point test in TP2590C apply with these probabilities, even granting a collective measurement on all captured sectors for the lower bound. For d₁=x,d₂=y the summed minimax squared chord risk lies between 1/256 and 384 times

    Σ_i min(1, 1/(N P_i d_i²) + ε_i²).

In particular the fifth power is necessary and sufficient at fixed nonzero x for phase one in this capture model. It describes information order, not a threshold below which signals vanish.

## FC2591D · NUMERICAL · Check
[Control](checks/control.py) enumerates all 64 survival patterns and 64 diagonal path patterns for each test efficiency and checks sector weights, including fair cancellation when A₂ is lost. The exact matrix difference from TP2590B is w²(η−w)x²/2 in entry 11 only.

## FC2591E · NO-GO · Singular sensitivity to gate detuning
Change just U₀ to exp(iτ)Z on the two selected bath modes. This is a phase per occupied mode, so its exterior lift is not a scalar. For 01 the odd bath terms still cancel after averaging the slot-2 bit: Z and XZX are opposite on the one-particle sector. Vacuum and double now give mean p(1−p)(1−exp(2iτ)), nonzero for τ outside π times the integers. The 02 mean is p(1−p)(1+exp(2iτ)); 12 stays zero. Thus a small fixed nonzero detuning makes the 01 edge visible with just two Q slots. For L on slot 2 the angular information contribution becomes w²(1−η)b² times the squared modulus of the 01 mean divided by two. R and Q on slot 2 contribute at most order η⁵ to this diagonal since their total relevant weight is w²η and the phase is generated by a single occupation projector (quantum information ≤ four times variance ≤1). At fixed p,a and small detuning the crossover is therefore at τ² of order η: the R contribution remains bounded below by a positive multiple of η⁵ for small η by continuity of the nonzero conditional contrasts. The fourth power returns for fixed detuning. This perturbation tests model specificity; an uncalibrated change between groups can also bias the phase.

## FC2591F · NUMERICAL · Replay
All arithmetic tests use exact fractions. Pre-capture control, a dynamical shared transport sea and priority remain open.
