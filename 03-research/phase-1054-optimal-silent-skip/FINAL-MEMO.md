# CLOSED · Silent partner skips across all charge sectors

## Record check

[Design](DESIGN.md), [search](bibliography/), [certificate](checks/skip.py), [receipt](experiments/skip.txt). [1053](../phase-1053-adaptive-pair-compression/FINAL-MEMO.md) route 1 reopens with a weak all-sector filter. Rank and filter strength chosen after analysis. Priority OPEN.

## OSS1054A · PROVED · Necessary support of a silent decision

Keep the projected opposite-label pair at zero, with both planes and the symmetric partner open, 0<d<1. A skip is silent if all its reported leaves have zero classical score at zero. Use ordinary pointwise Fisher information on positive-probability outcomes. Consider finite trees attaining full pair information, permitting arbitrary continuation after the second grant. Write P for the support projection, L for the symmetric score with zero kernel block, B for the skip effect on five modes. Order the missing mode last. The effect on six modes is B tensor identity.

Equality in the score bound requires E^(1/2) L P = l E^(1/2) P for each leaf effect E and real score l. Indeed the information deficit is the sum of squared Hilbert–Schmidt norms of E^(1/2)(L−l)ρ^(1/2), including null leaves with l=0. Thus B L P=0, with the identity extension understood.

Use the real basis of APC1053B. For i=S,D write a_i=(u_i+j′_i)/√2, b_i=(u_i−j′_i)/√2 and c_i=(√2 s_i+a_i)/√3. Let f_i be a real unit vector orthogonal to c_i in span(s_i,a_i). The support is the exterior algebra on the four occupied directions s_i,a_i. On this support L is i√3/2 times the exterior derivation δ replacing c_S by b_D and c_D by b_S and killing both f directions. Indeed m_i=(s_i+u_i)/√2 has respective projections √3 c_i/2 and b_i/2. The generator exchanges the memories. The state is scalar within each charge on its support, so twice i times the off-support generator gives the score there.

We show B annihilates the entire accessible subspace with b_S and c_S empty. Take X=c_S wedged with R, where R is any wedge subset of f_S,s_D. Write δX=Y+Z wedged with j′_D, meaning Y + (Z ∧ j′_D). The only hidden contribution comes from b_D, so Z is a nonzero scalar multiple of R. Both slices are killed by B. Now use the support input X ∧ a_D. In δ(X ∧ a_D) the term X ∧ δa_D has no hidden component. The hidden slice of the other term is (Y−Z ∧ u_D)/√2. Therefore B also kills R ∧ u_D. These eight vectors span the stated subspace. The accessible marginal has b_S empty and c_S occupied with probability d. Hence nominal silent probability is at most d.

Equality would force B to act as identity on the entire accessible support with c_S occupied: the remaining accessible modes f_S,s_D,u_D have strictly interior occupations d,d,d/2. Take the one-particle support vector c_S. Then all continuation effects annihilate it. The leaf equality condition forces their square roots to kill L c_S too, as do the silent effects. This contradicts completeness since L c_S is nonzero. Thus equality is impossible.

## OSS1054B · PROVED · Sharp supremum and rank sufficiency

Set B₀=n(c_S)(1−n(b_S)). For 0<e<1 skip with effect (1−e)B₀ and otherwise apply the continuing Kraus operator K=I−(1−√e)B₀. These operators act on the five modes and preserve charge. B₀ annihilates L P since either c_S was removed or b_S was created. Also K commutes with P. The skip probability at zero is (1−e)d and its derivative vanishes.

Write D=L P, mapping support into its orthogonal complement. On continuation measure the self-adjoint operator

    A = D K⁻¹ + K⁻¹ D*.

For every support vector x, A K x=D x=K L x. Hence each spectral outcome after K meets the equality condition (multiply by its spectral projection). Null leaves satisfy it too. This proves lossless nominal information and the unattained supremum d. The norm is at most 2/√e since the two terms are opposite off-diagonal blocks and the pair generator has norm one. At e=0 the inverse argument fails exactly as the converse predicts.

For independent projected pairs any fixed rank fraction above 1−d/2 suffices asymptotically: choose e positive small enough that the expected fraction 1−(1−e)d/2 is strictly lower. The overflow bound and bounded-score truncation of APC1053D apply with per-pair bound 2/√e. For d=4/5 this lowers the sufficient fraction to any value above 60 percent. This is not a converse for joint filters, informative skips, or a choice of first direction other than the symmetric one.

## OSS1054C · PROVED · Thermal separation at 72000 directions

Return to the actual APC1053A task, changing the common hard rank to 72000. Take e=1/4. With n=50000 pairs open all first directions, then at most 22000 second directions. Report zero on overflow. In the projected model the skip probability is even by real conjugation and has second derivative bounded by four. On |t|≤0.1 it is at least 0.60−0.02=0.58. The required fraction is 0.56, so overflow probability is at most exp(−40) by APC1053C.

Before capping, a pair score is zero on skip and the eigenvalue of A on continuation. Its first two moment operators KAK and KA²K have norms at most four and sixteen. They are imaginary and real respectively, so the mean is odd and second moment even. The nominal derivative and second moment are 6/5 by equality. As in APC1053C the summed mean differs from Jt by at most (32n/6)|t|³ and variance is at most J+32nt², J=60000. These follow from three and two commutators respectively. Use the clipped sum divided by J+40000. The check integrates the [1052](../phase-1052-mixed-bank-frontier/FINAL-MEMO.md) truncated Gaussian bounds at h=0.005, prices overflow and transfers by the entire-input distance 10^−30. The optimal projected fresh mixed information is 55200. Actual mean squared error in rad² is below 0.000010020002 for the stored tree and above 0.000010504201 for every fresh tree. The certificate grants coherent storage, the known midpoint and ideal joint projections. It does not price their hardware implementation.

## OSS1054D · PROVED · Informative outcomes do not raise the supremum

Post-design stress test. Apply the slice argument separately to each skip leaf E, replacing δ by δ−λI on support inputs, where λ=l/(i√3/2). The new term −λX has no hidden component, so Z is unchanged. Moreover

    (δ−λI)(X ∧ a_D) = ((δ−λI)X) ∧ a_D + X ∧ δa_D.

Thus the new Y still cancels on subtraction. Each E annihilates the same eight vectors by leaf equality. The total B obeys the same bound d. For nonattainment use X=c_S alone. Its score image is proportional to b_D, whose two slices are the vacuum and u_D, both annihilated by every skip effect regardless of score. The continuation argument of OSS1054A now applies unchanged. Consequently the supremum and its nonattainment hold for all finite classical skip trees on this fixed pair with symmetric first access. The remaining question is whether other first directions or collective selection across pairs improve compression.
