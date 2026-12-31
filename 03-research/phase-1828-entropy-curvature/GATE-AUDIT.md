# Pillar I evidence and scope audit

## Record check

[Design AT](DESIGN.md), [GS search and versions](bibliography/), [goal](../../05-meta-and-planning/25-GRAND-GOAL.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md). Audit the new source overlap separately from the mathematical decision on curvature. This is an internal audit, not independent priority clearance.

## EC1828AT · CITED · KNOWN

Tai-Hsuan Yang's 2026 preprint 2609.33815, thm:loss, eq:loss-expanded and eq:recovery-schwarz-completion, gives for faithful finite matrices and a channel Φ a nonnegative boundary decomposition. In particular if r is the input, s the reference, G_a the upper boundary amplitude and r_a the rotated recovery of Φ(r), then

    entropy drop ≥ ∫ β(a) ||√r−G_a||²_HS da,    r_a ≥ G_a G_a*.

The density π/(cosh(2πa)+1) is precisely H's β. Theorem thm:measured separately represents the remainder after the measured divergence of the averaged recovery. No claim of first exact remainder is justified here.

## EC1828AU · PROVED · Retire the standalone finite matrix inequality

Take r=s+tℓ, Hermitian traceless ℓ, and compress the output as in H. Write B(t)=√r and G(t)=G_a. At zero both equal √s by eq:Gamma. For fixed a these matrix functions are differentiable by holomorphic functional calculus near positive spectra. The positive matrix r_a−GG* vanishes at zero, so its derivative vanishes by two-sided testing on vectors. With U=B'(0)−G'(0), the derivative of r−r_a is therefore U√s+√s U*. For a self-adjoint test X its absolute pairing is at most 2||U||_HS √Tr(sX²) by trace Cauchy–Schwarz. Taking the real score dual norm gives squared conditional score error at most 4||U||²_HS. Divide AT by t², apply Fatou to the nonnegative integrand and use [A](CURVATURE.md). This gives I≤2Γ on matrices with no interchange of derivative and integral. Thus this inequality alone is a corollary of an indexed preprint. This reasoning does not prove [AC](SHARP-ROTATIONS.md) sharpness, the general von Neumann identity, the classical coefficient, or the energy rates. Those remain DERIVED with priority open.

## EC1828AV · NO-GO · Compressing a singular reference need not give an inclusion

In M₃ let p project onto the plane perpendicular to the uniform unit vector and take s=p/2. The diagonal algebra N has faithful restriction but pNp is not an algebra. In a real orthonormal basis of the plane its elements are complex symmetric matrices. The two compressed coordinate projections are rank-one multiples with generating vectors of squared length 2/3 and inner product −1/3. They neither commute nor have symmetric product, proving the claim. For states supported on p the map N→pM₃p given by compression is normal unital completely positive and preserves the restricted reference. Thus H applies as a channel. More generally for support p of s and support q of s restricted to N, p≤q since s(1−q)=0. Use qNq→pMp, Y↦pYp. Both corner references are faithful. All dominated tangents vanish off their respective supports by positive decomposition and Cauchy–Schwarz. The compressed reference and perturbed state entropies agree with their original supported values by the support definition of relative entropy. Moving support is not covered. In particular a positive mass outside p makes relative entropy to s infinite.

## EC1828AW · PROVED · Invisible ancillary variation

At the tracial two-qubit reference use symmetric scores X⊗1 and Z⊗Z, for Pauli X,Z. They square to one, anticommute, and the second direction vanishes on both individual margins. The affine density (1+u X⊗1+v Z⊗Z)/4 is faithful on the open unit disk by squaring the perturbation. For either axis taken separately the full score variance is one and tracial curvature agrees. Restrict to the first qubit. Its summed curvature and optimal Fisher trace both equal one by measuring X. Full optimal shared trace is also one: normalized effects have expectations of the two anticommuting involutions in the unit disk by testing all unit linear combinations. Weighting by reference probabilities bounds the summed Fisher trace by one, attained by the same measurement. Thus the optimal shared trace does not change, yet the entropy curvature drops by one. No recovery of the second tangent is possible from the first margin. Tensor an unchanged faithful type III spectator and slice it out to preserve the example. This is a separate failure of identifiability from the failure of a uniform reverse modulus in [071](../phase-071-recovery-risk/FINAL-MEMO.md).

## Gate ledger · OPEN

| Requirement | Evidence inspected | Remaining qualification |
| --- | --- | --- |
| Arbitrary inclusion, finite decisions and Pauli equality | [069 NE1–3](../phase-069-normal-envelope/FINAL-MEMO.md), normal dual by inserting an effect, support saturation and spectator slicing. Equal-weight Pauli deficit r(1−1/√2)/2. | The Pauli value is a benchmark, not a priority claim. |
| Continuous estimation and hybrid memory | [070 CE1](../phase-070-compact-estimation/FINAL-MEMO.md) compact continuous reward, [072 HM1–3](../phase-072-hybrid-memory/FINAL-MEMO.md) finite delayed actions with coherent dimension d, [H](HYBRID.md) specified hybrid channel. | Audit joint compact estimation with delayed coherent decoding. Separate results alone do not certify a common normal optimum for that joint problem. |
| Preparation, shared cost and recovery | [B–D](CURVATURE.md), [J–M](DOMAIN.md), [N–O](PREPARATION.md), [071](../phase-071-recovery-risk/FINAL-MEMO.md). | Local curvature and bounded games have different hypotheses. Arbitrary paths can exceed the least curvature. |
| Singular support and ancillary controls | AV and AW above. | Supported models only. Equality of a selected risk need not imply sufficiency. |
| Priority and experiment | [Source screen](bibliography/), [AT–AU](GATE-AUDIT.md), [fixed deficit](FIXED-DEFICIT.md). | Targeted external review, citation chains, independent proof audit and implementation costs remain open. |

The next decision is whether a normal supporting functional and exact saturation test survive taking the compact minimax and finite coherent-memory constraints together. Check existing routes before opening a phase. No other pillar is advanced by this audit.

Update: [1829](../phase-1829-delayed-estimation/FINAL-MEMO.md) resolves the joint compact estimation and delayed finite coherent memory question under its explicit hypotheses. Priority remains open.
