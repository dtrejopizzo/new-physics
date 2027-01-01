# The price of removing a two-body standard
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FS2276C–E](../phase-2276-four-sign-transfer/LAW.md). Constants and estimator specified during analysis. No experimental data.

## LC2277A · CONDITIONAL · Stable lengths
Keep the continuous two-electron scattering sector, uniform time quantiles u,v and fresh copies of FS2276. Put x=2θ, |x|≤1/4, Lip(x)≤1 on the unit square. A known length multiplier l in [0,2] changes the unitary angle to lx/2 without changing source, timing coordinates, masks or efficiency. For each trial choose l and a measurable mask |b(v)|≤1 before seeing the time. With recorded fair sign product S the click density in u is
    (1/2) ∫ [η(u,v)+S b(v) w(u,v) sin(l x(u,v))] dv.
The remaining mass is a miss. Here w=ηc lies in [1−ρ,1], 0≤ρ≤1/2 known, arbitrary measurable within this band, η≤1. This parameterization studies shrinking uncertainty near unit visibility. No regularity on w. Only u on clicks is resolved. Lower bounds allow arbitrary history-based lengths and masks within this experiment. The upper procedure uses only signs as masks.

## LC2277B · PROVED · Identification
Lengths one and two identify A=w sin x and B=w sin x cos x by the signed rectangle argument of FS2276D, halving the second contrast. Wherever A≠0, x=sign(A) arccos(B/A) and w=A/sin x. Else x=0 and visibility is unresolved except for constraints from the unsigned efficiency. Equality of A,B and the v-integrated η is necessary and sufficient for equality of all allowed records, including adaptive ones by conditioning. At ρ>0 length one alone admits x small positive with w=1 and x'=arcsin(sin x/(1−ρ)) with w'=1−ρ, η=1 in both cases.

## LC2277C · PROVED · Uniform upper bound
For N attempts the minimax expected integrated squared error for x has order
    N^(−2/5) + ρ^(8/9) N^(−2/9).
Here and below constants are absolute, uniformly in ρ for large N. To prove the upper half, use J dyadic bins per axis (J a power of two), n=floor(N/(2J)) attempts per Walsh row per length. FS2276E gives unbiased cell averages Â, B̂ (second divided by two), with sum of variances ≤8J²/n. Let e be the sum of absolute errors relative to true cell averages A₀,B₀. Then E e² ≤64J³/N for N≥4J. Write σ=(J³/N)^(1/2), h=√2/J. For ρ≤σ take t=1, otherwise t=(σ/ρ)^(1/3).
Set T=max(t,4h). If |Â|≤T, estimate arcsin of Â clipped first to [−sin(1/4),sin(1/4)]. For any point x in the cell, |A₀−mean(w) sin x|≤h, so |x|≤4(T+e+h). The inverse sine has derivative ≤2 on the clipped range. Thus error ≤2(e+h+ρ|x|).
If |Â|>T, use sign(Â) times arccos of B̂/Â clipped to [cos(1/4),1]. When e≥T/2 the bounded error is ≤e/T² for large N since T≤1. Otherwise |A₀|>T/2 with correct estimated sign. A zero in the cell would imply |A₀|≤h, impossible. Thus B₀/A₀ is an average of cos x with positive normalized weights proportional to |w sin x|. Its inverse angle z lies within h of |x| at each point and z≥|A₀|−h≥T/4 (use max |x|≥|A₀|). Ratio error after clipping is ≤e/T. For nonnegative y,z≤1/4, integrating sin s≥s/2 gives |cos y−cos z|≥z|y−z|/4. Thus pointwise error ≤h+16e/T². For e≥T/2 the earlier bounded-error argument applies.
Together root mean square error is O(h+ρt+σ/t²). Choose J within a factor two of min(N^(1/5), (N/ρ⁴)^(1/9)), omitting the second term for zero width. Then h, σ and ρ^(2/3)σ^(1/3) are each bounded by a constant times the square root of the displayed rate, proving the assertion.

## LC2277D · PROVED · Adaptive converse
Take η=1 and J equal square bins per axis. Put a tent d on each cell equal to γ=1/64 times distance to the boundary. Choose a bit per cell. For the ordinary lower bound use x=0 or d with w=1 and J=ceil(N^(1/5)). For the nuisance bound assume ρ≥N^(−1/5), put J=ceil((N/ρ⁴)^(1/9)), q=γ/(ρJ), and choose x=q or q+d with w=q/x. Then ρJ≥1, x≤2γ and w≥1−ρ since d/q≤ρ/2. The glued surfaces satisfy the Lipschitz condition by subdivision along line segments. The nuisance alternatives have identical wx everywhere.
In the ordinary pair, change in w sin(lx) is at most γ/J. In the nuisance pair write it as q times the change in ∫₀ˡ cos(sx) ds. Its absolute derivative including q is ≤q(2q)8/3 by |sin(sx)|≤s|x|. Thus contrast change ≤3γ³/(ρ²J³). Denote the applicable bound by D. For one flipped bit the click density changes by ≤D/(2J) over width 1/J and the miss mass by ≤D/(2J²). Both baseline densities and miss masses exceed 1/4. As in FS2276E the full neighboring KL is ≤2ND²/J³ ≤max(2γ²,18γ⁶)<1/8 even with adaptive choices. Neighbor total variation is ≤1/4. The nearest of the two local alternatives errs with average probability ≥3/8 over fair bits. A wrong bit costs ≥γ²/(256J⁴) by the central half-square and half the L² separation. Summing proves a lower bound of order J⁻² in each case. For ρ below the cutoff the ordinary bound dominates both terms. This proves C and rules out recovery of the calibrated exponent by bounded length adaptation at fixed nonzero uncertainty.

## LC2277E · PROVED · Location of the obstruction
If |x|≥b>0 everywhere, each cell has constant sign and |A₀|≥sin(b)/2. Use the ratio rule with threshold sin(b)/4, returning zero below threshold. Failure of the threshold or sign costs O_b(e) in absolute error, and otherwise the same cosine estimate gives O_b(h+e). Choosing J of order N^(1/5) restores the calibrated upper rate. For b<1/4 choose a constant baseline strictly between b and 1/4 in the ordinary tent construction for all sufficiently large N. The derivative and probability bounds still apply, giving the matching lower rate. The slower law needs access to weak coupling.

## LC2277F · NUMERICAL · Controls
[Exact checks](checks/control.py) test the exponent balance, rational KL constants and a pair with equal first contrast and distinct second contrast using rational points on the unit circle. These checks do not estimate a laboratory shot threshold.

## LC2277G · NO-GO · Length drift
Let ρ>0, η=1, 0<x<x'≤1/4 constant with x/x'≥1−ρ. At x take w=1. At x' allow w_l=sin(lx)/sin(lx') for positive l and its limit at zero. Since sinc decreases on this interval (its integral of cos over unit fractions decreases), w_l≥x/x', and monotonicity of sine gives w_l≤1. Every length then has identical records. Uncontrolled changes of source coherence with length destroy identification even for infinitely many settings.

## LC2277H · OPEN · Next dependency
The common source assumption can be defended by choosing length after injection, but propagation may also reduce contrast. Test whether unknown semigroup dephasing can be separated from coherent exchange with finitely many bounded lengths and unchanged weak-signal precision. No physical implementation, general many-body tomography or priority closure follows.
