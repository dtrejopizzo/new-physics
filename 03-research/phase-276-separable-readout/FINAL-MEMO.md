# CLOSED · Where entanglement must enter the phase experiment

## Record check

[275-1](../phase-275-decoder-controls/FINAL-MEMO.md) reopens on the restricted phase ensemble. Use [UPR1–2](../phase-272-unequal-risk/FINAL-MEMO.md) and [CPH2](../phase-270-continuous-phases/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## SPR1 · PROVED · Two necessary resources

Keep UPR1's phase problem and single-launch readout with classical histories. Its unassisted lower risk >.000198527 rad² holds even with arbitrary finite references if on each history either the input is separable across code and reference or the measurement is separable across output and reference. This includes changing which condition holds across launches. In particular UPR2's uniform risk cannot be attained in this class.

For separable preparation reveal the mixture label. For each product term the reference merely induces a qubit POVM by partial expectation, so UPR1 applies. For separable readout allow arbitrary input ρ. First take finite outcomes and refine effects into positive products B_j ⊗ A_j with B_j=b_j(I+n_j·σ) on the signal. Write r_j=tr ρ(I⊗A_j). If nonzero, partial expectation against A_j followed by division by r_j defines a normalized code input before phase imprinting. This is because the reference effect commutes with the phase operation and local channel. The refined probability is

    w_j(1+l_j),    w_j=b_j r_j,

with l_j exactly UPR1's normalized Pauli expectation for that input. Zero weights can be omitted. The inputs may differ across j. Taking normalized output partial trace of completeness gives Σ b_j A_j=I, hence Σ w_j=1 and Σ w_j l_j=0. UPR1's contraction inequality holds separately for each term. Therefore

    Σ w_j ||W∇l_j||²/(1+l_j) ≤ 2C² Σ w_j(1−l_j)=2C².

Merging labels cannot increase the left side by Cauchy. Every finite partition of a general separable POVM therefore satisfies the bound. The density relative to the output of the maximally mixed replacement channel lies between 1−C and 1+C by the same finite-event argument, and derivative measures have bounded densities by the contraction inequality. Partition scores are conditional averages of the score and finite simple approximations recover its squared norm. The UPR1 history and prior argument now applies unchanged. Neither a common classical random seed nor local feed-forward evades the bound.

## SPR2 · NO-GO · Exact passive reproduction fails already on a phase grid

Consider one fixed decoder sign and the uniform entangled input of CPH2 at CAT2, conditional on pass. Use DCR1's passive class on the two electrons. For each pair of labels set their phases independently to −h,0,h with h=.077, leave the third zero and subtract the common mean. All points lie in the radius .11 disk. Let ε be maximum label total variation on this grid for one fixed apparatus.

For actual sector effects T_i define B_i=tr_signal(C T_i C)/2 in DCR1 notation. They sum to identity. Ideal reduced effects are P_i=v_i v_i*. By ERP1 decoding the reference has diagonal 1/3 and off-diagonals c_ab exp(i(θ_a−θ_b))/3. Thus the probability difference for label i is a constant plus the sum over pairs of

    (2c_ab/3) Re[d_ab exp(i(θ_a−θ_b))],   d_ab=(B_i−P_i)_ba.

Apply the odd difference (value at h minus value at −h divided by two) in both chosen variables. Only their joint term survives, with real coefficient multiplied by sin² h. Use odd in the first and even second difference (endpoint average minus center) in the second to obtain the imaginary coefficient up to sign times sin h(1−cos h). The absolute sums of stencil weights are one and two respectively. Since c_ab>.73, every off-diagonal error has modulus at most B ε with B<19100 by the [check](checks/phasebound.py). The initial rounded limit 19000 was too small.

There is no need to recover diagonal entries. Reorder and rephase v_i to (√5,√2,√2)/3. In these coordinates let Z_i have diagonal one and upper entries −√10/4,−√10/4,1/4. It kills v_i and has eigenvalues 3/4 on the antisymmetric pair and 9/4 on the remaining direction by trace. Undo the coordinate change. Thus Z_i≥(3/4)(I−P_i). Write E_i=C(P_i⊗I)C and D=Σ tr((I−E_i)T_i). Then

    D=2 Σ tr((I−P_i)B_i) ≤ (8/3) Σ tr(Z_i(B_i−P_i)) ≤ 48 B ε.

Indeed diagonal contributions cancel by completeness and unit diagonals, and all entries of Z_i have modulus at most one.

Repeat DCR1's count bound with actual errors a_i=tr((I−E_i)T_i), b_i=tr(E_i(I−T_i)). Both sums equal D. For each label the averaged sum of commutator norms is bounded by 2√2(√(2a_i)+√(4b_i)). The same port lower bound and Cauchy now imply

    4/3 ≤ 2√6(√2+2)√D,   D ≥ 1/162.

Consequently ε>6·10⁻⁹ by the [receipt](experiments/phasebound.txt). This small floor rules out exact reproduction but does not exceed the PIF3 allowance.

## OPEN · Exchange interference

SPR1 excludes block-local passive readout. General passive counting can have entangled effects. Count the two orthogonal orbitals (r₀+s₀)/√2 and (r₁+s₁)/√2, where r,s denote the registers. Their wedge projected to one charge per register is (r₀⊗s₁−r₁⊗s₀)/2, of Schmidt rank two. Hence neither result rules out a different mixed-port estimator attaining UPR2 risk. Bound its Fisher information directly.
