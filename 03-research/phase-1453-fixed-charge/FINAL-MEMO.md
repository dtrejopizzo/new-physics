# CLOSED · A fixed-charge contrast with a common encoder
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1452-3](../phase-1452-hidden-reference/FINAL-MEMO.md). Retain its continuum chiral source, two lines, half emission, equal collection η=4/5, continuous prior and initial register density (I+tG_j)/16. The source and bath are independent. No cross-trial joint quantum processing or access to lost ports. Compare one fair phase sign shared by all pairs with a fresh independent fair sign per pair. Both have precisely one incident bath electron per (e_i,c_i), identical joint input occupation statistics in those rails, identical one-body matrices and equal expected line energy. This does not equate output count distributions, bath entropy or preparation work.

## FC1453A · PROVED · Exact unrestricted independent-sign benchmark
Averaging each pair independently gives a diagonal mixture of 10 and 01. Thus bypass counts after loss are classical flags even for unrestricted measurement: the entire joint state is block diagonal in them. Conditional on a flag click (probability 2/5) the residual rail is empty. Otherwise it is filled with probability 5/6. With source slot empty the signal click probability p is respectively 0 or 1/3. Occupied input raises either probability by δ=2/5 by one-body transfer. Flags are independent across rails and independent of t.

Fix j. Its G_j is a phase-weighted perfect matching of the 16 original slots with no diagonal. Conditional on flags the central density is diagonal. For any matched pair i,l write p,r for their empty-source click probabilities. For spectator counts let P be the product probability with all spectators empty at source and H the sum of the 14 likelihood ratios for inserting the source electron at each spectator. On the two words with these spectators and endpoint counts 10 and 01 the sum of central probabilities is P D/16, where

    D = (p+δ)(1−r)+p(1−r−δ)+Hp(1−r)
      + (r+δ)(1−p)+r(1−p−δ)+Hr(1−p).

Indeed the source electron is uniform at the center. Spectator words of zero baseline probability carry no derivative for this edge. The off-diagonal tangent between these words has magnitude δP/16. To see this, order the two endpoint rails first in Fock space. Spectators factor for this even transfer since only the endpoints differ in the input matrix unit. Independent rail phase covariance requires one endpoint raising and the other lowering, leaving a single matrix unit. Its coefficient follows by evaluating the cross one-body observable, which multiplies the input coherence by ηλ=δ. Restoring the order can only change a sign. Other edges never contribute to this matrix element.

For diagonal central eigenvalues d_x the symmetric logarithmic derivative has entries 2ρ'_{xy}/(d_x+d_y) on positive denominators, zero otherwise by two-sided positivity. Cauchy on each POVM effect bounds classical Fisher by its central second moment, attained by the spectral measurement. Thus each unordered pair of words contributes 4|ρ'_{xy}|²/(d_x+d_y) even where different edges share vertices. Averaging the eight equal edge sums gives exactly

    F_ind = 2δ² E[1/D].

The spectator likelihood ratio takes values 3/5, 2/5, 11/5 with respective probabilities 2/5, 2/5, 1/5 (flag click, no flag without signal click, no flag with signal click). This is the baseline law, not the actual central experiment. The [multinomial calculation](checks/local.py) yields F_ind < 0.113487. All 32 modes may be retained until j is announced. This upper bound also applies to every smaller memory.

## FC1453B · PROVED · Causal common-sign protocol
First use the eight-pilot strategy of 1452. Its only first-block statistic is the vacuum event, invariant under the disclosed basis rotation. It can therefore be measured in the original rail order. Use the inferred sign to mix the remaining pairs before storing eight selected modes. The resulting information exceeds 1.16 F_ind.

Post-design improvement: take the first k slots in the original temporal order with 1≤k≤4. They all have a₀=0 so no two are matched for any question. Mix each with its bypass using the plus guess of 1452 and infer minus iff any pilot clicks. Apply this sign to every remaining pair as it arrives, retaining one combined port per pair and discarding the orthogonal output. The pilot event may be computed by streaming counts. No j is used. Uniform loss commutes with each rotation. At disclosure discard the k matching partners of the pilots and measure the remaining n=16−2k ports in the signed matching eigenbasis. Report S equal to the sign on a lone click and zero otherwise. For k=2 this uses 14 delayed modes plus free classical control. It fits the same 16-mode cap, and granting twice that cap to the independent-sign side only strengthens the comparison. Both lines must be accessible at input. Assume the control decision fits the gap or use a longer common gap between slots, maintaining equally spaced translations.

For each j the retained edges form an invariant subspace. The pilot and discarded mates have zero diagonal signal tangent. Coherences between them cannot affect the joint counts: conditional on bath sign the occupied graph is invariant under the same rotation on both rail families and each index undergoes a separate number-conserving mixing. Rotate only the retained edges into the eigenbasis. Number effects are then diagonal on the source indices by independent simultaneous rail phase symmetry. Hence the entering electron is effectively in the pilots, mates or retained edges with probabilities k/16,k/16,n/16. Only the last case carries a slope.

Write d=4/15 and g=8/15 for source and wrong-sign bath click contributions. For an electron outside the pilots the error probability is w=(1−g)^k/2. Inside it is w₀=[d+(1−g−d)(1−g)^(k−1)]/2. With M(n) the probability of one hit in n independent trials of probability g, the balanced signs give E S=tL and E S²=R with

    L=(n/16)d[1−w+w(1−g)^(n−2)],
    R=(n/16)[(1−w)d+w((g+d)(1−g)^(n−1)+(1−g−d)M(n−1))]
      +(k/16)(w+w₀)M(n).

The wrong-sign slope subtracts a competing lone-click probability from the source-index probability as in 1452 B. The ternary Fisher information L²/R for k=2 exceeds 0.178128 and 1.569 F_ind. One pilot gives a slightly larger value in the [receipt](experiments/local.txt). No global optimization claim. The same ratio holds as a lower bound on optimal continuous quadratic improvement by posterior scoring.

## FC1453C · CONDITIONAL · Nominal finite-shot separation
Post-design choose k=2, report z=S/3 and freeze threshold mean W=2tz−z² above 0.016 before observations. Use 100000 fresh trials under the exact model, perfect storage and known wiring. The [1452 C](../phase-1452-hidden-reference/FINAL-MEMO.md) moment bounds apply with F_ind replacing the signal ceiling and the present L,R. The independent-sign side may use arbitrary clipped reports and classical history. At exponential parameter 0.1 the false positive exponent exceeds 19 and false negative exponent exceeds 22 by [rational evaluation](experiments/local.txt). This is not an experimental calibration. The pilot cost is included in every trial.

The common state is a mixture of Slater determinants and the readout admits classical simulation. Neither contextuality nor advantage over every bath with identical one-body data follows. Next test phase drift and unknown response with paid calibration, or bound which correlations short of a common sign suffice. All gates OPEN.
