# A paid pilot on intermediate annuli
## Record check
[Design](DESIGN.md), [screen](bibliography/), [local minimax problem](../phase-2140-split-price/LAW.md). The three cycle readouts and the uniform rectangular extension were selected in analysis. No priority assertion.

## PP2141A · CONDITIONAL · Target
Use SP2140A's two designs separately with n balanced sites. Keep the same settings on all sites, independent input copies, known capture, ideal control and collective access. The stationary bath (γ,β) ranges over [1/2,1] × [9/80,9/40]. Only the bounds r≤t=|s|≤R are given, where R→0 and √n r→∞. All limits below are uniform over this set. Put z=γβ and l=log γ. Evaluate SP2140B's a,c,d at the true bath and write

    K(γ,β)=2/a + 1/(a−c²/d).

There exists one adaptive record with n E|ŝ−s|²=K(γ,β)+o(1). If R≥2r eventually, the minimax limit over this experiment equals max K on the rectangle. No claim of pointwise minimax optimality on a boundary or a sphere of exactly known radius.

## PP2141B · PROVED · Uniform geometry
The central density is affine in z, so G gives uniform faithfulness by endpoint interpolation. The transverse derivative in log γ at fixed product has nonzero 1,2 entry in the block indexing of the script. The longitudinal signal derivative has nonzero occupancy expectation and the corresponding split derivative vanishes. Hence the triples of signal and split tangents are linearly independent in the direct-sum Jordan metric. Their Gram is positive definite. Compactness gives positive uniform margins for d and a−c²/d. The product derivative of the central state is nonzero by G. All score coefficients, inverse matrices and their first two derivatives are bounded in a small neighborhood, including along the unit direction sphere. We use smooth physical formulas extended a small distance for Taylor estimates.

## PP2141C · PROVED · Pilot without divisions by measured small signals
Use m pilot sites, rounded up to a multiple of 72. Divide into three groups of complete rotation cycles. Write O for the loader, q=.99η/4 and H_ij=(|i⟩⟨j|+|j⟩⟨i|)/2 with indices starting at zero. The following expectations use the [block formula](checks/control.py) at one site:

    first occupancy P       q(1+(Os)_3)
    H_45                    η q z (1+(Os)_3)
    H_12                    κ γ (Os)_1
    κ=.99η(√(1−y)+(1−η/2)√y)/8.

Here y is the design mixing weight. The coherence measurements act within fixed charge. By averaging the first group readings times 3 Oᵀe₃/q, the second divided by ηq and the third times 3 Oᵀe₁/κ obtain unbiased estimates S,Z,W of s,z,γs respectively. Signed balance gives the identities. The sum ε of the three norm errors satisfies E ε²=O(1/m), E ε⁴=O(1/m²) by bounded independence and the centered fourth moment expansion. These are unconditional bounds.

Normalize S to get û, with any fixed unit fallback at zero. Clip Z to [9/160,9/40]. Choose γ̂ minimizing |W−gS| over the feasible interval below, breaking ties at the smaller endpoint. Set β̂=Z/γ̂. The feasible interval enforces both bath ranges and is

    [max(1/2,40Z/9), min(1,80Z/9)].

Its endpoints are Lipschitz. There is a feasible g within O(ε) of γ and thus with residual O(ε), using |s|≤1. The minimizing residual then implies t |γ̂−γ|≤O(ε) by triangle inequality. Normalization gives t |û−u|≤2ε even at fallback. Thus the product error is ≤ε and the direction and log-split errors have sum ≤C ε/t, including bad pilots. Clipping here concerns the estimate after forming unbiased raw means.

## PP2141D · PROVED · A correction that needs no signal offset
Use SP2140D's efficient tuple G at the pilot bath and direction. On the remaining N=n−m sites read the three totals by SP2140E's pointers and divide by N. No nominal subtraction is required: every component is a linear combination of scores linear in O applied to fixed vectors. Its cycle average as an operator on the common local space vanishes. Thus every loader-independent central density gives zero mean even under a mismatched pilot.

Conditional on the pilot, let B be the average site mean vector of these totals before coupling, in per-site units. At the fitted bath the response matrix is identity for every signal by affinity and the efficient normalization. The derivative of this mean in true log split at fixed fitted product, evaluated at the fit with scores frozen, vanishes on û by the orthogonality in SP2140D. Its value on s is therefore bounded by C t |u−û|. The derivative in product is O(t). Taylor expansion in the bath now gives

    |B−s| ≤ C(t ε + ε²/t).

For large errors the same inequality follows by boundedness when ε/t is bounded below, so local expansion suffices. Consequently n E|B−s|² ≤ C(n R²/m + n/(m² r²)). Both terms matter. Split orthogonality alone would not remove product error.

## PP2141E · PROVED · All shots charged
Choose m by rounding n f as above with

    f=max(R,(√n r)^(−1/2)).

Eventually m<n and m/n→0. The two terms in D are bounded up to constants by R and 1/(√n r). Also m r²→∞, so fitted parameters and direction converge uniformly in mean square. For r and R proportional to n^(−1/4) this sufficient choice costs order n^(7/8) pilot sites. It is not optimized.

Use momentum width L/√N with L=min(N^(1/8),R^(−1/2)). The central commutator cancellation in SP2140D holds with the true central density and fitted operators: every averaged alternating form on like tuples vanishes and mixed terms cancel by the symmetric outer product of the fitted direction. Hence, conditional on every pilot, normalized pointer error relative to the three uncoupled totals divided by √N is O(1/L+LR+L²/√N) in root mean square by the two-rotation expansion in SP2140E. This tends to zero uniformly. The sum of conditional variances of those normalized uncoupled totals converges in expectation to K at the true bath by bounded smoothness, pilot consistency and R→0. For the uncoupled totals subtract the conditional mean before taking these variances. Their squared bias after rescaling vanishes by D. Cauchy absorbs all pointer cross terms and n/N→1. This proves the uniform risk claim without postselection.

## PP2141F · PROVED · Sharp worst case and failure at the center
For any interior bath and fixed unit u place SP2140A's boxes at t=3r/2. Every fixed local box lies inside the annulus and rectangle eventually when R≥2r. SP2140B–C apply by B and imply liminf normalized minimax risk ≥K there, even for joint access to all n sites before splitting. Continuity approximates a maximizing boundary bath from the interior. E supplies the upper bound. This identifies the worst constant variationally without assuming where it is attained.

At s=0 two distinct splits at fixed interior product have identical site states, hence identical records. The larger mean squared log-split error is at least one quarter the squared log separation by completing the square. This excludes uniform split consistency on a ball including zero. It does not itself bound signal reconstruction risk there.

## PP2141G · NUMERICAL · Input verification
[Code](checks/control.py), [output](experiments/control.txt). Rational elimination tests positive pivots after subtracting 10⁻⁸ I at both product endpoints for each design. The central entries have no rounded roots. Occupancy and product coefficients are exact. The lower bound κ>1/32 uses downward roots. The simultaneous limit and adaptive estimator are analytic results, not simulated finite-budget performance.

## PP2141H · OPEN · Next decision
Characterize risk in the transition √n t bounded, where the split is weakly identified, and assess whether a single rule handles both that region and the intermediate shells. The control cost and independent priority remain open.
