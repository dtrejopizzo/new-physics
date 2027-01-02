# Uniform clock-offset obstruction
## Record check
[GS screen](bibliography/), [clock](../phase-2823-command-clock/LAW.md), [contrast](../phase-2824-ray-counts/LAW.md), [guard tests](../phase-2825-guard-rigidity/LAW.md). Reopen 2825-7. Permit ramp ticks and arbitrary bounded histories. Probe splits and slack after inspection. A preliminary oscillator bound .778 did not exclude .76. A preliminary trace comparison omitted the factor two from slope to endpoint difference. Both are corrected below.

## CO2826A · CONDITIONAL · Scope
Retain GR2825A's gate, paid guards, nominal pole, source family and two dark outputs. Allow any sequence of complex command vectors of norm ≤31 with successive changes separated by at least 1.041 aperture units, delivered by the common first-order pole with arbitrary past and initial norm ≤31 at the start of the 65-unit clock. Thus the delivered norm stays ≤31. Permit arbitrary timing relative to the aperture, including ticks after the gate shuts, with no additional bright mixing outside this same evolution. At 10 mK the thermal contract gives T<48 ps, so a common 20 GS/s clock qualifies. Independent staggered channels need not qualify. All bounds apply per classical history. Below, X,q,c,a,z,g,h,w are as in GR2825, a=.03, l=a/2. Use its weak estimate W on subintervals, Q=W(l) rounded up as in the [replay](checks/control.py).

## CO2826B · PROVED · Right boundary
Always ||q(1)||≤q₁<.002 by GR2825B. Through closure the least singular value is at least exp(−J/2)>.83 by integrating actual damping, J the full ramp action in ER2820B. Subsequent unitary evolution could mix the discarded bright slot and would invalidate this row estimate if arbitrary. Here the same estimate holds: any subsequent lossless unitary preserves the least singular value of the full propagator, and selecting two rows of that product cannot lower the least row singular value. Thus σ_min(X(1))>.82.

If a tick s lies in (0,1), no further tick occurs through 1+a. GR2825C's two right probes eliminate arbitrary transients and bound the new level by B=5Q/(3·.82)<.014. The integrated norm from s to one is bounded by j=31/96+B. Backward integration gives ||q(t)||≤q₁+∫_t^1||d|| by positive damping in reverse time. Thus ||X(s)−X(1)||≤q₁j+j²/2 and σ_min(X(s))>.76. With no interior tick put s=1 and retain this last singular bound without needing a second level.

## CO2826C · PROVED · No tick in [−a,0]
Up to s the drive is d=A+E exp(−96t) with ||E||≤62 exp(−96a)<3.5 from the prior hold. On the two left half-probes the averages are A+Z and A+λZ (later first), λ=exp(96l)>4. Subtraction bounds ||X(0)A||≤P=5Q/3 and ||X(0)E||≤H=2Q/3 since Z is E times a scalar ≥1. Integrating q' on the last half-probe from a point of norm at most z/√l gives

    ||q(0)|| ≤ q₀ = z/√l + l(P+H exp(96l)+31²z√a)+cz√a,

with outward rounding as in the replay. This uses ||X(t)−X(0)||≤31z√a.

For m=||A||>0 let v=A/m and x=Xv. The pair (x,q) obeys GR2825D's oscillator plus a forcing of norm at most exp(−96t)(||E|| ||q||+||X(t)E||). Denote the integral of this majorant to s by I. Subtract (x(0),0) and use homogeneous growth ≤exp(ct) to obtain ||q(t)||≤exp(ct)(q₀+P/c+I). Also ||X(t)E||≤H+31||E||∫₀ᵗ||q||. Integration and interchange of the nonnegative integrals give

    I ≤ H/96 + k(q₀+P/c+I),    k=62·3.5/[96(96−c)]<1.

Thus I<.00012. The estimate also controls transient forcing before the plateau.

## CO2826D · PROVED · Excluding a hidden large level
For m in [u,v₀] equal to [.05,1] or [1,c/2], integration gives

    ||x(s)|| ≤ P/u + v₀(q₀+P/c+I)(exp(c)−1)/c + I < .76.

