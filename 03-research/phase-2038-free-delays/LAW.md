# Free propagation delays in two-arm phase estimation
## Record check
[Design](DESIGN.md), [search](bibliography/), [clock reduction](../phase-2037-free-clocks/LAW.md), [physical comparator](../phase-2036-slew-frontier/LAW.md). The radial weights were changed after a failed envelope test. No priority assertion.

## FD2038A · PROVED · Geometry
Keep FC2037A including two ports, two lossless frequency-independent mixing stages, identical gated capture, stationary b in [0.028,0.054] and gain g in [0.9,1]. For each fresh trial allow both propagation delays and both gate centers independently in [0,1] in half-aperture units, plus all optical angles or off, with classical feedback. Use squared phase loss on [−0.8,0.8] radians and 100000 trials. For one row let a≤b' be its ordered absolute distances from the clock to the two delays. Work on the larger domain
    x=a², y=1−(b')², s=x+y≤1, x,y≥0.
The two rows may use independent triangles. Keep the original arm identities when undoing each ordering. Evenness of the packet components gives the cosine response and permits absolute distances.
The origin corresponds to distances 0,1. If both rows are at this corner, each assigns the near arm either to the same physical arm or to the opposite one. In the first case use coincident endpoint clocks and in the second use distinct endpoint clocks with physical delays 0,1. Both choices reproduce the two row responses with the original mixer coefficients. Carrier phases common to an arm are absorbed into that arm's input phase. In particular the two rows are never independently optimized on the corner-corner term.

## FD2038B · PROVED · Polynomial control net
Use the constant-baseline path and seven real entries of X,Y,Z from FC2037D. Approximate each cosine moment as a polynomial through degree eight in squared distance, as certified in H. Thus the seven entries form a vector polynomial P of total degree at most 16 on the triangle. Write wᵢⱼ for the multinomial probabilities of counts i,j,16−i−j with probabilities x,y,1−s. Then
    P=Σ wᵢⱼ Cᵢⱼ.
For a monomial x^a y^b its coefficient at i,j is
    binom(i,a) binom(j,b) / [binom(16,a+b) binom(a+b,a)]
with zero for insufficient counts. Indeed taking expectation counts disjoint subsets of trials assigned the two specified outcomes. The same weights apply to every entry, hence to both excess and slope for fixed controls.

## FD2038C · PROVED · Retaining the corner
For n=i+j>0 set
    λ_n=(n/16)[1+(16−n)/100],   Rᵢⱼ=C₀₀+(Cᵢⱼ−C₀₀)/λ_n.
The total residual weight is
    q=Σ wᵢⱼ λ_n=s+0.15s(1−s)
because n is binomial with 16 trials and probability s. Thus s≤q≤1 and
    P=(1−q)C₀₀+Σ_{n>0} wᵢⱼ λ_n Rᵢⱼ.
The initial choice λ_n=n/16 gave an upper certificate above the target by over 300 millionths on the last phase slab. That relaxation did not refute the comparison. The adjusted weights keep a convex decomposition while moving extrapolated controls closer to the physical corner.

## FD2038D · PROVED · Exact rather than polynomial corner
Let E be the error vector of the polynomial, true minus approximate. Keep the true corner C₀₀+E(0,0). For s>0 add the same vector
    E(0,0)+[E(x,y)−E(0,0)]/q
to each active residual. This restores the exact response since the weights sum to q. If value error at the origin is bounded by ε and each partial derivative error by δ then the correction is at most ε+δ, using the straight segment and s≤q. The bound is applied before the phase factors and the optical quadratic form. At s=0 only the actual corner is needed. Section H bounds all corrections, including the small replacement of the ratio k in Y, by 0.000005.

## FD2038E · PROVED · Positivity and information
Take the product of the two row decompositions, whose weights are independent of the phase for each fixed conditional action. The corner-corner contribution obeys FC2037C and PR2035D by A. Whenever a residual occurs, relax each row to complex coefficients of absolute sum at most one. This follows from Cauchy–Schwarz on the splitter column and the appropriate recombiner row. Their order may now be chosen independently.
Apply FC2037E's support bound to every padded residual and take the largest support for each slope. The two resulting polygons, corner and residual, bound each row's excess and path derivative jointly. The test in H checks every residual-residual and residual-corner vertex pair. In particular all four cell probabilities are strictly positive even on these synthetic pairs. Affinity and convexity of the cell information in FC2037A give throughout the full two-arm experiment
    F ≤ (1293+35|θ|+500θ²)·10^(−6).
This is a common upper bound. It does not imply that endpoint delays attain the optimal information for every phase.

## FD2038F · PROVED · Finite risk and lifetime
By conditional score additivity and the cosine-squared prior integration in PR2035D the enlarged direct minimax risk exceeds 0.006677 radians squared, including biased estimates. It is below 0.011100 by inclusion of MC2033E's calibrated direct protocol. The sign-controlled stored receiver of SF2036F achieves less than 0.006669 when survival through the early wait and balanced pulse is at least 0.996. This compares a physically specified attenuation and control model with a direct receiver allowed free retuning of both delays, clocks and angles. The strict lifetime crossing of SF2036E persists since the two inequalities bracket the new direct optimum. Its lifetime cannot be smaller than with fixed delays.

## FD2038G · OPEN · Additional paths
The corner argument uses two actual arms and the unitary relation between their two rows. With three or more paths, each row could put different subsets of arms in the near and far groups. Neither a single two-arm mixer nor an independently optimized pair of row polygons is justified as a sharp corner comparator. A reduction preserving the joint constraints or a direct design defeating the risk certificate would reopen this question. No universal passive ceiling, experimental lifetime or macroscopic gain follows here.

## FD2038H · NUMERICAL · Error and arithmetic certificate
[Code](checks/control.py), [output](experiments/control.txt). Use the kernel enclosure of FC2037H. For squared distance z the cosine series has terms (−1)^j z^j t^(2j)/(2j)! at band coordinate t. On [0,1] the first omitted value and derivative errors after integration are bounded by 24·9/18! by alternating remainders. Each retained coefficient error is below 4·10^(−9) by the same kernel, square root and rounding bounds as FC2037H. Thus moment value and derivative errors are below 4·10^(−8) and 4·10^(−7), respectively. Reflection z=1−y preserves these bounds. The computed moments and derivatives have magnitudes below 5 by their coefficient sums. For a product of two moments the value and partial derivative errors are therefore below 5·10^(−7) and 5·10^(−6). Section D costs at most their sum per product. There are at most six products per entry with coefficients of magnitude at most 0.9P₀<0.05, where P₀ is the prefactor of PR2035A. Thus the error is below 0.000002 including π rounding at fixed k. Changing the polynomial k from 0.324070 to the true value in [0.324068,0.324072] costs at most another 0.000002 by linearity and the verified bound one for each transformed X entry. The padded boxes cover both errors.
The 153 controls include one corner and 152 residuals. The script uses exact fractions for the net and outward scaled integer operations as in FC2037H on 80 closed phase slabs. The minimum residual slack is reported in millionths of information per trial. The distinct and coincident corner comparisons use the earlier certified bounds. No grid evaluation substitutes for a whole-cell estimate.
