# Finite preparation data and exact recovery do not determine memory power
## Record check
[Protocol](DESIGN.md), [screen](bibliography/), [1988](../phase-1988-periodic-weights/LAW.md), [071](../phase-071-recovery-risk/FINAL-MEMO.md), [1828](../phase-1828-entropy-curvature/HYBRID.md). This construction separates two operational questions using a deliberately hidden product register. It does not assert that restriction and memory losses are independent in every model.

## MR1989A · PROVED · Quantifiers and experiment
For every fixed integer m≥2 there are two experiments on the same proper factor inclusion N⊗I ⊂ M=N⊗M₂ with the same faithful reference. They agree on all ordered words through degree m of the reference symmetric logarithmic derivative scores, both before and after restriction. These moments also agree in every corresponding signal state. All pairwise losses of relative entropy under restriction agree. Their optimal pre-disclosure recovery errors agree and are strictly positive for nonzero signal. Yet their restricted delayed Shannon loss powers have opposite quartic corrections in the weak-polarization limit. The experiments can depend on m.

Use the thermal product factor N of 1963 with reference ω at 0<b<1, p=(1−b)/2, and the normalized hidden trace τ. Take the signal range of 1988A, a fixed 0<γ≤1 and labels P in {X,Y}, r in {−1,1}, sign σ in {−1,1}, all independent uniform. With visible scores S_P specified below, define

    ν_{P,σ}(A) = ω(A)+σλ ω({S_P,A})/2,
    μ_{P,r,σ} = ν_{P,σ} ⊗ τ_{rσγλ},       τ_z=(I+z Z)/2 as a density.

The reference is ω⊗τ, the common zero-signal state. At finite λ it need not be the sign midpoint for a fixed question. All states are uniformly order-comparable to the reference for fixed parameters by 1988B and |γλ|<1. Recovery sees only the restriction and no labels. The storage encoder sees the same restriction and learns (P,r) only at decoding. The memory regret compares to retaining the entire accessible input, not the full M oracle.

