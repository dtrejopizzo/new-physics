# Extracting phase through a correlated two-use channel
## Record check
[Design](DESIGN.md), [screen](bibliography/), [AG2567E](../phase-2567-adjoint-grid/LAW.md), [earlier controlled swap](../phase-2398-redundant-readout/LAW.md). Reopen reversal bias by leaving both physical loop words unchanged. Exchange one input's two rails, not the two uses.

## PT2568A · CONDITIONAL · Channel
Take two independent copies of one decoded dual-rail state with 2ρ_10=x=v exp(iφ), v>0. Use ordered disjoint mode pairs with one electron each, so local number-preserving rotations act as ordinary qubit gates (even operators on separate pairs commute). Apply X to precisely one copy, chosen uniformly. Pass through any fixed joint completely positive trace-preserving channel E, including correlated noise, with vacuum loss kept as a flag. Before E independently apply diag(1,i^k) on each path qubit for uniform k=0,...,3, undoing each phase after E or in the output measurement basis. Randomizations are private and E cannot depend on them except through the input state. The environment starts independent of the pair. Require trusted exchanges and axes. Use the same operation on independent pairs for the finite confidence calculation. This is a two-copy experiment, not a single-shot phase estimate.

## PT2568B · PROVED · Surviving transfer coefficient
Let u=10, w=01 and g=〈u|E(|u〉〈w|)|w〉. The independent phase averages retain only input matrix elements with digit differences (1,−1) in this output entry by character orthogonality modulo four. Only |u〉〈w| qualifies. Its input coefficient after swapping the second qubit is x²/4, after swapping the first it is conjugate(x²)/4. In the first case report four times the output entry, in the second report its complex conjugate with the same scaling. The combined expectation is

    Z = x² Re g.

Indeed g is the same in the two cases. With local Pauli measurements, 4ρ_out[u,w] equals the expectation of XX+YY+i(YX−XY), extending each Pauli by zero on erasures. Choose one summand of the desired component fairly and double its signed outcome. This uses compatible local measurements per pair. For any Kraus representation g is the scalar product of the diagonal amplitude vectors at w and u, so |g|≤√(P(u|u)P(w|w))≤1. Only the finite input and scored output compression is needed, even for a continuum environment.

## PT2568C · PROVED · Drift and memory
For a repeated independent identical one-use channel F, E=F tensor F, g=|〈1|F(|1〉〈0|)|0〉|² even with rail mixing. A common random F gives the average of these squares, which can be one for uniformly random common phase although the one-use averaged coherence is zero. For unequal random phase shifts α,β, Re g=E cos(α−β)≥1−E[(α−β)²]/2 for any real lifts. For coherent memory, let e_u,e_w be environment vectors in the correct output branches of an isometric dilation on inputs u,w. Then

    Re g = 1 − (loss_u + loss_w + ||e_u−e_w||²)/2,

where loss includes every wrong output and equals one minus the respective squared norm. This identity follows by polarization; it avoids a Markov assumption within the pair. In particular identical conditional bath operations on the two histories give unit transfer when leakage vanishes. Arbitrary repeatable inverse errors inside F are allowed. No positivity follows from identical nominal controls alone with memory.

## PT2568D · NUMERICAL · Signal-only confidence
Assume v≥.9 and Re g≥.8. Use 48000 pairs, 24000 per component of Z, and 4000 bypass signals split equally over X,Y with coherence x to fix the π alias. At component tolerances .06 and .10 respectively, joint failure is bounded by

    4 exp(−24000·.06²/8)+4 exp(−2000·.10²/2)<.000264.

This uses independent bounded scores of ranges four and two. As |Z|≥.648, disk tangency bounds the half-angle error modulo π by .066 rad. The bypass angle error is below .16 rad. Their sum is below π/2, so the nearest lift works. These 100000 decoded electrons exclude heralding, gates and timing costs. This guarantees an error radius, not optimal Fisher efficiency or advantage over a full bypass.

## PT2568E · NO-GO · Sign and control ambiguity
A deterministic extra π phase on just the first use gives g=−1; an equal mixture with identity gives g=0. At zero, the averaged pair statistic is blind. Unknown sign confounds φ with φ+π/2 in Z alone. Moreover if the trusted rail swap instead maps |0〉 to exp(iδ)|1〉 and |1〉 to |0〉, the swapped coherence is exp(iδ) conjugate(x). Both scored orientations then acquire exp(−iδ), indistinguishable in Z from shifting φ by −δ/2. The bypass remains informative. Thus moving the inversion outside the loop relocates a calibration requirement.

## PT2568F · NUMERICAL · Replay
[Controls](checks/control.py) test the charge selection, sign conventions, confidence and disk margins. Physical leakage and drift bounds have not been measured.
