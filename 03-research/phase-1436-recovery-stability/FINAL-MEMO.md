# CLOSED · Four approximate tests with a computable conditioning cost
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1435-3](../phase-1435-reciprocal-scores/FINAL-MEMO.md). Keep the faithful affine unit disk and arbitrary unital von Neumann inclusion. Require that for each axis the two **restricted** reciprocal scores generate a finite dimensional algebra D. The ambient system, accessible record and multiplicities can be infinite. All errors are full normal functional norms.

## RS1436A · PROVED · Residual inverse
Let δ be the largest of the four scalar deficits. For one axis set n=m+z/2 and let A,B be the reciprocal Jordan operators on N from 1435. Thus 1/2≤A≤3/2 and 2/3≤B≤2 in operator order. On full functionals write J_A m for composition with H↦(AH+HA)/2. By the completed square of 1435 and state Cauchy,

    ||n−J_A m|| ≤ √δ/2,    ||m−J_B n|| ≤ √δ/2.

Indeed twice each residual evaluates on H as a symmetrized pairing of H with the difference of the full and restricted score, up to sign. The norm of a Hermitian functional can be tested on self-adjoint contractions. Consequently ||(I−J_B J_A)m||≤3√δ/2.

Represent D by one copy of each matrix summand and let m_i be the unnormalized restricted densities. On this finite matrix space, including rectangular cross blocks, define

    L X=X−J_B J_A X,    P X=direct sum_i m_i tr(X_ii)/tr(m_i).

By RS1435B applied to the restricted data, ker L is exactly the range of P. Thus solve C L=I−P independently on each rectangular block by linear elimination. Let K be the sum of absolute values of all coefficients of these linear maps in matrix units. No choice of solution minimizing K is needed.

For clarity on amplification, on block j,i identify a functional f with entries f(E^i_{a1} Y E^j_{1b}) indexed b,a as in 1435. A coefficient sending input entry b,a to output d,c acts on f by evaluating it on E^i_{ac} H E^j_{db}. Its predual norm is at most one per unit coefficient. Composition and both Jordan actions agree with the matrix calculation by multiplication of units. Therefore C lifts with norm at most K regardless of multiplicity. P lifts to the predual projection that replaces each block density by the normalized m_i while retaining the original corner marginal and deleting interblock coherences.

## RS1436B · PROVED · One approximate recovery
Apply that projection to m to obtain m'. It is the output of the corner reconstruction in 1435 with φ_i(Y)=Σ_a m(E^i_{a1} Y E^i_{1a})/tr(m_i). Apply the very same channel to the restriction of n to get n'. Since the restricted densities obey n_i=J_{A_i}m_i, we have n'=J_A m'. Thus

    ||m−m'|| ≤ 3K√δ/2,
    ||n−n'|| ≤ (1/2+9K/4)√δ.

Use K the larger of the two axes' sums and e=(1/2+9K/4)√δ. The two channels so far may differ. For each pair separately [QRR2](../phase-803-quantum-record-recovery/FINAL-MEMO.md) bounds its entropy drop by

    D ≤ 3h + 2e[log(1/h)+3],   0<h≤1.

Indeed only m,n enter either orientation of each tagged state. The pair channel tensored with the tag changes either tagged state by at most 2e. The clipped sign risk changes by at most 4e. Integrate the resulting bound 2e(1+t)²/t over [h,1] after folding, and bound the omitted interval by 3h. Now QRR1 gives **one** normal recovery for the disk, with uniform error at most

    min(2, 4√(2[3h+2e(log(1/h)+3)])).

For e>0 choose h=min(1,2e/3). At zero use 1435 or the common reference channel directly. For bounded K this tends to zero at order δ^(1/4)√log(1/δ). No shot precision for estimating δ is assumed. This implication needs no spectral lower bound on the ambient state.

## RS1436C · PROVED · Conditioning obstruction
Take m=(I+Z/2)/2 and n=m+kX/2 with Pauli matrices X,Z and 0<k≤1/4. The axis extends to a disk by using transverse slopes 2k. Here A=I+kX and B=cI−ckX+(1−c)Z/2 with c=(3/4)/(3/4−k²). Direct multiplication gives the reciprocal identities and the pair generates all two by two matrices. For the real antisymmetric unit matrix U with off-diagonal entries 1,−1, J_A U=U and J_B U=cU by anticommutation. As P U=0, every C must send U to U/(1−c). Therefore K≥1/(c−1) by the entrywise maximum norm. [Receipt](experiments/local.txt) checks four rational settings.

Even a qubit prevents a uniform bound on this inverse as the signal weakens. This is a limitation of the certificate. Identity access in this example has perfect recovery. Next address diffuse score algebras and stability without a global inverse bound. All gates OPEN.
