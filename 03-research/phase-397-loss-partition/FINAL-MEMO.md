# CLOSED · Information about the location of loss

## Record check

[396-1](../phase-396-pointer-calibration/FINAL-MEMO.md) reopens for finite budgets. [Search](bibliography/). Priority OPEN. [Exact arithmetic](checks/). The parameter pair below was chosen for a minimax test, not fitted. Keep ideal STRP3 controlled translations and pointer weights. Grant up to 100000 active copies even ignoring release caps and pilot charges. The result addresses calibration, not a lower bound for disk reconstruction.

## LPT1 · PROVED · Aligning the two lost fields

Fix the disk center and an admissible fixed carrier. Let the pre-control transmission be η and introduce a second vacuum attenuation with loss x immediately before field counting. After this, report an empty port as occupied with probability f, retaining occupied ports. The resulting miss probability is d=(1−f)x. Each occupation is thinned independently because splitting each occupied orbital into retained and vacuum-loss modes and tracing the lost pattern implements Bernoulli deletion on the diagonal. Distinct input strings cannot give the same retained and lost strings. Hence the equivalence holds for the conditional pointer state too. Uniform attenuation commutes with passive output basis changes. Pilots have the identical PCA1 product whenever u=η(1−x) is fixed (here u excludes the factor 1−f).

For a momentum k let U=exp(−ik σ_axis tensor D). The one-particle isometry from the input to surviving, early-lost and late-lost modes has blocks

    (sqrt(u) U, sqrt(1−η) I, sqrt(η−u) U).

Exterior powers give the number-preserving dilation on each input sector by expanding the transformed creation operators in order. Set L=1−u>0, p=(η−u)/L. Rotate the two inaccessible outputs by rows (sqrt(1−p),sqrt(p)) and (−sqrt(p),sqrt(1−p)). Their blocks become

    sqrt(L) [I+p(U−I)],   sqrt(Lp(1−p)) (U−I).

The comparison uses a different environment basis for each hypothesis, independent of k, so pointer coherence is preserved. For parameters p,q with transmissions a,b the cross isometry product on an eigenvalue exp(iφ) of U is

    z(φ)=1−J(1−cos φ)+i(b−a) sin φ,
    J=L [sqrt(q(1−p))−sqrt(p(1−q))]².

This follows by multiplying the three blocks. In particular the common surviving port contributes u, and at zero rotation the two dilations coincide.

## LPT2 · PROVED · Full joint affinity bound

Use a common purification of the input. Its output overlap at fixed k equals the expectation of the exterior lift of the cross product, by multiplication of exterior powers. At θ=0 the two axis sectors have identical covariance [[1,r],[r,1]]/2 and zero cross blocks. In the eigenbasis of D their occupation laws factor between sectors by the Wick determinant and inclusion-exclusion. Each individual mean is at most one, and the two sectors have conjugate factors. Thus the one-copy overlap is |m|², where m is the expectation of the product of z(k d_j) over occupied ports in one sector, d_j the two positive eigenvalues of D.

More precisely the weighted sum of the two means with weights d_j² equals Tr([[1,r],[r,1]] D²)/2 ≤ T/2 with T=Tr D² because the off-diagonal of D² is negative. Expanding the real part of the product, the product of real deficits enters with favorable sign. Using 1−cos t≤t²/2 and |sin t|≤|t| gives

    1−Re m ≤ k² [JT/4 + (b−a)² det D].
    1−|m|² ≤ 2(1−Re m).

For n independent inputs sharing the pointer the overlap is the average of |m|^(2n) over its momentum weights, by orthogonality of register labels. It is at least 1−n C/2, where

    C = [JT + 4(b−a)² det D]/208.

Indeed the STRP3 momentum second moment is at most 1/208. To see this, on the infinite lattice of step h=2π/1472 periodize exp(−104 t²) with period h. Its Fourier coefficients are positive by Gaussian integration (the transform solves F'(ξ)=−ξ F(ξ)/208 by integration by parts with F(0)>0). The absolutely convergent cosine series is maximal at zero. Its second derivative there is nonpositive and termwise differentiation of the Gaussian sum gives the stated moment bound. Truncation to indices −128 through 127 discards only squared momenta at least as large as every retained one.

The bound grants joint access to the entire output register and surviving field, hence also their separate marginals. Independent batches multiply the nonnegative overlaps and give the same bound with n replaced by total N. For classically adaptive fresh batches the classical affinity Σ sqrt(PQ) obeys the same lower bound by backward induction on remaining copies: conditional affinity is at least the absolute purification overlap by measurement Cauchy–Schwarz, and multiplying the two lower bounds costs at most the sum of their deficits. This includes either axis and arbitrary common pilot strings. For collective measurements on fixed batches apply the overlap argument directly. Classical total variation is at most sqrt(N C) by Cauchy–Schwarz on the square-root sum and difference (trivial if NC≥1). No assumption of independence of pointer and field reports is used.

## LPT3 · NO-GO · Uniform high-confidence calibration at the stated budget

Take u=.96, f=.0001 and x=.0004 versus .0008, both with η=u/(1−x). The [receipt](experiments/partition.txt) bounds TV by .023643 at 1414 and .198822 at 100000. Equal-prior success is at most (1+TV)/2 by maximizing the decision event. Even the larger budget gives at most 59.9411 percent. Reaching 95 percent would require at least 2049072 active copies under this bound, with no sufficiency claim. Uniform 95 percent confidence within an absolute miss-rate error strictly below half the separation .00039996 would imply that test by nearest endpoint.

For arbitrary estimators the average squared error is at least (1−TV) times the squared half-separation: restrict both laws to their common minimum and minimize the average quadratic pointwise. Thus worst-case root mean squared error exceeds .000178 at 100000. The two points bound estimation on the continuous nuisance family. Other signals, different pointer widths, additional trusted calibration ports or interleaved coherent protocols need separate analysis. This does not contradict population injectivity or exclude robust reconstruction without accurate calibration. Next derive a direct reconstruction guarantee over the asymmetric nuisance family without requiring such a test.
