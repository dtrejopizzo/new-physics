# Four passive ports for two consecutive accepted additions
## Record check
[Search](bibliography/), [AP2725](../phase-2725-adjacent-pairs/LAW.md), [SC2724](../phase-2724-sector-calibration/LAW.md). Reopen 2725-6 by permitting passive interference between the copies. Local operations alone were excluded only for the specified effects.

## PP2726A · CONDITIONAL · Apparatus
Use SC2724A–C and AP2725A, including the same square and accepted input budget N=100000. Label inputs A,B, each with internal modes 0,1. For each internal index use A†→(C†+D†)/√2 and B†→(C†−D†)/√2. Count in the Pauli X eigenbasis in C and Y eigenbasis in D. This is one number-conserving four-mode unitary followed by four binary occupations. Require coherent mode matching, ideal rotations, no lost counts and storage of one captured input until its partner arrives. No preliminary flags, ancillary particles, feedforward or collective pointer.

## PP2726B · PROVED · Two singles
Order creation operators by port. The one-in-each-output component of A_i†B_j† is −(C_i†D_j†+C_j†D_i†)/2 by anticommutation. Thus coincidence acts by minus the symmetric projector P on the input tensor, and its complement measures the singlet. For X sign s and Y sign t the effect is P|s_X,t_Y〉〈s_X,t_Y|P. Its vector has symmetric coordinates (1,(s+it)/√2,ist)/2, precisely the four-phase frame rotated by π/4. Report (s,t) on coincidence and zero on bunching, both with weight 8/3.

Indeed for identical conditional qubits with Bloch vector (x,y,z), the X first moment is the expectation of P(X⊗I)P. This equals the expectation of (X⊗I+I⊗X)/2 since the latter kills the singlet. Similarly for Y. Mean is (x,y) and trace variance is (3−x²−y²+z²)/2 by the singlet probability. The conditional center bound AP2725C is attained.

## PP2726C · PROVED · Three or four electrons
For a single pure spinor u and a double, factor the double into u and its orthogonal companion v. The two u particles fill both output u modes by the exterior determinant. The v particle splits fairly between ports. Consequently the singly occupied output carries u, independent of which input was double. This extends by mixing. Report twice its signed axis (X in C or Y in D) with weight one. Mean is (x,y) and trace variance at most four. Two doubles give weight zero. These rules use only the final count pattern. Assign zero weight to totals below two.

## PP2726D · PROVED · The false coincidence sector
An empty input plus a double need not reproduce B. For each pure incident orbital f=Uψ the full accepted state has occupation one in f: its covariance F+L|f〉〈f|L/〈f,Lf〉 sends f to f. In the captured span choose g=Pψ using SC2724B's isometry P (not the symmetric projector). Since the vacancy operator is a positive contraction annihilating f, vacancy in g is at most ||g−f||²≤e² with e=10⁻⁷. Empty capture implies this vacancy. The bound survives acceptance-weighted mixtures. It uses the physical near-complete capture, not merely the single-sector trace error.

## PP2726E · PROVED · Finite risk
Couple to the AP2725 rule by sampling the number sectors in analysis only. This is legitimate because the prepared copies are independently number invariant. Without empty inputs B and C give exactly the required conditional means, weights and variance bounds. For the abstract comparison extend the rule on empty inputs as in AP2725, measuring any lone single. The actual and comparison observations agree outside an event of probability at most Ne². Use the same weighted estimator with cutoff 0.3N and square projection. Squared loss is bounded by 8(0.15)². The scaled risk is thus below

    8.86 + 8(0.15)² N² e² = 8.860018.

This beats the separate lower bounds 9.35 on the broad class and 8.88 on thermal classes containing the specified member. No pointwise ordering is claimed.

## PP2726F · NO-GO · Universal flag interpretation
The four counters do not universally recover the input sectors. A double in A and vacuum in B bunches in C with probability 1/4 by direct expansion. An input singlet with one in each port bunches in C with probability 1/2. Both give the same two C clicks. Exact flag recovery from those clicks is impossible. D controls the resulting model-specific risk. Unknown loss or dephasing could remove the margin.

## PP2726G · NUMERICAL · Control
[Exact exterior-power checks](checks/) use Gaussian integers before normalization. B–F DERIVED. Priority open.
