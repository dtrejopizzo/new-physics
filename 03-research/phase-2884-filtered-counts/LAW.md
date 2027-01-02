# One filtered measurement for the full incident ball
## Record check
[Design](DESIGN.md), [screen](bibliography/), [two tasks](../phase-2883-povm-frontier/LAW.md), [physical gate and signed scores](../phase-2882-uniform-design/LAW.md). Reopen 2883-7 by testing all incident states against the original analyzer. The filter is chosen for uniformity, not to maximize the earlier sum.

## FC2884A · CONDITIONAL · Scope
Keep UD2882P–R. In physical output coordinates the signal is S=BρB* with B diagonal entries √.005 and √.19. The known sea is A=.79X₀+E where X₀ selects the first row and 0≤E≤10⁻⁹I. Compare any one prescribed projective analyzer on the single sector with double and vacuum flags, using an empty terminal POVM after exactly the same capture. Each comparator may have a different emulating design. The design must be chosen without ρ. No loss is charged to the extra passive port.

## FC2884B · PROVED · Uniform box
Write A=aX+bZ in its orthogonal eigenprojections with a≥b. Then .79≤a≤.791 and 0≤b≤.001 by the Rayleigh bounds. For a unit top eigenvector the component perpendicular to X₀ has norm ≤10⁻⁹/.79 by projecting its eigenvalue equation. Hence x=tr XS≤tr XBB*≤.005+.19(10⁻⁹/.79)²<.006. Also z=tr ZS≤.2. Write the prescribed analyzer M=c(X−Z)+tP with P an orthogonal Pauli axis and c²+t²=1. Then |y|=|tr PS|≤2√(xz)<.07 by positivity.

## FC2884C · PROVED · Physical POVM
With p=.9 and q=1−p, split the Z component into a monitored port of intensity fraction p and a remaining arm. The remaining filter is D=X+√q Z. Count after a unitary analyzing the two eigenspaces Π± of

    N=c(X−Z)+(t/√q)P.

The three effects pZ,DΠ₊D,DΠ₋D sum to I. The first splitter is a unitary on the Z arm and one vacuum input. All three clicks are distinguished and the empty result is retained. Neither the incident state nor a parameter tangent enters these settings.

## FC2884D · PROVED · Transfer of payoffs
Take filled payoffs zero on vacuum, g on double and α±β on the M outputs. A constant can always be removed. Write h=α+cβ, j=α−cβ, l=tβ, Δ=g−h−j. By affinity over pure orbital additions the double probability is d=ab+az+bx, single block A+S−dI. The filled mean and second moment are

    dg+(a+x−d)h+(b+z−d)j+yl,
    dg²+(a+x−d)(h²+l²)+(b+z−d)(j²+l²)+y(h+j)l.

For the empty device assign vacuum v=ah+bj+abΔ. Put u=v+h+bΔ, w=u+j−h, and assign the first port payoff f=w+(a−b)Δ/p. On the two other ports use the matching eigenvalues of

    uX+wZ+(l/√q)P = (u+w)I/2 + β N.

The empty mean (1−x−z)v+pzf+xu+qzw+yl equals the filled mean for every input. Squaring before applying D gives empty second moment

    (1−x−z)v² + pzf² + x(u²+l²/q) + z(qw²+l²) + y(u+w)l.

## FC2884E · PROVED · Certificate
For fixed h,j,l,g the filled minus empty second moment is affine separately in x,z,y. It is concave separately in a,b. Indeed the filled expression is separately affine and the empty part is a sum of squares of separately affine functions with nonnegative weights plus a separately affine cross term. The enlarged rectangular domain in B keeps 1−x−z nonnegative even at nonphysical corners. Successive chord bounds therefore reduce nonnegativity to all 32 vertices.

The [exact replay](checks/control.py) treats h,j,l,g as independent to cover every analyzer. At each vertex it reconstructs the homogeneous quadratic matrix by polarization on coordinate vectors and their sums, checks the linear identity and eliminates positive pivots by Schur complements. Zero pivots require the remaining row to vanish. These congruences certify positive semidefiniteness, including singular faces. [Output](experiments/control.txt) covers every vertex.

