# How much information a local design retains
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1953](../phase-1953-finite-entropy/LAW.md), [1954](../phase-1954-testing-profile/LAW.md), [1486](../phase-1486-sign-experiment/FINAL-MEMO.md). We compare retained information, not ratios of deficits.

## OR1955A · PROVED · Uniform guarantee
Take a probability distribution of disclosed questions i, a faithful normal baseline s, centered Hermitian directions −s≤h_i≤s and equiprobable signs with inputs s±u h_i, 0<u<1. For any feasible procedure ending in a classical output let z be the signed density of the output velocity relative to its baseline, conditional on i. Assume jointly measurable versions. Expectations below use the question law and baseline output. For j of 1953, F=E z² and H=E j(uz) give average central Fisher information and conditional sign mutual information in nats. The same resource class is used for both suprema, including any allowed delayed decoding. For every procedure

    j(u√F) ≤ H ≤ j(u) F.

Indeed |z|≤1 and x↦j(u√x) is strictly convex on [0,1] by its positive power series including the quadratic term. Jensen and the endpoint chord give the bounds with equality respectively for constant z² and binary-valued z² in {0,1}. Thus if F*>0 every Fisher maximizer satisfies

    H/H* ≥ j(u√F*)/(j(u) F*) ≥ u²/(2j(u)).

The last constant also holds in liminf along maximizing sequences. Zero F* forces zero H*. This only concerns the disclosed question, not unconditional information about the joint label.

## OR1955B · PROVED · Global optimization over classical records
Let A_k be countably many traceless pairwise anticommuting self-adjoint unitaries in a tracial von Neumann algebra with faithful normal trace state s. For example use Z on all sites before k and X at k in the infinite spin product trace representation. The question (k,a) has subprobability laws μ_k on 0<a≤1 of total combined mass one. Set h_{k,a}(x)=a s(A_k x). These are dominated by positivity of 1±aA_k and traciality. Require one classical POVM before disclosure, no quantum memory. Keep its whole record since later randomization cannot increase either convex reward.

For any such POVM let v_k be the output density for unit strength axis k. For each finite rational vector c, the square of Σ c_k A_k equals ||c||² I. Thus |Σ c_k v_k|≤||c|| almost everywhere by positivity. Intersect the countably many full measure sets and use density to obtain Σ v_k²≤1. Define

    f_k=∫a² dμ_k,   b_k(u)=∫j(ua) dμ_k.

Then F*=max f_k and H*=max b_k. Indeed the pointwise Fisher reward is Σ f_k v_k² and the entropy reward is at most Σ b_k v_k² by the chord inequality applied separately. Both sequences are summable so positive suprema are attained. Measuring the corresponding A_k realizes either maximum by orthogonality under the trace. With a unique winning axis equality forces its |v_k|=1 almost everywhere, annihilating all other components. Hence the Fisher and entropy optimizer sets intersect exactly when the winning index sets intersect. This follows also for ties since the squared coordinates must be supported on both sets. Tensoring with any faithful normal spectator state preserves the result by slicing effects, including type III spectators. This is not a claim about arbitrary coherent memory.

## OR1955C · PROVED · Sharpness and reversal
Use unnormalized weights (1+δ)/a² on axis 1 at strength a<1 and 1 on axis 2 at strength one, δ>0. At any fixed u choose δ small enough that (1+δ)u²/2<j(u). For small a every Fisher optimizer selects axis 1 while every entropy optimizer selects axis 2. The ratio tends to (1+δ)u²/(2j(u)) as a decreases to zero. Send δ to zero. This proves the universal constant sharp even with unrestricted classical POVMs. For atomless continuous strengths replace each atom by a narrow uniform interval inside (0,1), preserving strict inequalities and approximating the ratio by continuity. Add positive summable weights totaling less than any prescribed tolerance on all other axes, normalizing at the end. Take these perturbations to zero before the two limits. All axes then occur in the experiment.

For a fixed example use weights 21 and 5 with strengths 1/2 and 1. Fisher selects the first since 21/4>5. The [certificate](checks/control.py) proves entropy selects the first at u=1/2 and the second at u=4/5. There is exactly one switch because j(u/2)/j(u) strictly decreases. Indeed it averages 4^(−n) with probabilities proportional to u^(2n)/(2n(2n−1)). Differentiating in log u gives strictly negative covariance with 2n by pairing independent copies. Series converge locally uniformly.

## OR1955D · PROVED · No uniform switch count
Additional question after the two-axis example. Fix any m increasing amplitudes in (0,1). The m+1 functions of a given by a² and j(u_l a) for those amplitudes are linearly independent. Comparing powers a^(2n) for n=2 through m+1 gives a Vandermonde system in the distinct nonzero squared amplitudes with nonzero column factors. Then the first coefficient also vanishes. Thus the evaluation vectors span real space of dimension m+1. Select a basis at interior strengths and solve for signed weights giving first coordinate +1 and alternating −1,+1,... thereafter. Positive weights on axis 1 and absolute negative weights on axis 2, jointly normalized, realize exactly those signs of the differences. Both signs of weights must occur. Analyticity and continuity force at least m changes of winning axis counting the initial interval where Fisher order prevails. As above the strict sample orders survive smoothing and adding sufficiently light tails (choose each tail weight below the least sampled winning value and leading Fisher maximum before normalization). Thus neither a single threshold nor a finite universal count follows from 1954.

## OR1955E · NUMERICAL · Controls
[Output](experiments/control.txt) uses 20 terms of j. Remaining terms are bounded above by the first omitted term divided by 1−x² since denominators increase. Exact rational comparisons establish strict orders at both amplitudes. Only C's concrete brackets depend on this check.
