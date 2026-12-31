# CLOSED · Phase-free information from two collected lines
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1454-3](../phase-1454-blind-phase/FINAL-MEMO.md) by keeping both arms. Follow the [1452](../phase-1452-hidden-reference/FINAL-MEMO.md) continuum embedding and [1453 A](../phase-1453-fixed-charge/FINAL-MEMO.md) fixed pair charges, half emission, uniform 4/5 capture and continuous t prior. The common phase is uniform on the circle, redrawn independently on each shot. No pilot knows it. Both sides retain all 32 collected modes until j, with perfect storage. No terminal register or loss access. The earlier 14-mode budget is relaxed explicitly.

## PF1455A · PROVED · Coincidences without a phase estimate
For the general calculation take m even, one register electron with density (I+tG)/m for a balanced Hermitian involution G. At m=16 use the original G_j. Rotate signal and bypass by the same eigenbasis change after disclosure. Conditional on the angle the occupied bath graph is invariant under this simultaneous change up to determinant phase. The electron is now in index i with probability (1+t g_i)/m, signs g_i=±1. Every other index has just one input electron across the two lines and cannot double click. Index i double clicks with probability

    D = η² λ / 2 = 4/25.

Indeed the determinant of the two collected amplitudes from the source and bath has magnitude η√(λ/2). The common angle cancels. Reporting the sign of this unique coincidence and zero otherwise has Fisher information D at zero. This already exceeds the unrestricted independent-sign ceiling 0.113487 of 1453 A. The independent ensemble is not invariant under the same index rotation, because independent phase choices destroy the graph symmetry. The two hypotheses have identical input occupation statistics and identical one-body density. All later comparisons of Fisher information refer to the center, or equivalently nine times optimal mean quadratic improvement for the uniform prior.

## PF1455B · PROVED · Exact optimum after common phase averaging
At angle zero order each pair as signal, bypass. Conditional on i the pairs factor in even occupation blocks. At an ordinary site the vacuum probability is 2/5 and the one-particle block is

    B = [[1,√2],[√2,2]]/5.

This is the outer product of the transmitted bath column. At i, add 2/5 to the signal one-body occupation and subtract D times the identity from the resulting one-body matrix to remove the double sector. The single block is C=B+diag(2/5,0)−DI and the vacuum probability is 4/25 by normalization. The phase acts by multiplication on the bypass coordinate. Thus averaging retains exactly equal total bypass counts on bra and ket. Local charge blocks were already separate.

Exclude doubles, whose contribution is D. Let n sites be singly occupied and k of these use bypass. For a specified set of n sites factor out the baseline weight

    w=(2/5)^(m−n)(3/5)^n Bin(n,k;2/3)/m,

where Bin denotes a probability mass. On the k-subsets of these n sites let u be the uniform unit vector. An ordinary product gives uu* before the source sum. A source at a vacant site multiplies this by 2/5. At a single site i, entrywise ratios C/B are 11/5, 1, 3/5 for neither, one, or both bypass indicators x,y. This is 11/5−6(x+y)/5+4xy/5. Write r=k/n and v_i=(x_i−r)u. The source term becomes

    a uu* + b(u v_i*+v_i u*) + c v_i v_i*,
    a=(11−12r+4r²)/5, b=(−6+4r)/5, c=4/5.

For n=0 set r=0 and omit site terms. The vectors sum to zero and their Gram matrix is β(I−11*/n) with β=k(n−k)/(n(n−1)) for n>1, zero otherwise, by sampling without replacement. The central matrix after factoring w has eigenvalues A=(m−n)2/5+na on u and B₁=cβ on the span of the v_i. No tangent lives outside these spaces.

Let s be the sum of signs on single sites. The tangent on u is (a−2/5)s, the cross vector is bΣg_i v_i and the residual block is cΣg_i v_i v_i*. The vector before b has squared norm β(n−s²/n). The residual block has squared Hilbert-Schmidt norm c²β²(n−2+s²/n²) by squaring Gram entries. Uniform n-subsets have mean s² equal to z=n(m−n)/(m−1). Applying the symmetric logarithmic derivative formula of 1453 A gives the exact optimum

    F = D + E[ ( (a−2/5)² z/A
          + 4b²β(n−z/n)/(A+B₁)
          + B₁(n−2+z/n²) ) ] / m,

where n is binomial (m,3/5), k conditional binomial (n,2/3), and both final terms are omitted at β=0. The spectral measurement may depend on j and conserves total bypass charge. No inter-line phase reference is required, though arbitrary joint operations within sectors are assumed.

Counting both lines separately in the rotated basis instead gives an exact classical benchmark. Relative to the ordinary word the single-source likelihood ratios are 2/5,11/5,3/5 for empty, signal, bypass. Subtract 2/5 from each to form a vector h. Its sum is H and squared norm J. Conditional on n,k, uniform assignments of the signs give mean squared signed likelihood sum (mJ−H²)/(m−1). The word likelihood denominator is 2m/5+H. Hence the count information is D plus the expectation of that squared sum divided by m(2m/5+H).

[Exact sums](experiments/local.txt) at m=16 give 0.193671≤F_count<0.193672 and 0.271503≤F<0.271504. The latter exceeds 2.39 times the independent optimum. This establishes a gap for this counting basis, not every passive optical network.

Post-design limit: as even m grows the two values tend to D and D+(3/5)(4/5)(2/3)(1/3)=4/15 respectively. Indeed A≥2m/5 and z≤m, so the first two terms in parentheses are uniformly bounded. In the count expression J≤4m also gives an O(1/m) correction. The normalized last term differs from c(n/m)r(1−r) by O(1/m) uniformly by the formula for β and z≤n. For n≥1 the conditional mean of r(1−r) is (1−1/n)2/9. This controls the limit without interchanging infinite-sea traces. Growing m increases the physical resources.

## PF1455C · CONDITIONAL · A paid test using coincidences alone
After deriving D, choose 600 independent fair endpoint shots per j to fit fixed unknown polarity by the sign of the sum of t times the raw coincidence sign. Allow independent inversion probability ≤0.005 on the reported sign. Each product has mass 1−D at zero and wrong mass ≤0.005D. Markov on ten to the negative sum bounds any polarity failure by 15(1−D+D(0.995/10+0.005·10))^600. No phase training is used.

Freeze the orientations. Use 91000 fresh tests with z_report equal to the corrected coincidence sign divided by three, zero on failure. Require mean 2t z_report−z_report² above 0.015. Apply [1452 C](../phase-1452-hidden-reference/FINAL-MEMO.md) with exponential parameter 0.07, L≥0.99D, R=D and independent ceiling 0.113487 for any clipped receiver. [Receipt](experiments/local.txt) gives false positive ≤0.000143 and false negative ≤0.000116 including training. These model bounds assume trusted rotations, efficiency and no false coincidences. They require no hardware implementation of the optimal joint measurement.

The common state is a mixture of Slater determinants. Coincidence statistics alone admit a classical simulation. Next determine whether passive processing can attain the sector optimum, and how far storage can be reduced without losing the gain. All gates OPEN.
