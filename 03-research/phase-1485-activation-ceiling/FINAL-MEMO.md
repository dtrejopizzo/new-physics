# CLOSED · A uniform ceiling for weak activation
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1484-4. Preserve the 1471 disk, known sign law, trusted collection, and one gate per copy. Allow any passive four-mode embedding with arbitrarily many vacuum ports and complete simple-wedge readout on the expanded space as in 1484 D. Include adaptive passive counting and classical history, without inter-copy quantum processing. Use the worst isotropic bath at charge three, and grant its parameters. Post-design refinements include the finite risk exclusion and extension beyond symmetric laws.

## AC1485A · PROVED · A score bound for hidden channel labels
Write P=56/625, Q=87/1250, C=P+Q, H=1/25 and J=2H²/C=4/199. For a label distribution with largest mass (1+t)/2, 0<t<1, write the physical channel as M=(1−t)B+tA. Here A is the dominant unitary and B puts half on that label and distributes the remaining half proportionally over the others. B is passive by 1477 A. Its pair simulations pull a simple effect back to mixtures of simple effects even before compression to the input, since pinching an endpoint gives simple conditional words and double flips use local phases. Let A,B,M also denote the resulting probability records from the same chosen measurement. In particular A≤2B pointwise.

At disk center use S_X for a two-component likelihood score. For arbitrary pulled-back effects E, with informative diagonal entries a,b, the slope length is 2H|E_AB|≤H(a+b). Its integral over outcomes is at most 2H and the probability is at least P(a+b). For B, simple refinement also gives blind mass at least 2|E_AB| by the Pfaffian relation, hence probability at least 2C|E_AB| after summing refined contributions by triangle inequality. Thus ||S_A||≤H/P and ||S_B||≤H/C. Zero central mass implies zero slope throughout the disk. Consequently for central Fisher traces I,

    I_B≤J,     T=I_A/J≤C/P,     ∫ A S_A·S_B ≤ (H/C)·2H=J.

These inequalities are conditional on each receiver choice. The score of M is the posterior average. Expanding the square gives

    I_M=(1−t)I_B+tI_A−t(1−t)∫(AB/M)||S_A−S_B||².

Since M≤(1+t)B, Cauchy-Schwarz in A gives, for T>1,

    I_M/J ≤ 1+t(T−1)−t(1−t)/(1+t)·(T−1)²/T.

For T≤1 convexity alone gives one. The displayed function increases since the derivative of (T−1)²/T is 1−1/T². At t=.1, including symmetric s=.4, substitution of C/P gives the universal ratio ceiling 1287001/1225840 < 1.05. The flagged convex upper bound was 1207/1120. Thus discarding the hidden mixture label has a quantitative cost whenever the dominant unitary outperforms the passive bound.

## AC1485B · PROVED · Both embedding endpoints
For symmetric s=.4 let τ be the projected endpoint area of 1483. In addition to A the excess ratio is at most (87/560)τ by 1483 C. For the opposite end choose principal vectors of the endpoint pair against the image V. In V replace the corresponding two basis vectors by those endpoints, leaving the other two fixed. This gives a full-area isometry V₁ with the same input coordinates. The overlap of the two exterior-square isometries is diagonal in the induced principal basis with entries at least τ (products of distinct principal cosines including two ones). Their operator distance is at most δ=√(2(1−τ)). This also holds for zero singular values by completing the basis. Ancillary modes outside V₁ can be deferred to readout in the comparison experiment, so 1482 gives trace ≤J.

On the two-particle block, the center and each tangent change in trace norm by at most 2δ and 4Hδ respectively by expanding the isometry difference. Other charges may be resolved and dropped since blind. The Fisher trace maximizes the integral of twice a vector test function dotted with the slopes minus its squared norm times probability, by completing the square. Evaluate both experiments at the actual maximizing score of the first, bounded by ρ=H/P. Measurement contracts trace norm to integrated absolute values, giving excess ratio at most

    (16ρH+2ρ²)δ/J.

Take the minimum of these two area bounds and A's excess, not their sum. The full-area continuity estimate is loose. In particular a four percent central gain would require τ≥112/435 and a strictly positive shortfall from one as recorded in the [certificate](experiments/local.txt).

## AC1485C · PROVED · Finite and asymptotic risk exclusion
At parameter vector θ, a branch X with central score bound u has trace ≤2Hu/(1−u²||θ||²). Indeed for each nonzero slope length l with direction v, the probability is at least l(1/u+v·θ). Bound l² divided by this by lu(1−u v·θ)/(1−u²||θ||²) and sum, using zero total gradient. Use u=H/C for B and H/P for A. For M average these upper bounds with weights 1−t,t by convexity. This step grants the mixture label for the finite bound. The resulting bound holds conditionally and adds over n trials.

Use the 1478 product cosine-square prior with half-width b=.7 and r=||θ||. Integration by parts gives coordinate second and fourth moments b²(1/3−2/π²) and b⁴(1/5−4/π²+24/π⁴) by expanding the cosine square and integrating monomials twice recursively. Independence gives E r⁴ as twice the coordinate fourth moment plus twice the squared coordinate second moment. Thus

    E[1/(1−u²r²)] ≤ 1+u² E r² + u⁴ E r⁴/(1−2u²b²).

Add prior trace 2π²/b², then bound worst risk below by four divided by the total information using the score integration by parts of 1471 C. For n=100000 and t=.1 the [check](checks/local.py) uses 9.86<π²<9.87 and gives risk >.001792. The passive estimator attains at most .00199. Hence a ten percent reduction relative to optimal passive minimax risk is impossible. This compares upper and lower bounds in the conservative direction.

For leading risk instead use A at the center, inflate by 1/(1−||θ||) by affine positivity and shrink the prior as in 1482. The leading constant is at least 243942160/1287001. Relative to 199 the reduction is less than 4.8 percent. Neither result excludes small strict gain.

## AC1485D · OPEN · Remaining decision
The same ceiling applies to the six-mode outer relaxation. It excludes large gains at the specified noise level, not at arbitrary channel strength. A sharper obstruction would need to control the score mismatch across the three passive pair simulations simultaneously or exploit the geometry of compressed signs. No optimizer or physical improvement at intermediate area has been established.