For m≥c/2 use the plateau formula of GR2825D, with ν²=m²−c²/4. For duration t≤1 the off-diagonal magnitude after removing exp(ct/2) is m|sin(νt)|/ν≤√(1+c²/4)<3.3 by squaring and using |sin(νt)|≤min(1,νt). Diagonal magnitude is ≤1+c/2. Hence every homogeneous subpropagator, including an initial strip, has norm ≤exp(c/2+ch)(1+c/2+3.3). Multiplying by P/(c/2)+q₀+I gives <.705. Both cases contradict B.

Thus m<.05. The change in X to s is ≤.05+3.5/96, giving m≤P/(.76−.05−3.5/96)<.018 (trivial at zero). Integrated drive over the aperture is at most .018+3.5/96+B by convex interpolation after s. As in GR2825E the full field operator norm is at most this plus q₁+g, below .072.

## CO2826E · PROVED · Tick in [−a,0]
No further change can occur before 1.011. The first .011 right probe gives a bound W(.011)/.82+62 exp(−96)<.020 on the held level because the transient has aged at least one aperture. Thus ||d(t)||≤.020+31.02 exp(−96t) inside. For unit input supported on the aperture the bank norm at time t is at most min(1,3.5√t) by passivity and Cauchy applied to the driven integral. Integrate the dark derivative, using the square-root estimate on the transient. Cauchy against the exponential probability density gives ∫₀^∞ exp(−96t)√t dt≤1/(96√96). Including q₁ and g gives a full operator norm below

    .020+31.02·3.5/(96√96)+q₁+g < r=.14.

Together C–E cover all offsets. A tick exactly at one is harmless for the no-interior-tick argument when C applies.

## CO2826F · PROVED · From transfer to state distance
Write K for the two-row field operator. RC2824C bounds the central slope norm by .056+2s_T with s_T the thermal orbital error. Before compression the full slope has norm ≤1 by the endpoint orbital contractions. Replacing K by its central restriction costs ≤2rg in the compressed slope by telescoping. Hence the two successful endpoint covariance matrices differ in trace norm by at most

    D=4·.8[(.056+2s_T)r²+2rg].

The factors two are from the two retained modes and the two-unit parameter separation.

For two gauge-invariant quasifree modes the state trace distance (half trace norm) is at most this covariance trace norm. Indeed in vacuum, single and double sectors the blocks are 1−tr C+det C, C−det(C)I up to transpose, and det C. Differentiate at any contraction C along a rank-one projector. In its diagonalizing basis the determinant derivative is the complementary diagonal entry d∈[0,1]. The absolute derivative weights are 1−d, 1−d, d, d, so half trace norm is one. Decompose a general Hermitian increment spectrally and integrate on the straight covariance segment. The thermal endpoint states are quasifree by TR2772A and passive restriction with vacuum loss. The coherence mixture itself need not be quasifree.

## CO2826G · NO-GO · Paid risk
For any single-copy POVM the two endpoint laws have total variation ≤D. Split off their common pointwise minimum relative to their sum measure. A coin of probability at most D revealing the endpoint on heads simulates that measurement, giving Fisher information ≤D/(1−y²) for coherence y. This holds for every measurement at each fixed local point, including the symmetric logarithmic derivative (SLD) measurement.

For clarity, on the fixed support of the interior mixture take L_ij=2ρ'_ij/(p_i+p_j) in its eigenbasis. The spectral measurement of L attains tr ρL² by the defining anticommutator. For any POVM Cauchy on each effect gives the reverse upper bound. Parameter-independent processing cannot increase this maximum since measurements pull back. Product SLDs add with zero cross expectation. A classical history with conditional quantum memory has block score equal to the classical log derivative plus the conditional SLD, again with zero cross term. Thus adaptive appending of independent shots adds at most the conditional bound even if readout is collective. The parameter-independent herald and failure add no score.

On RC2824E's bias path the prior argument now gives risk ≥1/[(π/.35)²+100000·.16D/(1−.78²)]>.0044549 by the [certificate](experiments/control.txt). This excludes .002028031 even with free pilot allocation. The obstruction is gate-specific. OPEN — replace the externally exposed ramps by a shutter confined to the aperture and test whether a common clock can still be excluded.
