# CLOSED · Conditional orientation beats the fixed symmetric first grant

## Record check

[Design](DESIGN.md), [search](bibliography/), [check](checks/bias.py), [receipt](experiments/bias.txt). [1057](../phase-1057-plane-skip-frontier/FINAL-MEMO.md) route 1 reopens because the first direction now depends on a plane outcome. Bias and regularization chosen during analysis. Priority OPEN.

## CFD1058A · PROVED · Nested stopping under a preliminary instrument

Use the projected nominal pair of PSF1057A with state ρ, support P and full score L as in PFS1056A. Let F be a strictly positive plane effect for a preliminary branch. Assume P F L P=0. After that branch prescribe a first partner direction and nested orthogonal projections R≤B, with R available on planes, B after the first grant and B L P=0. For Q equal to either projection define

    S_Q = QFQ − QFQᶜ (QᶜFQᶜ)⁻¹ QᶜFQ,

with the inverse on the complementary range. This is the greatest positive effect below F supported on Q: completing the square in the complementary variable gives the stated bound and positivity, and substitution attains it. In particular S_R≤S_B, and each calculation uses only its indicated accessible algebra.

For 0<e<1 use the three unnormalized effects

    G₀=(1−e)S_R,   G₁=(1−e)(S_B−S_R),   H=F−(1−e)S_B.

These sum to F. First apply √F, then test G₀ relative to F before any grant. After continuation open the specified direction and test G₁ relative to F−G₀. For clarity, at any cumulative positive invertible effect C with cumulative Kraus √C, implement subeffects D and C−D by √D C^(-1/2) and √(C−D) C^(-1/2). They obey completeness and leave the desired cumulative square roots. Both continuing effects dominate eF. The construction uses only charge-preserving operations when the inputs preserve charge.

Report zero on both stops. After both grants let K=√H, and prescribe the final observable on ran(KP) by A Kx=K Lx for x in ran P. This map is well-defined and takes values orthogonal to ran(KP) because P H L P=0. Extend by its adjoint in the opposite block and zero on the remaining diagonal. This is self-adjoint, charge preserving and bounded by ‖K‖ ‖L‖ ‖K⁻¹‖. Its spectral leaves obey the score equality of OSS1054A since K L P=A K P. The stop leaves satisfy it because both effects annihilate L P. Applying this construction to every branch of a preliminary POVM therefore preserves full nominal information.

For fixed F and these prescribed stop supports, the branch saving is bounded by Tr ρ(S_R+S_B) since both the double stop and the union of stops are separately dominated. The construction approaches this bound as e decreases. This argument does not optimize the preliminary POVM itself.

## CFD1058B · PROVED · A bias with positive first variation

Take X=n(s_S)−n(s_D), a plane observable of norm one. Choose F_±=(I±tX)/2 with 0<t<1. Grant S first on plus and D first on minus. These effects preserve the total number in the empty b bank because the s orbitals are orthogonal to it. Thus P F_± L P=0 even though a preliminary measurement on a different plane axis could disturb the tangent.

On plus take R=B₀ and B=B₀+B₁ of PSF1057B. On minus exchange S and D throughout. Exchange preserves ρ and L (the signed memory generator exchanges S and D) and flips X. Hence the two saving contributions are equal. In the plus frame B P=n(c_S)P: when m_D is empty this is the first term of B₁ on support, and when filled the two remaining projections together accept every nonvacuum configuration of the c_S,b_S plane. The latter plane has b_S empty on support.

For Q=R,B the Schur formula gives the order bound

    2 S_Q ≥ Q + t QXQ − t² QX²Q/(1−t)

on the plus branch. This follows from the complementary inverse norm and QXQᶜXQ≤QX²Q. Write d for transmission and x=3d/4. Evaluate the traces as follows.

* Tr ρ(B+R)=d+x². The R linear term vanishes by exchange.
* In BρB the c_S orbital is selected occupied, with weight d. The other occupied-bank orbital f_S remains independently occupied with probability d. The conditional s_S occupation is p=(2+d)/3 by its squared overlap 2/3 with c_S. The independent s_D occupation is d. The linear coefficient is d(p−d)>0. Since X² detects unequal occupations, the B quadratic term is d[p(1−d)+(1−p)d].
* R requires both memories occupied. The S and D sectors remain independent under this product selection. In each plane the probability of double occupation before selection is d²/2 by the two eigen-occupations d,d/2. Conditional on memory occupation the orthogonal plane orbital has mean d²/(2x). Cross terms changing memory occupation vanish after projection. Therefore s has conditional occupation z=(1+d²/(2x))/2 and the R quadratic term is 2x²z(1−z).

Let W denote the sum of the quadratic terms. Summing both branches gives expected saving at least

    (1−e) [d+x² + t d(p−d) − t² W/(1−t)].

For every 0<d<1 small positive t followed by sufficiently small e strictly improves the fixed symmetric first supremum. A preliminary classical random coin independent of the planes could not yield this improvement by merely mixing the two fixed orientations.

## CFD1058C · PROVED · Hard cap implication and limits

For d=4/5, t=13/100 and e=1/10000, the check gives an upper bound 30177462677/72500000000 on the expected grant fraction, strictly below 0.417. Repeat on independent projected pairs with a hard cap of floor(0.417 N) for N slots. Abort before exceeding it. The positive constant slack gives exponentially small overflow by the bounded-cost argument of PFS1056B. The final score bound from CFD1058A is uniform since H≥e(1−t)I/2. Thus the lost information is at most a constant times N² times overflow probability, tending to zero in absolute terms. The unrestricted asymptotic infimum is between 20 and 41.7 percent by CHB1055B.

This improves a projected asymptotic guarantee only. No finite thermal comparison at this rank follows, especially with the small continuing eigenvalues. The verified 47000-mode thermal comparison remains [PSF1057C](../phase-1057-plane-skip-frontier/FINAL-MEMO.md). The next structural issue is which preliminary effects preserve the tangent and whether their optimal conditional orientation admits a matching converse.
