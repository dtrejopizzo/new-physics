# CLOSED · Finite-neighborhood risk without response constraints

## Record check

[675-1](../phase-675-anisotropic-clock/FINAL-MEMO.md) required a sensitivity constraint. Use the [673](../phase-673-compressed-pair/FINAL-MEMO.md) effects and [674](../phase-674-xor-pair-clock/FINAL-MEMO.md) compilation. [Search limits](bibliography/README.md). Consecutive pairs, radius, shrink factor, independent rotations and noise grid were selected during analysis. [Arithmetic](checks/ball.py), [receipt](experiments/ball.txt). No novelty assertion.

## FBR1 · PROVED · Separate lower bound over two full internal balls

Use the same accessible mixed algebra with a known fair flag. In each block take ρ=(I+A)/8 with A=Σ x_i P_i over the 63 nonidentity Hermitian three-qubit Paulis. Each flag has an independent unknown vector in the closed Euclidean ball of radius r=.15. This is a 126-dimensional submodel, with the flag weight fixed. Since Tr A=0 and Tr A²=8‖x‖², Cauchy on the other seven eigenvalues gives ‖A‖≤√7 r<.4. The model is full rank. Loss is the average of the two squared vector errors, equivalently 16 times squared HS error of the flagged density for estimates in this family. Projection onto the balls cannot increase loss.

Grant separate receivers perfect copies, resolved flags, unlimited classical feedback and N=99072 arrivals. No unbiasedness, local sensitivity, or output restriction is imposed on their estimators. Conditional on a flag and previous data write each effect as its trace times a density with Pauli vector b. Its probability is q(1+b·x) with q its trace divided by eight. Then ‖b‖²≤7 by purity, Σ q b=0 and Σ q (b·x)²≤Tr A²/8 by variance positivity in each normalized effect. Thus the Fisher trace per arrival on both vectors together is at most

    J=7(1+r²/.6),

by 1/(1+t)=1−t+t²/(1+t). Integrals replace sums for general outcomes. Revealing flags loses nothing for a lower bound. Scores add in mean square by conditional centering.

Put independent uniform priors on the two boundary spheres. For each sphere let Π=I−xxᵀ/r² and use the tangent fields Π e_i. Their divergences are −62 x_i/r² by tracing the directional derivative along an orthonormal tangent basis. Integrating the divergence of each field times likelihood times coordinate error over the closed sphere gives

    E[(estimate_i−x_i)((Π score)_i−62 x_i/r²)] = E Π_ii.

This applies to arbitrary bounded estimates because the data are held fixed during differentiation. The positive likelihood ratios and finite horizon bound derivatives relative to the reference transcript measure. Sum over both spheres. The right side is 124 and the tangential scores are orthogonal to the radial terms. Cauchy gives the minimax lower bound for average loss

    L=1/(1/r²+NJ/(2·62²))=43245/5969246.

## FBR2 · PROVED · Rotated two-copy moments away from the origin

Take fixed consecutive pairs. If flags differ read both singly in randomized bases. If equal use the joint 92-outcome measurement. Keep only the first register between arrivals. Each measured group gets an independent uniform three-qubit Clifford rotation, shared within a matching pair, with a trusted inverse coordinate relabeling. For each outcome define R as the sum of the one-body reductions of the normalized ideal effect, and report the 63-vector S_i=Tr(P_i R) in original coordinates. For an unused cell assign a wedge. A singleton has squared norm 7. Symmetric and alternating reports have squared norms 28 and 12 by Pauli Parseval. At the reference the ideal pair mean squared norm is 21.

The following calculation also bounds faulty measurements independent of the random basis in the rotated frame. For each actual normalized effect σ on one or two eight-dimensional inputs write q for its trace weight (trace of the unnormalized effect divided by input dimension), and T_i for its sum of reduced Pauli means. Averaging the report times the probability over rotations kills the constant term by Pauli signs. The linear coefficient is scalar Σ q S·T/63 by signed permutations. For ideal singletons this is 1/9, and for ideal pairs 1/3. In absolute value it is at most 1/9 and 4/9 respectively under arbitrary faults by the same norm bounds on T.

