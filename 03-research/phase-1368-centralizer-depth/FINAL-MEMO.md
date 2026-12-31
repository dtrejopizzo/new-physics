# CLOSED · Two depth exponents at zero mean commutator

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Compare [LAD1](../phase-064-local-decisions/FINAL-MEMO.md), [DW1364](../phase-1364-depth-witness/FINAL-MEMO.md) and [SM1367](../phase-1367-spectral-meter/FINAL-MEMO.md). Known local experiment, ideal instruments. The centralizer below is that of the restricted state. No trace on the ambient algebra is required.

## CD1368A · PROVED · Statement and common lower bound

Let ω be a faithful normal state of an accessible von Neumann algebra N, possibly a subalgebra of a larger experiment. Let X,Y in N be bounded centered self-adjoint symmetric logarithmic derivatives of two normal directions, normalized to unit second moment. That is, the X derivative on E is Re ω(EX) for effects E, and likewise for Y. Such directions exist by sandwiching ω with I+tX/2 and normalizing. Assume [X,Y]≠0. Write Z for the centralizer, the elements A satisfying ω(AB)=ω(BA) for every B. For self-adjoint A this is equivalent to invariance under its unitary flow by differentiation and exponentiation.

If the real span of X,Y intersects Z nontrivially, the optimal maximum fractional Fisher loss at coherent batch cap L obeys

* Θ(L^(−1/2)) if both scores belong to Z,
* Θ(L^(−1)) if just one independent combination belongs to Z.

Allow arbitrary POVMs within a batch, adaptive sizes and settings with classical memory between batches, fixed total launches arbitrarily large. Loss is relative to measuring the respective ideal score on every launch. Equivalently the required cap for loss ε scales as ε^(−2) or ε^(−1) respectively. Constants are pointwise in the experiment. By real basis change take Y in Z: the Fisher deficit is a positive quadratic form on the score plane by the residual formula below. Sums of its diagonal entries in any two fixed bases are comparable by the squared extreme singular values of the change of basis. Both regimes have ω([X,Y])=0.

Write b for a batch size, Ω for its product state vector in the product GNS representation, and X_b,Y_b for sums. For a finite POVM E_j let V stack √E_j. If x_j is the classical score for X, the squared norm of VX_bΩ−diag(x_j)VΩ is the absolute information loss l_X=b−F_X by expanding and using the score identity. Any other real report bounds loss from above. Arbitrary records follow for lower bounds by common finite partitions approximating both classical scores in mean square. Indeed each derivative is absolutely continuous and defines a bounded functional on outcome L² by Cauchy–Schwarz on simple reports with the same stacked maps. For upper bounds the expansion extends by mean square limits.

There is a centered self-adjoint contraction H in the one-site commutant with h=ω_vec(H C)≠0, C=i[X,Y], where ω_vec denotes expectation in the GNS vector ξ. Indeed ξ is cyclic for the commutant because the projection on its orbit belongs to N and fixes the separating vector. Orthogonality of Cξ to the orbit would force C=0. Taking a self-adjoint part, centering and scaling preserves a nonzero pairing since ω(C)=0.

Form a commutant contraction W by measuring (I±H)/2 on each site and weighting products by the sign of the sign sum, zero on ties. Then

|⟨Ω,W i[X_b,Y_b]Ω⟩| = |h| E|Σ ε_i| ≥ |h|√(b/2)

for independent fair signs by DW1364A. These are proof operators only. Since diagonal W intertwines V and commutes with classical reports, the imaginary part of the pairing between the two reported vectors with W inserted vanishes. Replacing first one true vector and then the other by its reported vector bounds the display by 2√b(√l_X+√l_Y). Thus l_X+l_Y≥h²/16 independently of b. This yields maximum relative loss ≥h²/(32L) by conditional score additivity over batches.

## CD1368B · PROVED · Stronger obstruction in the centralizer

Suppose X,Y both belong to Z. Write τ for the product state on the product centralizer, where it is tracial. For each batch effect E_j, the functional τ_j(A)=ω^⊗b(E_j A) on this centralizer is positive since a positive A can be split around E_j by cyclicity. Their sum is τ. In particular l_X=Σ τ_j((X_b−x_j)²), even if the measurement effects lie outside the centralizer.

Set v=ω(C²)>0, m₄=ω(C⁴), C_b=Σ C_i and H_b=sin(t C_b/√b) with t>0 satisfying t² max(m₄,3v²)≤3v. Using u sin u≥u²−u⁴/6 and the exact fourth moment b m₄+3b(b−1)v² gives

τ(H_b C_b)≥A√b,    A=tv/2.

