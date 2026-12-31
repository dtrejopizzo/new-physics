# Optimizing the Fourier interferometer and testing pointwise lower-bound methods

## Record check
[Design](DESIGN.md), [screen](bibliography/), [DX](TWO-OUTPUTS.md), [ED–EF](DISK-RISK.md), [ER](CURVATURE.md). Reopen ER using an achievable law rather than extending its upper knots. Fixed-point exploration suggested a simple leading singular value. The first interval scale 10²⁴ failed a residual tolerance after square rooting. [Replay](checks/port_dual.py) uses 10⁴² and [output](experiments/port_dual.txt) reports integer endpoints. Priority OPEN. Physical Fisher units throughout.

## AP1827ES · PROVED · A diagonal residual certificate
Let K,L be orthogonal projections on finite complex coordinate space, τ>0, B=KBL, and f,g unit vectors in their respective ranges. Define

    M = max |f*Bg|² / (1+τ Σ |f_i g_i|²),
    R(z) = B−K diag(z)L,    D(z)=||R(z)||²_op + ||z||²/τ.

Then M≤min D. If R at the minimizer has simple nonzero largest singular value, equality holds and the optimal arm lines are unique. Conversely equality for nonzero B requires that an optimal pair be leading singular vectors at the minimizer with z_i=τ σ f_i conjugate(g_i) after phase alignment, σ=||R||_op. Those conditions suffice even at multiplicity.

Indeed split the amplitude at R and apply Cauchy first to the diagonal part and then to the two scalar terms, giving the stronger upper bound |f*Rg|²+||z||²/τ. Equality forces the stated alignment and norm ratio. A zero residual at the minimizer would force z=0 by moving toward zero, impossible for nonzero B. The squared norm is convex, so the coercive objective has a unique minimizer and D(z)−min D≥||z−z_min||²/τ by the quadratic term and convex interpolation. At a simple leading singular value the directional derivative of its square is −2σ Re Σ conjugate(f_i) δz_i g_i. To see this, squeeze difference quotients using maximizers before and after the perturbation. Compactness and simplicity give the same limiting phase-aligned outer product. Stationarity yields exactly the equality condition. The theorem gives a sufficient spectral check for a global nonconvex optimization, with no assumption of convergence of an alternating routine.

## AP1827ET · PROVED · Sharp opposite-port optimum
Use original Fourier A of EC with two adaptive reference bits, conditional separate v and g arms mixed on a balanced splitter as in DX, both output counts, and nominal p=.4. This is a subclass of the arbitrary-plane experiment. Its optimal center trace I satisfies

    .578815254761119689 < I < .578815254761119691.

For adjacent sites the two arm lines in each bit class are uniquely determined up to phases by ES. The splitter phase remains free. This leaves less than .010945 trace to gain by arbitrary planes, by EP's .589760 cap.

### Computation and global checks
For sites 0,1 take K,L the two Fourier retention projections. Use B=K diag(x,y,0,…) L and τ=2/3. Equal bits use (1,1) followed by the common weight and mixed bits use (.6,−.4). With M₁,M₂ the two ES maxima, the averaged physical trace is

    I=(32/75)M₁+(16/9)M₂.

This follows from the conditional factor 2p/q³ and the bit probabilities. Reflection followed by conjugation swaps the locations. As in EC the two first-bit branches give proportional weighted objectives since the two mixed orders agree and equal cases scale quadratically. Thus the best fixed pair suffices by DV. On every other distance 2 through 8 the replay bounds the scaled single-port trace by .488 via DT. DX's Jensen argument gives physical two-port trace below (4/3)·.488/(1+.488/2), strictly below the adjacent value.

