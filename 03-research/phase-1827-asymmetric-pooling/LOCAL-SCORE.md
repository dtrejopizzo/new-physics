# Locality of the quadratic contribution to adaptive information

## Record check

[Design](DESIGN.md), routes 251–254, [IP](PARITY-DIVERGENCE.md), [IR–IS](SCORE-TRANSFER.md), [HH](SWITCHED-COUNTS.md), [IJ](CAUSAL-DRAIN.md), [screen](bibliography/). Reopen IS by resolving the leading field correction by its slot support. The posterior cutoff, coefficient rescaling and period tests were chosen after analysis. Priority OPEN.

Keep IS's hypotheses, including independent attenuated source labels, local parity, classical feedback and no other inter-slot quantum storage. At a fixed prior point and direction let X_i be the sum of the two unscaled IS labels at slot i, so X=Σ X_i/√n. Write Y_i for the complete local record, g_i=Eν[X_i | Y_≤i] under independent slots and g=Σ g_i/√n. Given the history, the next local measurement is fixed. Under ν later observations give no extra label information once the current outcome is given. Hence g=Eν[X|Y]. Put v=4/3, bounding E X_i².

## AP1827IT · PROVED · Which slots contribute

Let μ be the shared experiment and f its predictor. The normalized directional Fisher information equals

    Σ_i Eμ(2X_i g_i−g_i²)/n + 2 Eμ Z + Eμ(f−g)²,
    Z = Σ_{i<j}(X_i−g_i)g_j/n.

This follows by completing the square, since future labels are independent of past records. For the two coordinate directions summed, the first term is bounded by HH's pointwise trace ceiling. Indeed conditional on any history freeze the incoming conditional bath state at the operating point. It is independent of the fresh label and its law is the same for either directional representation, since marginalizing the earlier labels gives the actual source states. Only varying the current source gives a local score Eμ[X_i | Y_≤i]. Regression optimality bounds the diagonal reward by its second moment. IK's simulation applies with this fixed ancillary state: after moving mandatory loss to the input, the retained local source dimensions and an independent ancilla simulate the slot. Conditioning earlier measurements can change the ancilla but cannot correlate it with a fresh source. This is a bound on the diagonal reward only. It does not ignore derivatives of the past in the full score.

Under ν, Z has mean zero and second moment ≤v²/2. In the filtration including past labels, the summands grouped by j are martingale differences because g_j has conditional mean zero and conditional second moment ≤v. The preceding residuals are themselves orthogonal martingale differences with second moments ≤v. Summing j−1 gives the bound.

### Resolving the field by degree

In IP notation scale the off-diagonal covariance C−Q by a formal variable s and twirl the resulting density by slot parity. In finite compression this is a polynomial by Wick determinants. Let its coefficients be T_k, with T_0=σ. In the inner product tr(U* σ^(−1/2) V σ^(−1/2)), distinct degrees are orthogonal: IP applied to two scales s,u gives the average of det(I+su X_field D X_field D), a polynomial in su alone. Extend polynomial identities beyond the physical neighborhood of zero only for estimates. No positivity at large scale is assumed.

In a slot-adapted basis the coefficient of (su)^k is the sum of |det X_field[I,J]|² over k-element row and column sets with even combined incidence at every slot. This follows by principal minors, Cauchy–Binet and sign averaging. Degree one vanishes. Degree two involves precisely two slots i,j, since every cross entry has different endpoints and the two edges must be parallel as undirected edges. The corresponding density coefficient T_ij is the two-slot degree-two correction tensored with the other reference factors: this follows by expanding Wick moments on local even words, with odd words killed by twirling. Each one-slot partial trace is zero. Its squared weighted norm is at most 2H_ij²: one row and column per slot gives H_ij² and the two directed cases each contribute at most H_ij²/2 by the second elementary symmetric polynomial of squared singular values.

For any bounded label-record test W, a signed coefficient of weighted norm d changes its expectation by at most d√Eν W². Apply IP's dual measurement inequality to the signed density conditional on fixed labels, then average by Cauchy–Schwarz. This also bounds the remainder after subtracting degree two. For the continuum take finite local compressions as in IP. More explicitly, the coefficient functionals on finite local polynomials agree on overlaps by Wick restriction. Their uniform weighted bounds extend them by continuity, then by normal extension to the common bidual. For the two-slot terms the tensor description passes to these limits. This argument uses the norms as upper bounds and requires no infinite-dimensional density.

### Adaptive cancellation

In E Z against T_ab, a summand (X_i−g_i)g_j vanishes unless {i,j}={a,b}. If j>b, its last factor is conditionally centered on a fresh independent slot. If j<b, marginalizing the future erases the correction by its zero partial trace. For j=b and i≠a, the independent slot i has posterior mean g_i even in the signed integral: fixing a record path, the likelihood factor of that slot separates and all later settings depend only on its recorded outcome, never its hidden label. Integration in X_i gives zero. These statements hold on the product of local even instruments, so reordering fermion factors contributes no sign. They extend to outcome kernels by conditional integration.

For the surviving pair the ν second moment is at most v². Since H_ij≤2/[(P−1)|i−j|]², the absolute quadratic contribution to 2 Eμ Z is bounded by

    (2√2 v/n) Σ_{i<j} H_ij ≤ 8√2 v/(P−1)².

This bound is independent of train length and applies only to the quadratic part of the cross reward.

## AP1827IU · CONDITIONAL · Higher orders and causal risk

Let b,h be IP's constants. At any a≥1 with 2a²h<1 define

    t(a)=n a⁴ [h b²/2 + 8ζ(4)/((P−1)^4(1−2a²h))],
    c(a)=t(a)/(1−t(a))   when t(a)<1.

IS's determinant majorant applies at a by scaling X_field (the absolute determinant estimate does not need a physical state). Thus the squared weighted norm of degrees ≥3 at unit scale is at most R=min_a c(a)/a⁶ over any tested finite set, by coefficient orthogonality. Their total effect on 2 Eμ Z is ≤√2 v√R. The full joint chi-square is at most c=c(1).

For c<10⁻⁴, bound Eμ(f−g)² by (13√c+.001)². In IR's clipped posterior proof take M=7 and split at likelihood ratio 1/3 instead of 1/2. Both regions now cost at most 3M² times their respective chi-square contributions since 4r≤3(1−r)² below 1/3. The IS exponential estimate at ±5 gives log moment ≤17, so the second and fourth excess moments of (|X|−7)₊ are at most 4 exp(−18)/25 and 48 exp(−18)/625. The true predictor clipping error has μ norm below .0001. The ν predictor clipping error under μ has squared norm ≤ the second excess moment plus √c times the square root of the fourth, by Jensen under ν and marginal likelihood transfer. This is below .0009². Add the three norms.

The [rational check](checks/local_score.py) uses √2≤3/2 and integer scales 1 through 20. Add twice the directional penalties to HH's prior-normalized information, as in IS. At period 500 this gives independent scaled minimax risk above 3.94 versus IJ below 3.94 on the bare sharp field. Periods 450 and 12 fail this sufficient test [receipt](experiments/local_score.txt). No threshold or device claim follows.

OPEN. Higher degrees and the posterior correction still use global norm bounds. A connected estimate must also remove disconnected field factors in the posterior denominator before claiming a length-uniform theorem.