With U=X_b−x_j and V'=Y_b−y_j, expand H_b[U,V'] as

U H_b V' − V' H_b U + [H_b,U]V' − [H_b,V']U.

Apply Cauchy–Schwarz in each τ_j and then sum. The first two terms cost at most 2√(l_X l_Y). For the other two, the trace L² norm of [H_b,X_b] is at most t/√b times that of [C_b,X_b] by integrating the exponential derivative between unitaries. The latter squared norm equals b ω([C,X]*[C,X]) by centering in the trace. Thus with l=l_X+l_Y,

A√b ≤ l+B√l,    B²=t²(ω([C,X]*[C,X])+ω([C,Y]*[C,Y])).

Hence l≥min(A/2,A²/(4B²))√b, omitting the second term if B=0. This controls every batch since √b≥b/√L. For adaptive protocols the joint score is a sum of conditionally centered scores, so the lower bound survives conditioning on histories and averaging.

Conversely use the Gaussian pointer of [CPO1](../phase-385-collective-pointer/FINAL-MEMO.md) on X_b with variance √b then read Y_b sharply. The first loss is at most √b. Ignoring its label rotates all sites by one angle of variance 1/(4√b). The local change in Y has zero mean for every angle since X is in Z. The signed squared residual for Y therefore costs at most b‖[X,Y]‖²/(4√b) by integrating the derivative. This matches the exponent.

## CD1368C · PROVED · One noncentral direction suffices

If X is outside Z there exists a self-adjoint contraction M with iω([X,M])>0 by the definition of Z and a sign choice. Thus μ(φ)=ω(exp(iφX) M exp(−iφX)) has derivative bounded below by a>0 on some [−d,d]. No spectral polynomial is needed. Use the [RP1366](../phase-1366-reversed-pointer/FINAL-MEMO.md) compact pointer on X over 2n copies with Fourier support [−d,d]. Its loss is ≤π²/(4d²). On each half read the M sum with Gaussian variance n. Correct the opposite half using its clipped inverse estimate and measure Y there. The first pointer label is retained for X but ignored for Y.

For clarity, the marginal squared residual for one half is computed with the hidden common angle φ of the first pointer. Conditional on it the opposite estimate has error δ with Eδ²≤2/(na²), Eδ⁴≤28/(n²a⁴) by the bounded summand calculation in RP1366A. Forgetting the local M report gives a common independent normal kick ψ of variance 1/(4n). On that half each site undergoes W=exp(iδX)exp(−iψ M_φ), where M_φ=exp(iφX) M exp(−iφX). Put Q=W*YW−Y. The conditional half residual equals nω(Q²)+n(n−1)ω(Q)² by expanding the report and the anticommutator derivative on the input. This marginal identity holds for each half separately. The full residual is bounded by twice their sum using the squared triangle inequality on the stacked vectors, without any independence of the two corrected reports.

With u=max(1,‖X‖), w=‖Y‖, differentiating the scaled angles along the unit interval bounds ‖Q‖ by 2wu(|δ|+|ψ|). The mean first derivative vanishes for both generators because Y belongs to Z. The second derivative norm is ≤4wu²(|δ|+|ψ|)². Thus |ω(Q)|≤4wu²(δ²+ψ²). Each half costs at most

R=8w²u²(2/a²+1/4)+32w²u⁴(28/a⁴+3/16).

Together with part A this gives the second exponent using the largest even batch allowed. The operations use functional calculus in the accessible tensor algebra and classical control. No assumption on type or spectral gap enters.

## CD1368D · PROVED · Same observables, different exponents

Take Pauli X and Z with state (I+rZ)/2. Use X and Y=(Z−rI)/√(1−r²) as normalized scores. At r=0 part B gives maximum loss at least 1/(64√L), and at most 1/√L. At r=1/2 the commutant witness in Hilbert–Schmidt standard form is right multiplication by Pauli Y with sign chosen for h=2, from the two off-diagonal entries of √ρ C √ρ. The meter is signed Pauli Y giving μ=sin(2φ)/2. Take d=1/4, a=1/2, u=1, w≤2. The [exact arithmetic](checks/local.py) gives bounds 1/(8L) and 230528/L for even L. [Receipt](experiments/local.txt). The examples tensor unchanged with any independent faithful spectator, including a type III factor, by applying the theorem directly. The general proof does not rely on such a tensor splitting.

## OPEN

If neither independent linear combination is in the centralizer, zero mean commutator alone does not supply the meter cancellation used here. SM1367 covers a special structured case. Characterize the remaining class and price nonideal controls. This result concerns local Fisher loss and does not settle global risk or the four grand gates.
