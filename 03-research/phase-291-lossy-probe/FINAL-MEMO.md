# CLOSED · Loss can reveal hidden coherence

## Record check

[290-1](../phase-290-probe-rank/FINAL-MEMO.md) reopens with vacuum loss after the fixed passive row. [Search](bibliography/). Priority OPEN.

## LPR1 · PROVED · Two settings expose weighted occupations

Keep the bounded packet embedding of PRK2. In ordered modes e,1,2,3 use one source port mixed only with e, bath transmission s and source transmission t=1−s, both strictly positive. Apply independent vacuum losses before ideal terminal rotations. Detection probabilities d on e and d_i on the remaining modes are known and strictly between zero and one. Tomograph the unnormalized one-charge matrix for vacuum and occupied source. Pairwise real and imaginary superpositions suffice by polarization. All other events are pooled.

Write p(h,S) for the bath occupation probabilities with e occupation h and occupied complement subset S. Put q_i=1−d_i, Q_S=∏_{i in S} q_i. Both masses m_h=Σ_S Q_S p(h,S) and all first moments m_hi=Σ_{S containing i} Q_S p(h,S) are observable. Indeed the probabilities of e alone are the vector

    [[0,ds],[dt,d]] m

since two occupied splitter inputs fill both outputs. Those of i alone are

    (d_i/q_i) [[1,1−ds],[1−dt,1−d]] (m_0i,m_1i)^T.

These diagonal effects follow by independent thinning on the complement and charge conservation at the splitter. Determinants before the prefactor are −d²st in both cases. No bath number promise enters.

## LPR2 · PROVED · Exposed face and unique pair

Take a normalized target a|e1>+b|12>+c|23> with all three amplitudes nonzero. Even arbitrary number fluctuations cannot mimic this record with another density matrix.

Proof. Set (x,y,z)=(1/q_1,1/q_2,1/q_3), and i,j,k the three occupation bits. The weighted distribution Q_S p has known total expectation of f=x^i y^j z^k equal to one by normalization. Its expectation of any affine function of the bits separately for each h is also known by LPR1. For h=1 minorize f by

    x+(x+1)(i−1)−j−k.

Equality holds only at 100. For h=0 use ε=y(x−1)(z−1)/2 and minorant

    y−ε + [y(x−1)+ε]i + [y(z−1)+ε]k + (xyz+1)(j−1).

For j=0 this is strictly negative since its maximum is x y + y z − y + ε − xyz − 1 = −ε−1. For j=1 the gaps at 00,10,01,11 in (i,k) are ε,0,0,ε. The target saturates the combined minorant, forcing precisely the allowed support e1,12,23 by positivity, including removal of every off-support coherence. The moments now determine each population.

With vacuum input the transfer amplitudes are l=(√(ds),√d_1,√d_2,√d_3). Between wedges sharing orbital r the one-charge coherence for surviving orbitals u,v equals the input coherence times ±l_u l_v (1−l_r²), with sign from moving r last. This follows by expanding each creation operator into transmitted and orthogonal lost modes and tracing the lost particle. Disjoint wedges contribute nothing. Thus e versus 2 determines the e1,12 coherence and 1 versus 3 determines the 12,23 coherence. Each saturates the positive matrix Cauchy bound. All three Gram vectors must be collinear, fixing also the missing corner. This proves uniqueness. The pure target violates the [GW1](../phase-091-paired-mixture-witness/FINAL-MEMO.md) Gaussian Pfaffian identity since ac is nonzero. A pure state has no nontrivial convex decomposition. Hence the compact convex Gaussian image is strictly separated in record space.

## LPR3 · PROVED · Rank transition and controls

With uniform efficiency η strictly between zero and one, zero source coupling gives only η(1−η) times the one-body density for any two-particle input. In its natural orbital basis dephasing occupation strings preserves that density and yields a Slater mixture. Thus the minimum incident rank for existence is exactly one, versus two at perfect efficiency by PRK1–2. For unequal efficiencies LPR2 gives sufficiency only. If b vanishes the two disjoint wedges give the same records as their incoherent mixture in both settings because their complement occupations differ in three bits and the single-charge effects change at most two. The transition is singular as loss vanishes. A single survivor can then no longer reveal interference through a shared lost orbital. Loss precedes coarse graining, so this is no gain over full number-resolved access.

For the original two-direction score under uniform η the mean becomes η³ times PRK2. Indeed two filled B modes give zero signed imbalance after thinning and one gives η times its ideal spin. On A the no-count probability with one bath spinor w and source u is the determinant of the lost Gram matrix,
(1−ηs)(1−ηt)−η²st |〈w,u〉|². The other A sectors are spin independent by rotation symmetry. A and B effects conserve their respective charges. Averaging the random input signs removes the constant term, leaving exactly the claimed scaling.

[Exact checks](checks/loss.py) sample the minorants and determinant magnitudes. [Output](experiments/loss.txt).

## OPEN

Find an explicit separating score with calibration and finite-shot margins. Compactness alone gives no useful experimental budget. No claim about arbitrary classical simulators or an interacting source.