## MR1989B · PROVED · Prescribe finitely many moments
Let T and T' be normalized geometric and periodic tails from 1988E, with the periodic word starting at the slower ratio. Put k=m+1. Choose k positive distinct prefix entries a_i=2^(−i)/(1−2^(−k)). On the positive cone define f_j(x)=Σ_{i=1}^k x_i^j for 1≤j≤k. The Jacobian at a has determinant k! times the Vandermonde product ∏_{i<j}(a_j−a_i), nonzero. For small ε>0 the first profile has prefix (1−ε)a and tail εT. Solve for the second prefix y by

    f_j(y)=f_j((1−ε)a)+ε^j (Σ T_i^j−Σ T'_i^j).

The right side tends to f(a), so the inverse function theorem gives y→a. Appending εT' matches all k power sums exactly, including normalization. The strict ratio margin at a and the vanishing junction ratios ensure both profiles obey the ratio cap 2/3 for sufficiently small ε. The choice can be made independently of b. No quantitative lower bound on ε uniform in m is needed.

For a word of length l≤k expand each sum and group by the partition of positions into equal site indices. For each block the local ordered Pauli product is evaluated in the same one-site reference. The weight sum over distinct sites is a polynomial in the first l power sums: start with the unrestricted product of power sums and subtract all strictly coarser equality patterns inductively. Absolute summability permits regrouping. Thus every ordered visible reference word agrees. Taking expectations under ν adds at most one visible letter and gives agreement through m.

## MR1989C · PROVED · Scores and restriction
At λ=0 the symmetric logarithmic derivative in the positive direction for question (P,r) is
    A_{P,r}=S_P⊗I + rγ I⊗Z.
Indeed differentiating the product path gives the anticommutator functional of this bounded operator at the reference. Faithfulness gives uniqueness by testing the difference against itself. The restricted score is S_P. Expanding any mixed word in these scores separates visible and hidden words, proving the moment assertions by B. Both visible pairs generate N by 1988B. The full score algebras also coincide, namely N⊗span{I,Z}, since adding and subtracting the r questions isolates both parts. The ambient factors and inclusion are identical in the comparison.

For any two labels i,j, including the zero-signal reference, let z_i denote the hidden bias. The relative entropy drop in nats is exactly

    Σ_{e=±1} (1+e z_i)/2 · log[(1+e z_i)/(1+e z_j)].

Indeed relative modular operators tensor on product vectors (the Tomita maps factor on the tensor core, then take the positive squares). Here the second factor is finite dimensional with invertible densities, so taking the log amounts to a finite direct sum of shifted visible logarithms. The relative entropy expectation adds and the visible term cancels. Order domination makes all differences finite. The drop to the reference is strictly positive at nonzero signal. Equality of drops does not imply equality of the unrestricted relative entropies.

## MR1989D · PROVED · Exact common recovery
Let z=γλ>0. Appending τ is the reference Petz recovery: the dual expectation is id⊗τ, the reference-preserving product expectation, and the reference modular rotations on the visible part cancel. Equivalently in the reference Hilbert space the inclusion sends ξ to ξ⊗√τ, and compression of the product action gives this expectation, intertwining the reference modular groups. Thus the rotated and averaged reference variants coincide.

This channel achieves trace distance z/2 for every label (half predual norm). Any common recovery gives the same output for fixed P,σ and opposite r, whereas the targets are distance z apart. The triangle inequality proves optimality for both uniform average and worst-case distance, even without requiring reference preservation.

For squared fidelity the largest possible worst-case or uniform mean is (1+√(1−z²))/2. To see the upper bound, measure the hidden Z of the recovered output. Fidelity cannot decrease under measurement: for representing vectors split the overlap into the two outcome components and use Cauchy–Schwarz before taking the supremum. For fixed P,σ let t be the measured output bias independent of r. Its classical squared fidelity with bias ±z is (1±tz+√((1−t²)(1−z²)))/2. Averaging both signs gives the bound. Appending τ attains it by taking identical visible purifications and canonical hidden purifications. The same channel therefore minimizes the worst-case negative log squared fidelity, and Jensen gives the corresponding average result. These exact optima concern recovery before disclosure. If r were known, the identical-input lower bound would no longer apply.

## MR1989E · PROVED · Separation and falsification boundary
Under restriction the r label is independent of the visible state, sign and P. A decoder can simulate it locally, or ignore it. This gives equality of optimal delayed values at every memory size with the respective original visible experiment, including the accessible oracle. By 1988 the finite prefix does not enter the quartic coefficient. Thus one profile gives 0.0625940817<C<0.0625940818 and the other −0.0261844794<C<−0.0261844793. For sufficiently small fixed positive b the corresponding upper and lower exponent intervals are disjoint, by the strict difference in the leading quartic terms. This remains an ordered asymptotic result. The added register carries sign information conditional on r, but is deliberately erased and does not generate the visible separation.

The finite-degree qualifier is necessary in this family. Write B=(S_X+i S_Y)/2 and Z_w=[B,B*]. Then
    ω([ad_{Z_w}^j(B),B*]) = 2^j b Σ_i w_i^(2j+2).
This follows from single-site commutators and norm convergence. All ordered moments at a fixed b>0 recover all even power sums. Their high-root limit gives the largest weight, since w₁^(2n)≤Σ w_i^(2n)≤w₁^(2n−2)Σ w_i². Subtract its contribution and repeat. Strictly decreasing weights are thereby determined. No single pair with matching moments at every degree can give this separation within these profiles.

## MR1989F · NUMERICAL · Controls
[Checks](checks/control.py) test exact Jacobians, tail power sums, commutator identities and recovery distances. [Output](experiments/control.txt). The existence of the matched prefixes follows analytically, with no rounded prefix used as evidence.