The program constructs candidate f,g via 55 alternating updates with 37 inner steps, then **reprojects and normalizes** the rounded coordinates. From the resulting feasible pair set z_i=τ Re(f*Bg) f_i conjugate(g_i)/(1+τd), d=Σ|f_i g_i|². Write s=|f*Rg|, e the sum of the norms of the off-diagonal blocks relative to f,g, and h=√(||R||²_HS−s²). Removing those off-diagonal blocks leaves norm s when h<s and second singular value at most h. The deleted part costs at most e by triangle. The replay checks

    s>1/4,   s−h>1/20,   e<10⁻¹⁴,
    (s+e)²+||z||²/τ − feasible value <10⁻¹⁴.

Hence the exact minimizer lies within 10⁻⁷ of z. Its residual differs in norm by at most that distance. The singular value variational characterization bounds each singular value change by the perturbation norm, so the leading gap persists. ES applies. The displayed trace interval is obtained by weighting the certified endpoints.

### Disk risk for this subclass
At known nominal efficiency the asymptotic minimax constant over the full disk is exactly 4/I per block, with arbitrary classical adaptation across blocks. The lower bound follows from EF with the class-specific center cap I. For attainability use EF's randomly phased score estimator with the optimal arms, aligning each flag path to the chosen quadrature. In the notation below its variance coefficient H obeys 4H<I².

Here are details transferring that check to exact optimizers. For any optimal pair a,b, the stronger ES inequality gives |a*Rb|²≥s²−10⁻¹⁴. If x,y are the sines of the angles to f,g, then

    |a*Rb| ≤ s√(1−x²)√(1−y²)+hxy+e ≤ s−(s−h)(x²+y²)/2+e.

Consequently each vector is within 10⁻⁵ after rephasing, since s>1/4. The product vector, with or without conjugating one factor, changes by at most 2·10⁻⁵. Its squared norm d, the squared weighted amplitude and the sum of squared weighted local terms each change by at most 10⁻⁴ by triangle and unit norm bounds (the amplitude uses the contraction diag(x,y,0,…)). The replay pads all three before bounding H.

## AP1827EU · NO-GO · Even an exact pointwise trace bound has a cost
Consider any pointwise upper bound on Fisher trace valid for the EC policies, inserted into the ordinary scalar trace van Trees inequality with any regular disk prior. At 5000 blocks it cannot certify separation against EF's unshrunk B guarantee, even at known loss. This statement does not extend to EI's improved shrinkage guarantee.

Use the explicit feasible arms, not the limiting optimizer. For each θ choose a splitter phase aligned with θ to evaluate a pointwise supremum. No claim is made that a detector knows θ. With r=||θ||, the four probabilities along that radius are

    t−l r²,   z−l r²,   c+l r² ± √s r.

Here s=(p/q)² |f*Bg|² including actual bit weights, l=s−(p/q)² Σ |w_i f_i g_i|², and t=p²(1−d), z=q²−p²d, c=p−t. These follow from DW. The origin is interpreted by continuity along one direction. The replay checks strict positivity on the disk using t>l>0, √s>2l and c+l>√s.

With u=r² the radial Fisher contribution of the two exclusive words equals

    2[(c+lu)(s+4l²u)−4lsu] / [(c+lu)²−su].

It is at least i+bu, where i=2s/c and b=2[(2l−s/c)²−ls/c]/c. After clearing the denominator the constant and linear coefficients cancel. The remaining polynomial divided by u² is 2l²(4l−s/c)−b(2cl−s)−bl²u, positive even at one by the replay. The two other outcomes add at least 4l²u(1/t+1/z). The resulting flag average bounds the pointwise trace supremum below by .57881525+.34608r². The score variance coefficient for ET is the flag average of il/c, as in EF.

For prior Fisher trace J let v=E r². Integration by parts gives Jv≥4. Therefore the scaled denominator of any such upper-envelope proof is at least

    .57881525 + .34608v + 4/(5000v) ≥ .57881525 + 4√(.34608/5000) > .61208525.

This exceeds EF's B trace .6103248…, independent of any slack in the Fourier upper envelope. It is below 4/6.387. The calculation leaves open improvements using the shrunk estimator or information inequalities retaining history and direction. It does not order the actual finite minimax risks.
