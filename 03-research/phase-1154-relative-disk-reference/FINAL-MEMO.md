# CLOSED · Self-calibration up to a complex scalar

## Record check

Reopen [1153-2](../phase-1153-calibrated-disk-aperture/FINAL-MEMO.md). Retain the same collected modes and two signed real readouts but replace three known preparations by one repeatable unknown excitation and one repeatable unknown phase operation. [Checks](checks/) and [screen](bibliography/).

## RDR1154A · PROVED · Identifiable coordinates

Use the unsigned [1152 disk](../phase-1152-continuous-coherence-budget/FINAL-MEMO.md). On each independent shot select reference r or signal x in the complex unit disk, |r|≥ρ>0. A common tail phase shifter multiplies the lower block by u=exp(iθ), θ in [π/6,5π/6]. This follows by conjugation with identity on head and u on all tail modes. It leaves diagonal blocks fixed. Assume no additional step-dependent loss or drift. Each setting pair has expectation vector f(z)=b+tAz in real coordinates, σ_min(A)≥s from 1153, with unknown stationary b,A. Count both settings separately.

Use f(r), f(ur), f(u²r), f(u³r), f(x), f(ux). Write d₀,d₁,d₂ for successive reference differences, d for the signal difference and H=[d₀,d₁]. Then

    d₂+d₀ = 2 cos θ d₁,      d = H (α,β)ᵀ,      x/r = α+βu.

Indeed the differences are tA applied to (u−1) times each starting point. Multiplication by (u−1)r scales lengths by at least ρ/2. The two columns 1,u have determinant sin θ≥1/2 and operator norm ≤√2. Hence σ_min(H)≥t s ρ/6. The recurrence determines cos θ and the known orientation selects u. The two columns also give ||(α,β)||≤3/ρ. No zero preparation or known quadrature angle is used.

For unrestricted invertible affine response these six means determine the parameters exactly modulo common nonzero complex scaling of x,r with inverse compensation in A, restricted to admissible tuples. Indeed equality forces the same u and ratio, then the two reference increments fix A after that compensation and the first reading fixes b. Without orientation simultaneous conjugation with reflected response is invisible in that unrestricted model.

## RDR1154B · PROVED · Statistical price

Allocate n=floor(N/12) independent samples per scalar mean for N≥24. Let E be the square root of the sum of all twelve squared mean errors, so E[E²]≤12/n by bounded scores. Each difference error is ≤2E and the matrix error ≤3E. Fit the recurrence by least squares in c=cos θ on the allowed interval and fit d by least squares on the coefficient ball of radius 3/ρ, using measured differences. Take minimum norm minimizers. At any candidate the recurrence residual changes by ≤8E and the coefficient residual by ≤11E/ρ. True parameters have zero population residual. Thus the fitted population residuals are at most twice those bounds. With h=t s ρ/6 this gives

    |ĉ−c|≤8E/h,    ||fitted coefficients − true coefficients||≤22E/(ρh).

The map c↦c+i√(1−c²) has speed ≤2 there. The fitted complex ratio therefore has error ≤(22√2+48)E/(ρh)≤80E/(ρh). Project onto the radius 1/ρ disk. For fixed ρ,s this gives squared risk O(1/(Nt²)), capped by 1/ρ² using zero. The inverse-square order is necessary even with r=1 and known u by 1152C. Adaptive shifts are parameter-independent channels on fresh copies, with reference shots simulated by replacing unused copies. The same lower bound holds at the aperture. Constants do not certify useful performance at 100000 shots.

## RDR1154C · NO-GO · Absolute phase and matching pilot floor

Allow an unknown stationary common tail phase before collection, commuting with every commanded shift. Even the entire output state cannot distinguish (r,x)=(1,1) with zero offset from (v,v) with offset v* for |v|=1. Both enter the collector identically on every branch. For |r−1|≤ε≤1/8 take |v−1|=ε. This perturbation is small even in the response model of 1153B since the pre-rotation changes A by ≤ε||A|| and there ||A||≤g+(g+2)/256<2g before additional errors. Thus worst squared error for x is ≥ε²/4 by averaging the two risks about their midpoint. This holds with arbitrary repetitions of the specified controls.

Conversely use the estimated ratio directly and project to the unit disk. Its deterministic target differs from x by at most ε/(1−ε). Taking ρ=7/8, the resulting minimax squared error has order min(1,ε²+1/(Nt²)) by B and the two lower bounds. This floor concerns absolute coherence only. The relative estimate still converges for fixed nonzero t.

## Next decision · OPEN

Can a calibrated operation mixing head and tail break the common rotation symmetry using the source diagonal imbalance alone? Bound the cost of that operation and its phase stability. No uncontrolled drift, slew, or many-body implementation is certified here.
