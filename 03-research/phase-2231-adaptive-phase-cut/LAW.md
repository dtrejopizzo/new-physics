# One data-dependent role change defeats the predetermined-cut bound
## Record check
[Design](DESIGN.md), [screen](bibliography/), [shared noise and current model](../phase-2230-pilot-free-stream/LAW.md), [fixed-cut proof](../phase-2225-global-phase-stream/LAW.md). The initial ideal alternating X,Y design led to the stronger rotating implementation below during analysis. The latter uses the same pole and noise envelopes as PF2230, with additional feedback and longer accumulation. Only the latter is claimed here.

## AC2231A · CONDITIONAL · Experiment
Use PF2230A, including 100000 clock slots, independent conditional orbital trials, unknown constant angles λ+θ and λ, p in [3.8,4.2], g in [.95,1.05], and noise obeying the full-record projection bound. Allow a preassigned phase perturbation of magnitude at most δ radians at each active cell of either role. It rotates the incident phase, leaving the current gain, analyzer and clock unchanged. Thus simultaneous opposite drifts could differ by 2δ. No action changes the hidden path. Conditional on that path, potential charge and arrival sequences for each role can be generated independently before feedback, with electronics noise independent of both. This coupling has the required sequential output laws because no unchosen outcome is used.

After 64 empty startup slots take 333 blocks of 300 slots and leave the last 36 unused. Each block contains four empty rising slots, 288 active cells of one role, four empty falling slots and four decision slots without charge. Integrate with SC2228B's gate extended to this plateau and fixed weight F−4F′. Start in signal. Keep the first vector of length at least 109, then change to reference for the remaining blocks. Keep the first qualifying reference. Report the difference of these directions, or a fresh uniform angle if either is missing. There is at most one role change. No hidden flags or future data enter the decision. This assumes a comparator and role update within four slots and adequate accumulator capacity. Alternating two accumulator pairs allows reset during the following block. The calculation charges all blank slots.

## AC2231B · PROVED · Per-block bounds
Set m=144, w=π/32, d=w/2. For analysis divide by the common complex H of PF2230B. Its modulus lies between .93 and 1.071, the upper bound following from 1.05(1+.2w). Each normalized gate residual has norm at most .52 by the empty guard bound there. The squared filter norm is at most 296+16(π²/16+296w²)<352. Use

    W=2×352×.05²/.93²,    V=m+2m(.708d+d²)+W,
    b=.52+1.415mδ,        D=1/(2 sin w)<5.11.

For any unit direction, per-cell mean perturbation is bounded after projecting by δ times the absolute projected analyzer direction. The sum of these absolute factors in expectation is at most √(2m×m) by Cauchy–Schwarz and full rotations. Hence b covers drift and spill. The centered ideal projection plus scaled noise has proxy V by PF2230C. The second moment bound uses the possible time support and is unchanged by phase rotation. As in PF2230C a block with j transitions has mean within jD of its forward ray before drift and spill. Coupling the analyzer to steady operation costs at most 100000 exp(−31), using the chosen role at each step until the first mismatch.

## AC2231C · PROVED · Wrong accepted directions under stopping
Let h=109. At least one retained direction must be wrong by π/4 or more for circular contrast error at least π/2. A qualifying vector with this error requires a centered fluctuation in one of three directions (two transverse and one backward) of at least

    t_j=max(0,.707 h/1.071−b−5.11j).

For each block with j≤6 transitions bound its path mass by binom(299,j) times the stationary average of the alternating transition products, dropping stay factors, as in RA2226D. Sum those masses times 6 exp(−t_j²/(2V)) for the two potential roles, and add binom(299,7)/(9000³ 1000⁴) once for the first seven transitions. Multiply by 333 for the wrong-direction term. This union uses fixed potential outputs with bounded residuals. Conditioning a tail bound on the observed stopping time would not be justified with shared noise.

## AC2231D · PROVED · Joint failures of assigned bright blocks
For a wholly bright block the ideal forward mean before drift is at least .95m. Define

    t=.95m−h/.93−b,
    S=m−.95²m(1/2+(1−2d²)²/4)+4mδ+W,
    e=exp(−t²/(2(S+2t/3))).