For pairs define y_i=Tr(P_i A²)/8. The quadratic contribution is exactly β y. To see this, random Pauli signs leave only products with output label equal to the sum of the two nonzero distinct input labels modulo Pauli phases. For anticommuting inputs the terms vanish: a Clifford exchanging the two labels reverses the sign of their Hermitian product relative to the two input signs, whereas the input monomial is symmetric. For commuting inputs the only surviving sign is that of P_j P_k=±P_i. Ordered commuting independent pairs form one orbit: send the first to Z₁, reduce the second on the remaining qubits to Z₂ and remove any Z₁ factor by a controlled NOT. For anticommuting pairs send the first to Z₁, rotate the first factor of the second to X₁ by a phase gate and remove the other factors using controlled Paulis from the first qubit. Hadamard exchanges the canonical anticommuting pair. These reductions also justify the uniform permutation averages.

There are 63·30 ordered independent commuting pairs. For each output i the signed sum of their tensor products with product label i equals

    K_i=(P_i⊗I+I⊗P_i)(4F−I),

where F is swap. Indeed expand F=Σ_P P⊗P/8 including identity, use the anticommutator with P_i⊗I and remove the two identity terms. Consequently

    β=Σ q Σ_i S_i Tr(σ K_i)/(63·30).

For an ideal symmetric or alternating effect the trace vector is respectively 3S or −5S. Hence β=((9/16)·3·28−(7/16)·5·12)/(63·30)=1/90. For any effect, pinching into swap sectors preserves these expectations. The vector is a convex combination of reduced vectors scaled by 3 or −5, so |β|≤5·28/(63·30)=2/27. Finally ‖y‖≤.4‖x‖ by Parseval and the operator bound. This treats all quadratic terms, without a small-signal expansion remainder.

## FBR3 · CONDITIONAL · Fixed binary clock and finite risk

Allow independent group faults as in ANC1 with probability ≤a, independent of the current random basis and states, with arbitrary faulty POVM in the rotated frame. The probabilities and effects may vary by predetermined slot and flag type. Require independent pair experiments and fresh basis choices. Within each mismatch, singleton readouts are separate. Flags, classical processing and basis control are ideal. This does not cover common latent drift inducing correlations between pairs.

For each flag report zero if absent. Per consecutive pair its probabilities of a matching measurement and a singleton are 1/4 and 1/2. The ideal linear mean coefficient is g=1/12+1/18=5/36. By FBR2 the mean after division by g differs from x by at most b‖x‖, where

    b=[(11/36)a + (.4/4)(1/90+2a/27)]/g.

Indeed the linear perturbation is at most a[(1/3+4/9)/4+(2/9)/2]. The ideal pair symmetric probability is (1+Tr ρ²)/2 since the effects sum to the symmetric projector. Its expected squared report is therefore 21+‖x‖². A faulty pair contributes at most 28. Summing both flag vectors, the per-consecutive-pair second moment is at most 17.5+r²/2+3.5a, including mismatches.

Accumulate the two report sums times 12. Each coordinate is integer by the orbit entries and Clifford signed permutations. A frame of 2304 arrivals needs 126 signed 17-bit words since each group coordinate after scaling has magnitude ≤24. Thus 2142 bits fit in the next frame, with fixed padding, two buffers and one flag retained with the waiting register. A fresh signed permutation can be chosen from a public random tape indexed by pair and flag. Use 42 data frames plus one final drain frame exactly as in 672. This gives n=48384 independent consecutive pairs. Both singletons on mismatch must be processed in the second slot, with sufficient time for two reads. This costs no additional output bits but the slot duration is assumed adequate.

Estimate each vector by .7 times its report sum divided by ng and project onto its ball. Independence and the bias bound give uniform average loss at most

    U=.7²(17.5+r²/2+3.5a)/(2ng²)+r²(.3+.7b)².

[Exact bounds](experiments/ball.txt) give upward ceilings for 10000 U/L. At zero faults the ratio is below .9246, at a=.01 below .9566 and at a=.02 below .9901. At a=.03 the certificate crosses one. This is a finite minimax separation against arbitrary separate estimators on the specified copies, not a pointwise ordering at every parameter. The upper strategy does not need the fault probabilities. The proof grants the comparator the original mixed outputs, not their purifications.

## OPEN

Remove the fair-flag promise, test temporally correlated faults and connect the mixed inputs to physically prepared electron packets. The error margin at two percent is narrow and does not establish laboratory feasibility.
