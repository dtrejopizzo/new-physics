# CLOSED · A signed-kernel certificate for the protected disk
## Record check
[Screen](bibliography/). DERIVED. Reopen 1539-3. The normalized trace argument, cutoff 5 and certificate parameters are post-design. Use [1539](../phase-1539-spectral-price/FINAL-MEMO.md) throughout. Dilate to unit time centered on zero, multiplying controls by T, amplitude by T, slew by T² and tail by T. Write b=BT, E for the rescaled envelope and a for required half-angle (including arccos(−1/4)/2). Assume 0<a≤∫E. We prove the scalar reduction and clipped pulse equation through b=5, including all switching slack. Use 1539 for b≤π and the saturated envelope. Below π<b≤5 and a<∫E.

## SK1540A · PROVED · A cone preserved past the first sign change
Let K have kernel (b/π)sinc(b(t−s)) with sinc(x)=sin(x)/x. For nonzero bounded nonnegative even f decreasing weakly away from zero, f/∫f is a mixture of uniform densities on centered intervals by integrating its superlevel sets. Thus Kf divided by (b/π)∫f is a mixture of

    H(y,w)=∫₀¹ cos(yr) sinc(wr) dr,

where y=b|t| and w is b times the interval half-width. Both lie in [0,5/2]. H decreases in y by the sign of sin(yr) sinc(wr). The uniform positive lower bound in E below shows K preserves this cone. Moreover the normalized profile is bounded below on each equal bin of 2|t| by the corresponding positive number d_i in E.

For λ≥0 iterate min(E,max(0,λ+Kf)) from zero. The cone is closed in L² (use almost-everywhere subsequences and monotone representatives). The contraction argument of 1539 B applies by strict norm below one even for this signed kernel. The fixed point belongs to the cone, and by continuity in λ and saturation at λ≥max E, choose λ>0 giving area a. Then f=min(E,λ+Kf) is positive in the interior. The derivative estimate b²a/(2π)≤25S/(8π)<S with rescaled slew S proves feasibility. The scalar supporting inequality of 1539 B proves scalar optimality and uniqueness.

## SK1540B · PROVED · Weighted spectrum
Set m=f/(Kf), bounded by A above, with endpoint values zero. The positive compact operator R=√m K √m has eigenvector √(f Kf) at eigenvalue one. Its trace is (b/π)∫m, since it is the Gram operator of the Fourier restriction to [−b,b] with input multiplier √m and normalization 1/√(2π). The squared Hilbert–Schmidt norm is the integrated squared kernel, giving this trace.

By A the trace is bounded by the average of 1/d_i weighted by the bin masses of f/a. Those masses decrease, while 1/d_i increases because the right-endpoint lower bounds in E can be replaced by their running minima (the computed list is already decreasing). The weighted average is at most the unweighted one, by summing pairwise products of opposite-signed differences. By E this is below two. Positivity now excludes any other eigenvalue ≥1. In particular R≤I and for a vector pulse u with ∫|u|²/m finite,

    ⟨u,Ku⟩ ≤ ∫ |u|²/m,

by testing each component divided by √m. Every feasible pulse satisfies this integrability: f=E near both ends by λ>0 and |u|≤E, while m is bounded below on interior compact intervals.

## SK1540C · PROVED · Global comparison at the same displacement
Write x=|u|, d=1−1/m. Then Q(u)≥∫d x² with equality at the fixed-axis pulse f. Where f<E, d=λ/f. Where f=E, d≤λ/f and x≤f. Hence everywhere in the interior

    d(x²−f²) ≥ (λ/f)(x²−f²) ≥ 2λ(x−f).

Integrating proves Q(u)≥Q(f)+2λ(∫x−a). Every drive reaching Bloch displacement 2a has ∫x≥a, including noncommuting drives. A fixed transverse axis with envelope f reaches that same direction along a great circle. For the 1538 worst-setting design take the supremum of the linear lower bounds and use the pole and rim construction. No assumption on the number of controls or time samples was used.

## SK1540D · PROVED · Rigidity and limits
For a single target equality requires x=f almost everywhere by the strict square remainder. The simple eigenvalue in B forces each component proportional to f, hence a constant axis. More quantitatively, with τ=tr R and c the vector of projection coefficients of u/√m onto √(f Kf), the spectral gap gives

    Q(u)−Q(f) ≥ (2−τ)∫|u−cf|²/m + λ∫(x−f)²/f

for every qualifying pulse. Indeed the remaining eigenvalues sum to τ−1, and C supplies the second term. This controls near-optimal noncommuting deviations. It does not rescue the invalid pointwise norm comparison for separated bumps of 1539 C. Beyond five, failure of the trace test would not imply an energy advantage.

## SK1540E · NUMERICAL · Uniform rational enclosure used above
[Code](checks/local.py) and [output](experiments/local.txt). Divide [0,5/2] into n=256 equal intervals of length Δ. For bin i of 2|t| (bins of width 1/n), use y=iΔ by monotonicity. Sample widths jΔ, 1≤j≤n, subtract Δ/4 since |∂_w H|≤∫₀¹∫₀¹ rs ds dr=1/4 by the cosine representation of sinc. This covers zero width as well. At samples H is the average of sinc over [y−w,y+w]. Integrate the even Taylor polynomial through index 11 as a lower bound, since for |argument|≤5 the omitted series starts positive and decreases in magnitude. The integer primitive uses the common scale times the grid denominator, divisible by every required factorial and odd divisor. Round each minimum down and the correction up in units 10⁻⁸. Reciprocal sums round up. This proves d_i≥.23694893 and τ≤1.95552892, so the uniform gap is at least .04447108. The certificate partitions two scalar arguments, never the admissible controls.

## Decision
Next examine whether a second-eigenvalue bound can replace trace, or whether spectral shaping permits a true fixed-target advantage. Repeated schedules, physical transduction, independent priority and all gates remain OPEN.
