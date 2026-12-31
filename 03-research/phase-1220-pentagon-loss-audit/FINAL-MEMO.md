# CLOSED · A spectral witness with privately routed losses

## Record check

[Design](DESIGN.md), [screen](bibliography/), [cyclic decoder](../phase-1219-pentagon-phase-transfer/FINAL-MEMO.md), [matched hull](../phase-1212-matched-slater-reduction/FINAL-MEMO.md), [private routing precedent](../phase-598-blind-port-twirl/FINAL-MEMO.md). Fix the PT1219 decoder, reporting zero on all other strings. This tests that specific linear reward. An optimized alternative decoder is outside this witness.

## PL1220A · PROVED · Exact spectrum

Represent the two-particle ancillary input by a skew amplitude array x on five coordinates with zero row sums, norm squared Σ_{j<k}|x_jk|². This is the six-dimensional exterior square of the orthogonal complement of the constant vector, by PT1219A. Define r_jkl as the unit phase of (c_{l−k}−c_{l−j}) conjugate(c_{k−j}) in the notation there. The two sector contributions coincide for every input since both sides have the same embedding. The prior-averaged score operator H has quadratic form

    ⟨x,Hx⟩ = (1/20) Σ_{j<k,l} Re[conjugate(r_jkl)(x_kl−x_jl) conjugate(x_jk)].

Indeed each basis amplitude carries the factor 1/(2√5), and the factor 1/2 from averaging a quadrature is canceled by the two sides. Reversing the edge reverses both skew factors, leaving the term unchanged.

Translations of the five labels and multiplication by two preserve the form since c_{2n}=i c_n. In the Fourier basis on the one-particle complement the four frequencies are 1,2,3,4 modulo five. Their six unordered pairs have sums 0 twice and every nonzero frequency once. Thus on the four nonzero lines H is scalar with a common eigenvalue by transitivity of multiplication by two. On the two zero-frequency lines together, the normalized arrays c/√10 and conjugate(c)/√10 (entry at jk indexed by k−j) diagonalize H since their multiplier eigenvalues are opposite imaginary units. The first has eigenvalue a=(2+√2)/10 by PT1219B. The second has eigenvalue zero: on edge 01 the unnormalized products are −1,−1,1−i,2i,1−i. Conjugating these while retaining the original report gives contributions 1,1,0,−2,0. All other edges are equivalent.

To take the trace project the coordinate vectors by P=I−ss*. The inner product of P e_j ∧ P e_k with P(e_k−e_j) ∧ P e_l is 2/5−δ_kl−δ_jl by the two-by-two determinant. Thus each edge contributes [6/5+2√2/5]/20 to the trace using the same five phases. Consequently

    Tr H = (3+√2)/5,    b=(Tr H−a)/4=(4+√2)/40,

and the spectrum is a,b,b,b,b,0. Both exceptional lines are matched pure states by PT1219A and conjugation. Their projectors are therefore invariant under the real structure of MR1212B. The remaining projector is invariant by subtraction. MR1212C now gives the exact matched convex Gaussian maximum for this fixed decoder

    g=(a+b)/2=(12+5√2)/80 < 239/1000.

It is attained by the half projector onto a real top eigenvector and any real unit b-eigenvector. The coherent maximum is a>341/1000. This sharpens the fixed-report audit only. The uniform bound in UP1218B still applies when reports may change.

## PL1220B · PROVED · No per-port efficiency input

Take fresh independent quadrature phases, kept secret from the apparatus, and an independent uniform permutation of the ten outputs before detection, undone on the recorded labels. For each launch conditional on all previous data, suppose physical occupation detection is classical deletion of clicks without additions. The probability of retaining the full incident triple may depend arbitrarily on its physical subset and history, with correlated losses permitted. The detector has no current private label, phase or routing information beyond that subset. The input state is selected before these random choices, with the matched null required conditionally. Ideal total number is three. Thus the probability q of a full record after averaging the permutation is the uniform average of the 120 physical subset survival probabilities, identical for every logical triple. Partial records give zero in the following statistic. This is a classical diagonal detector assumption, not a claim for coherent backaction.

Let C be the indicator of exactly three recorded clicks and let Y=w·r−(29/100)C, with r zero outside triples. Include every launch. The ideal conditional mean of Y is at most −0.051 q on the null and at least 0.051 q for the coherent target. No estimate of q enters the statistic. For a concrete continuum aperture use PT1219C with ΩT₀=200π. The coupling error is at most 10/40000 per launch before deletion. Routing and common conditional deletion kernels preserve this bound. The length of the Y interval [−1.29,0.71] is two, so mean errors are at most 1/2000. The same conclusions hold with any additional conditional total variation error ε at cost 2ε in the mean.

For N=100000 reject the null when the average Y exceeds 0.0085. With ε=0 the null mean is at most 0.0005 even at zero survival. Under the target suppose the predictable average q is at least 1/3 almost surely. Its mean drift averaged along the realized history is then at least 0.0165. Both margins are at least 0.008. Each one-sided error is bounded by exp(−N·0.008²/2)=exp(−3.2)<1/20. Indeed the log conditional moment generating function of the centered increment has second derivative equal to the exponentially tilted variance, at most one by the interval length. Integrating twice and iterating conditional expectations proves the bound by exponential Markov. The threshold can be shifted up by 2ε for soundness with an independently justified error cap, decreasing the power margin by 4ε. The survival floor is needed for power only. For example independent common transmission 7/10 gives q=343/1000, above the floor. No calibration launches for efficiencies are used.

## PL1220C · NO-GO · Leaking the phase breaks the test

If deletion may depend on the current secret probe, use the uniform mixture of six coordinate Slater determinants on the ancillary input. It is matched and has strictly positive probability for an informative triple at some probe giving reward one. For example edge 01 and singleton 0 have identical basis amplitudes up to a minus sign and report −X. The probe w=−X makes them constructive. The uniform mixture has positive variance of x_01 because that coordinate is a nonzero linear functional on the exterior space. Retain only such positive-score events and otherwise erase. This already invalidates the claimed nonpositive ideal drift. More strongly, every informative triple admits a quadrature phase with score at least 1/√2. At that phase its probability is at least the contribution from the cyclic vector with mixture weight 1/6, since the identity mixture contains that ray. The cyclic state's two mixed-count sectors have total prior mass 3/4 (each of the two signal branches has outer extreme mass 1/4 by the balanced split). Selecting one maximizing phase per triple therefore retains probability at least (3/4)/24=1/32 because the chosen interference term is nonnegative. Erasing all other trials gives mean Y at least (1/√2−0.29)/32>0.0085. This attack uses forbidden side information and illustrates the independence requirement.

## OPEN

The ten-port receiver, input charge and one-body matching, trustworthy phase randomization, routing and deletion model remain assumptions. The calculation prices unknown survival but does not establish a laboratory implementation, a device-independent test, an optimized comparison across networks or priority.
