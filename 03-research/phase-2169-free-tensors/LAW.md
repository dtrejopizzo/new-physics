# Rare outcomes and arbitrary fixed separable tensors
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SG2168](../phase-2168-separable-gap/LAW.md), [ES2167](../phase-2167-exchange-standard/LAW.md). Allocation and axial tuning are exploratory. No independent priority claim.

## FT2169A · CONDITIONAL · Comparison
Use SG2168A with no spread assumption whatsoever. The same tensor T must be physical and separable for all equal marginal vectors of norm ≤R=.15. Keep the same fixed conjugate tetrahedral and exchange instruments, with incomplete pairs erased. We distinguish a common schedule with m exchange pairs out of n=20000 from a comparator free to use all n tetrahedral pairs. Reveal actual occupations and p=.5, δ=0 on the lower-bound side. No gain from fitting T is required for the converse. The upper-bound side estimates unknown p,δ and κ as in ES2167 from the same total N=40000 signal electrons.

## FT2169B · PROVED · Ordered rare-event constraints
Use d_v and g_v of SG2168B. Since opposite cube vertices have equal denominator take one representative per antipodal pair. The four lines have absolute pairwise overlap 1/3 and sum of projectors 4I/3 by sign symmetry. Sort the four d values increasingly. Positivity of d_v+g_v·s throughout the physical ball gives minimum ≥2R for matched occupations and ≥2R/√3 for mixed ones.

For any subset of k lines, summing d gives k plus the contraction of their projector sum with the rotated tensor. A separable tensor is an average of outer products of unit-ball vectors, so the contraction is bounded below by minus the largest eigenvalue of the sum. This gives partial sums at least 2/3, 5/3, 8/3 for k=2,3,4 since the two-projector eigenvalues are 4/3 and 2/3 and removing one projector leaves maximum 4/3.

For matched occupations the two-projector estimate improves. Write the sum as (2/3)P+(2/3)uuᵀ with P the rank-two support projector and u the top unit eigenvector. The P contraction is ≥−1 by separability. The u contraction is ≥−.7 since measuring both registers along the same rotated axis on a marginal polarized oppositely with length .15 gives probability (1−.30+uᵀD₁TD₁u)/4≥0. Thus the two smallest denominators sum to at least 13/15.

## FT2169C · PROVED · Integrated reciprocals
Use the SG2168D prior with radius r=.12 inside the physical ball. Along any axis the normalized projection X has density proportional to (1−X²)³ on [−1,1] by disk integration. Thus E X²=1/9 and E[1/(1−X²)]=7/6 by integrating polynomials. Set f=1 for matched and 1/3 for mixed. With y=4r²f/d²<1 the averaged reciprocal is

    E[1/(d+2r√f X)] = E[1/(1−y X²)]/d ≤ j(d,f)=(1+y/9+y²/18)/d.

Expand through the linear term and bound the remaining positive series after extracting y² by its value at one. This controls rare outcomes even close to the positivity boundary.

The sorted prefix sums dominate those of the following lists:

    matched  (3/10,17/30,4/5,1)
    mixed    (.173,2/3−.173,1,1).

Indeed .173 is rounded down from 2R/√3. For any cutoff c, the sum of (c−d)_+ is the maximum over k of kc minus the k-prefix sum, hence is bounded above by the same expression on the listed values. Integrating this inequality against the nonnegative second derivative of j in c proves the desired upper bound on the sum of j because j and its derivative vanish at infinity. Call the two list averages a and b. This uses no alignment or symmetry of T.

## FT2169D · PROVED · Risk converse
As in SG2168C each integrated coordinate score on double survival is bounded by a for matched occupations. Mixed ones contribute only to z, bounded there by b. Exchange outputs are independent of the marginal parameter at fixed T. With the predetermined schedule, I=(n−m)q²/(2n), P=14/(nr²), integration by parts and coordinate Cauchy–Schwarz as in SG2168D give

    N sup_s E|error|² ≥ 2[2/(Ia+P)+1/(I(a+b)+P)].

The m=0 floor also holds for adaptive menu selection before current occupations because the tetrahedral information dominates the zero exchange information pointwise. One cannot charge the comparator a positive m unless the schedule is fixed in advance.

## FT2169E · PROVED · Axial improvement with existing flags
Keep the transverse estimator and pilot calibration of ES2167. For the z coordinate use the data mean of K Y_z divided by 1.0018, where Y=W/q² and

    K=1+.55(1−2C₁)(1−2C₂).

Every conditional mean of Y_z given occupations and flags equals s_z. Thus E K=1+.55(1−2ep)² lies in [1,1.0036]. The absolute bias is ≤.0018R. On matched occupations K²≤1.55² and the second moment factor is 1−κ. On mixed occupations E K²=.45²+(1−e)2.2 and the factor is ≤1+κ/3. For κ in [l,h] the axial variance numerator can therefore be replaced by

    A=(.47²+.53²)(1−l)1.55²+(1+h/3)(.45²+(1−e)2.2)/2.

Dropping the beneficial denominator in the variance term, add N R²(.0018)² to the ES2167F bound with this A. This is a finite comparison. The small fixed normalization bias should not be used for an asymptotic rate claim.

## FT2169F · NUMERICAL · Matched result
[Exact certificate](checks/control.py), [output](experiments/control.txt). Entries are exchange pairs, separable lower floor and paired upper ceiling in ten-thousandths of scaled risk. At m=6000, leaving 14000 tetrahedral pairs each, the floor exceeds 7.1446 and the original κ range [.65,.68] gives an upper bound below 6.9459. For [.685,.695] the upper bound is below 6.3363. Both ranges satisfy the source positivity condition. The latter interval also separates at m=3000. All inputs and trusted loading assumptions are as in ES2167. The extra postprocessing requires no additional gates.

## FT2169G · ARGUED · Limits
At unrestricted allocation the lower bound is only 5.0990, below both displayed m=3000 upper bounds. This does not extend the unrestricted allocation separation of SG2168 to all tensors. Conversely the common schedule rules out an explanation based solely on selecting axes within the fixed-tensor separable class. Changing the correlation law with s or allowing new instruments remains outside the theorem. The test is not device independent.

## FT2169H · OPEN · Next
The two ordered lists were optimized independently of one another and of the off-diagonal score entries. Determine whether those simultaneous relaxations can be removed, or whether a separable allocation actually matches the paired upper bound. Hardware validation and priority remain open.