Here t>0 in all certified cases. The squared means in PP2229E lose at most 2δ per trial because each mean changes by at most δ and both magnitudes are at most one. The second-moment upper bound remains m. For any specified r distinct wholly bright blocks assigned one specified role each, failure of every assigned forward test implies a total deficit at least rt. The same-role filters have disjoint supports. The two-channel Cauchy–Schwarz bound of PF2230C therefore gives total noise proxy at most rW, including shared noise. Independent charge fluctuations conditional on the path obey the Bernstein calculation in PP2229E. Thus the joint probability of the necessary deficits is at most e^r. The estimate does not assume that the actual choices are independent of those fluctuations.

## AC2231E · PROVED · The omitted bright block
Fix a path with J wholly bright blocks. If J≥1 and both roles were not acquired, one can omit one of these J blocks so that every earlier bright block failed its signal test and every later one failed its reference test. If the first acceptance is wholly bright, omit it. If acceptance is between bright blocks, omit its next bright block when available and otherwise the last one. With no acceptance omit the last. Each specified omission has probability bounded by D using only the necessary forward deficits, so nonacquisition costs at most J e^(J−1). Pay one when J=0. This union avoids any independence assumption on the electronics.

To average, introduce fictitious independent successes of probability 1−e on each wholly bright block. Probabilities of zero and exactly one such success are P₀=E[e^J] and P₁=(1−e)E[J e^(J−1)], interpreting the latter integrand as zero at J=0. Thus P₀+P₁/(1−e) upper bounds nonacquisition. For preceding brightness s the 300-step endpoint transition matrix M has bright column .1+(s−.1)(899/900)^300. A fictitious success necessarily ends bright and has probability T_s1(.999)^299(1−e), where T is the one-step chain. Subtract this column from M for the no-success matrix. Propagate row vectors for zero and one successes, adding the zero vector times the success matrix to the one-success update. Initialize at stationarity with no successes. Charge half the resulting nonacquisition upper bound for the independent uniform fallback, plus C and startup.

## AC2231F · PROVED · A lower bound surviving arbitrary causal role choices
At zero drift give the reader the complete path, with one role per cell, and even grant it the exact phase on any bright cell it uses. With at most one bright cell among all N slots it learns at most one of the independent uniform role angles under the GS2225B prior. The choice at that cell cannot depend on either angle through any earlier dark record. Thus worst-case half-circle risk is at least half the probability of at most one bright slot. With x=8999/9000 the bound is

    [.9 x^(N−1) + .0002 x^(N−2) + (N−2) 10^(−7) x^(N−3)] / 2.

The terms count no bright slot, one endpoint and one interior slot respectively. A flagged oracle with exact phase access reaches this outage bound by switching after the first bright cell and using the next, with uniform fallback. This oracle permits instantaneous switching. This is not an optimality proof for unflagged hardware.

## AC2231G · NO-GO · Failure of the fixed-cut extension
The fixed single-cut minimax lower bound above .003471 from GS2225B includes zero drift, hence also holds for the supremum over the allowed drifts. E and H give a causal single-cut upper bound strictly below it. The fixed-cut proof cannot be invoked after conditioning on a cut selected from observations. Consequently the earlier fixed-cut comparison alone does not establish an advantage of repeated interleaving against feedback. Even at zero drift two upper bounds cannot order the true risks of the two receivers.

## AC2231H · NUMERICAL · Certificate
[Code](checks/control.py) uses outward rational arithmetic from PF2230H, rounding the fictitious success down for the subtracted column and rounding the no-success matrix up. The positive one-success source uses a separate upward endpoint. A preliminary computation reused the lower endpoint there and has been superseded. [Output](experiments/control.txt) lists e, nonacquisition bound, wrong directions, subtotal and risk with startup. Zero drift gives an upper risk below .001748. The .015 radian per-cell envelope gives below .003216. At .02 radians the upper bound overlaps the fixed-cut floor, leaving that comparison open. The oracle floor exceeds .00000679. No experimental validation or priority claim.
