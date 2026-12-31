# A finite-shot separation against arbitrary parallel direct paths
## Record check
[Design](DESIGN.md), [screen](bibliography/), [matrix theorem](../phase-2048-global-support/LAW.md), [prior](../phase-2045-signed-risk/LAW.md), [storage](../phase-2036-slew-frontier/LAW.md). The slope schedule, enlarged rectangles, resolution and prior coefficient were selected during analysis. All certificates are deterministic. Priority and independent proof review remain open.

## IS2049A · PROVED · Experiment
Keep PA2039A and SF2036A. Estimate the continuous θ in [−.8,.8] radians with squared loss on 100000 fresh trials. Take the worst case over phase and stationary unknown background b in [.028,.054] and gain g in [.9,1], then minimize over policies and estimates. Denote direct risk by P. On each trial permit arbitrary passive parallel paths, frequency-independent lossless splitting and recombination, delays and two independent clock centers in [0,1] in half-aperture units, the same minimum-rms gates and two direct occupation bits, or an off trial. Classical feedback and private randomization are free. The direct receiver cannot coherently combine the two captured modes after gating. The stored competitor can, under the vacuum loss and finite control constraints below.

## IS2049B · PROVED · Enlarging the usable directions
Apply GS2048B–E also on rectangles with lower corner (−.30,0) and upper corners (.14,.42), (.16,.40), (.18,.34). The integer certificate H constructs a common correlation for each clock gap bin across each printed d segment at extreme r. Affine interpolation in d at fixed correlation, then interpolation of physical objectives in r, proves the same support λ on each rectangle. This extends the negative derivative branch where slopes around .025 were previously unavailable globally.

## IS2049C · PROVED · From support to record information
Restrict to PR2035A with b=.054 and g=.9/(1−k(1−cos θ)), k=C/(A+C) in (.324,.325). This remains inside the box since 1−cos(.8)<.304. At a fixed history hold settings fixed. Let t₁,t₂ be excesses, v₁,v₂ their path derivatives, s=t₁+t₂, e=v₁+v₂, j=1−b and h=bj−bs. The FC2037A four cells j(j−s), b(b+s), h+t₁, h+t₂ give information
    I = je²/(j−s)+be²/(b+s)+(v₁−be)²/(h+t₁)+(v₂−be)²/(h+t₂).
This is convex on positive cells by the quadratic perspective inequality. Use the signed single-port polygons of SR2045B. For equal derivative signs σ impose
    |v₁|+|v₂|−p(t₁+t₂) ≤ λ
whenever interval certification in B or GS2048B succeeds. For opposite signs retain the entire product. This is valid even for strongly unequal ports. An equal-slope inequality does not require equality of the actual scores. Swapping ports covers the second mixed case.

## IS2049D · PROVED · Uniform adaptive bound
A product of two polygons cut by one halfspace has vertices among retained original vertices and crossings on product edges, since at a point interior to a face of dimension at least two one active plane still leaves a segment. H bounds all these cases, giving a step upper bound V(θ) also valid at negative phases by conjugation. The settings may depend on earlier records. Conditional scores have zero mean, so cross terms vanish and total information is at most 100000 V. Off records have zero path derivative. Revealing random seeds independent of the parameter can only help.

## IS2049E · PROVED · Risk separation
Use SR2045C–D with w=.8 and prior amplitude proportional to cos t+.04 cos 3t, t=πθ/(2w). H gives prior mean V below .001338196. Hence, allowing biased estimators,
    P ≥ 1/(100000·.001338196 + 9.87(1+9·.04²)/(.8²(1+.04²))) > .006691 rad².
The phase prior is a lower-bound device. Neither policy receives a nuisance oracle. By SF2036F, if known survival exp(−(T/2+d(π/4))/τ)≥.996, the stored policy has worst risk below .006669 rad². Here d is the minimum duration under peak and slew caps in SF2036B. It balances two signs, equalizes transmissions, and uses the clipped polynomial of the signed sample ratio in IR2032C with zero fallback. Both nuisance parameters are handled within the trial budget. Thus the relative minimax risk reduction exceeds .32 percent. This is a guaranteed lower bound on improvement, not an estimate of its size or a pointwise comparison.

## IS2049F · PROVED · Lifetime threshold
Let M(τ) be exactly the mandatory stored class in SF2036A–C. Its continuity and strict decrease in SF2036D–E do not depend on the choice of direct comparator. The direct policy of MC2033E remains available, giving P<.011100. At early survival ≤.15 the stored lower bound exceeds .011187 by SL2034E. Combining E with continuity gives exactly one crossing M(τ*)=P, with
    (T/2)/log(1/.15) < τ* < (T/2+d(π/4))/log(1/.996).
The high-lifetime example AT=4, JT²=16, τ=240T of SF2036G suffices within this model.

## IS2049G · OPEN · Physical scope
Known phase alignment, fresh packets, the fixed converter family and stationary scalar background matter. This comparison excludes direct frequency-dependent routing, more captured ports, coherent feedback, and thermal injection into memory. It prices peak and slew, not a strict Fourier cutoff. It establishes neither a macroscopic advantage over all signal-subspace benchmarks nor a universal thermodynamic ceiling. Next test whether the separation survives unobserved memory phase drift, with any calibration charged to the same budget.

## IS2049H · NUMERICAL · Reproduction
[Code](checks/control.py), [output](experiments/control.txt). Use SQ2047 endpoint padding, GS2048 integer grid and SR2045 signed roof construction. For each positive phase slab of width .001 take one slope per sign from the two arrays in thousandths, constant across groups of 50 slabs. Skip an uncertified joint cut. Intersections are enclosed by adjacent integer corners at scale 10¹⁰. Check positive denominators and round the four information terms outward. Integrate the four nonnegative cosine coefficients of SR2045D by the degree 40 upper Taylor polynomial with outward π. The unmodified cosine prior already gives .006679. A preliminary 80-slab bound .006635 did not separate. For a coarser cross-check replace the phase divisor 1000 in check by 500, group size 50 by 25, and 800 by 400 in vals and integral, omitting the final two refined assertions. This gives .006685 at coefficient .04. Both use the same mathematical argument.