## FC2884F · PROVED · Uniform information order
At each interior point and tangent take the filled classical score minus its vacuum value. Holding this numerical payoff fixed when differentiating, the expectation derivative and variance both equal its Fisher information J. Null cells have identically zero probability by affinity and interior positivity and may receive arbitrary values. The transferred payoff has derivative J and variance at most J. Cauchy against the empty score gives J²≤J times empty Fisher information. Thus the single fixed measurement dominates the full filled Fisher matrix at every interior input simultaneously. Only the proof payoffs vary with the input.

Integrating along every segment as in UD2882J gives ordered classical relative entropy for every ordered pair. For any finite prior ensemble of interior inputs the mean outcome law equals the law at the average input. Averaging relative entropies to this mean gives the same order for mutual information. This extends to a label correlated with the preparation by using conditional average states. Boundary ensembles follow by mixing in a vanishing amount of the maximally mixed input and continuity of finite outcome entropy. The result compares repeated independent uses with a fixed preparation label as well: replace one use at a time and condition on all other records. In each hybrid comparison the other records have the same law and update only the prior, so the chain rule preserves the order.

## FC2884G · NO-GO · Limits
For this gate no advantage of a prescribed filled projective readout survives in these criteria against the enlarged empty receiver. The result does not imply a stochastic simulation from the signed payoffs, a comparison of all decision losses, or a statement about arbitrary filled POVMs. The next test is whether a decision problem separates these same receivers despite uniform information ordering.

## FC2884H · PROVED · Post-design falsification of decision order
The proposed test in G can already be resolved for these two fixed readouts. Choose the permissible filled analyzer M=P perpendicular to the actual A axis. With B invertible, choose a nonzero real tangent in output space Y in the two-dimensional plane perpendicular to X−Z among traceless Hermitian matrices, also satisfying tr(B⁻¹YB⁻*)=0 (one homogeneous real constraint). Set P=Y/‖Y‖. The equally likely incident states I/2±δ B⁻¹PB⁻* are interior for small enough δ>0. Their captured difference is 2δP. Double and vacuum slopes vanish since tr(adj A P)=tr P=0. The filled singles differ by ±2δ, giving total variation 2δ. The empty tap and vacuum differences vanish while the remaining effects give ±2δ√q because DPD=√q P. Empty total variation is 2δ√q. Thus the best single-copy success for this pair is strictly higher with the filled analyzer than with its filtered counterpart, despite the information order above. This also excludes any state-independent classical postprocessing from this empty record to that filled record. An unfiltered empty projective measurement of P matches the filled success. This check does not compare optimized decision risks. The resulting open question is whether any one empty POVM can simultaneously retain that decision performance and the uniform Fisher order.

## FC2884I · PROVED · A sharp tradeoff with discrimination
For H's pair the empty quantum difference is 2δP in the single sector and zero elsewhere. Matching filled total variation requires equality in |tr EP|≤tr E for almost every positive single-sector effect E (use the trace density for general outcomes). Equality forces support in one eigenline of P. Thus even after refining by the number flag any such POVM is a split projective P measurement, with no more Fisher information than that basis.

Use the population task of UD2882P at p₀=1/37963. In the physical basis the P axis has longitudinal component |n_z|≤2·10⁻⁹/.79 by B and orthogonality to the tilted top eigenaxis (the sine of the Bloch angle is at most twice the perpendicular eigenvector component). Consequently UD2882P gives R≤n_z²<10⁻¹⁶. The filled double-cell lower bound R>.789595 in UD2882S is independent of analyzer. This proves that no fixed empty one-copy POVM can match both the pair discrimination and the population Fisher score of this one filled analyzer. It is a statement about simultaneously retaining two capabilities, not about beating both separately optimized benchmarks. Quantifying the attainable intermediate tradeoff remains open.
