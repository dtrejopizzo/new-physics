# CLOSED · A finite whole-field separation using 100000 incident electrons

## Record check

[817 FCD4](../phase-817-finite-clock-design/FINAL-MEMO.md) uses synchronized copies and prices a full grid near the critical speed. Change the timing resource to [815 PVT4](../phase-815-private-timing/FINAL-MEMO.md) and retain FCD4's field and loss. [805 CPF2](../phase-805-collective-phase-frontier/FINAL-MEMO.md) supplies the crossed counter layer. [Sources](bibliography/README.md), [check](checks/field.py), [receipt](experiments/field.txt). The robust gain interval and exact null benchmark were added during analysis. Priority OPEN. This does not improve the sufficient count for the synchronized experiment in FCD4.

## SFR1 · PROVED · Exact synchronized minimax loss

The unknown unit field u on a circle of circumference one satisfies |u(t)−u(s)|≤dist(t,s) in turns. All endpoint distances up to 1/2 are available. Loss is integrated squared chord error minimized over a common rotation, with unit-valued estimates. There is a periodic real lift f with |f'|≤1 almost everywhere: the speed of the locally lifted curve equals that of u, and a full winding would cost at least 2π. Center f by subtracting its mean unless specified otherwise.

Keep the same reset period R=5g, aperture w=g/4 and hidden clock speed Ω=π/(3g) as PVT4. Synchronized receivers may privately and adaptively choose acquisition times separated by at least R, with up to two copies of one requested phase per acquisition, and process them with coherent memory. No clock tap. Since Ω(R−w)=19π/12>4π/3, PVT2 provides one admissible path prior erasing the field. The exact minimax loss in this class is

    L_sync = 2(1−4 sin(1/4)).

Indeed center the lift instead at its range midpoint, with extrema ±a. The two arcs joining extrema each require length at least 2a, hence a≤1/4. Along either arc the integral of cos f−cos a is at least the integral of cos x−cos a from −a to a by the speed cap (apply the chain rule to its primitive). Therefore |∫u|≥4 sin a+(1−4a)cos a≥4 sin(1/4) by differentiation. A constant estimate attains the claimed upper bound.

For the converse use a uniform translate of the triangle lift from −1/4 to 1/4 and back at unit speed. Its phasor has constant Fourier coefficient 4 sin(1/4), larger in magnitude than all others by Parseval since its square exceeds 1/2. Under erasure any estimate is independent of the translate. Conditional on a fixed estimate the mean squared modulus of its inner product with the translated field is at most the square of this largest coefficient by Fourier orthogonality. Jensen gives the same bound on the mean modulus without the square. The quotient loss is two minus twice that modulus. This proves equality.

## SFR2 · PROVED · A two-coefficient passive reconstruction

Take 12500 consecutive frames of period R, two channels acquired at offsets 0 and 4g, with one common query per frame. In each disjoint pair of frames use the two inner acquisitions separated by g and discard the other two after charging them. The elapsed schedule is 12500R plus any final readout latency. Each channel has the same reset spacing R. There are n=6250 pairs, 25000 four-electron preparations and 100000 incident electrons. Every other frame is a paid pilot in the sense that each pair contains exactly one pilot, in private random order.

Assume independent trials conditional on the predetermined trajectory and detector parameters. On each used shot let B be a signed counter parity in {−1,0,1} with zero on rejection. For logical axis α assume

    E B = v cos(requested phase + clock + fixed shot offset − α),
    E B² = W,       0.45≤v≤W≤0.5.

Values can vary by shot independently of the private design. Require absolute differential extra offset at most 0.02 radians per inner pair. The difference δ of total instrumental phases then has cos δ≥1/2−0.02 by kernel translation and the unit Lipschitz bound on cosine. No exact contrast, clock or acceptance is supplied to the estimator.

For each pair draw t uniformly from the 4096 midpoint grid on the circle. Request θ=f(t)−f(t+1/2) on the target frame and zero on the pilot. Draw α uniformly from 0 and π/2 and measure the two inner parities along α and α+π/2 in chronological order. Multiply their product by +1 if target is second, −1 otherwise. Call the result P. Averaging over α first gives half the sine of the phase difference times v₁v₂ before the sign. Averaging the order gives

    E[P | t] = v₁v₂ cos δ sin θ /2,     E[P² | t] = W₁W₂≤1/4.

Set e(t)=√2(cos 2πt,sin 2πt). Estimate a real lift by taking its two coefficients in this orthonormal basis to be the sample mean of (27/5)P e(t). Return the exponential of i times that lift. Independence bounds the integrated coefficient variance by (27/5)²/(2n). The 4096 points are possible queries, not 4096 separate groups of repeated shots.

Write f_o=(f(t)−f(t+1/2))/2 for the odd-frequency component and f_e=f−f_o. For continuous uniform sampling the mean lift estimate is r Π₁[sin(2f_o)/2] where Π₁ projects to frequency one and r averages (27/5)v₁v₂ cos δ. In particular

    6561/12500 ≤ r ≤ 27/20.

Since |2f_o|≤1/2, the norm of sin(2f_o)/2−f_o is at most ||f_o||₂/24. By Fourier orthogonality, the odd-part bias norm is at most

    [max(|1−r|,1/3)+r/24] ||f_o'||₂/(2π).

Here the omitted odd frequencies start at three. The bracket is convex and ≤1/2 at both endpoints. The even-part bias norm is ≤||f_e'||₂/(4π) because its mean is zero. The two biases are orthogonal, giving total norm ≤1/(4π). This use of the derivative budget avoids accumulating errors from many independently estimated edges.

The sampled vector integrand sin(2f_o)e has Lipschitz constant at most √2(2+π)<9. Midpoint quadrature costs at most 9/(4·4096) before multiplication by r/2. Since 2π exceeds the perimeter of an inscribed regular dodecagon, π>3.1. Therefore the squared chord loss, bounded above by the real lift loss, satisfies

    L_stagger ≤ [5/62+(27/20)9/(8·4096)]² + (27/5)²/(2·6250)
              < 0.0091.

The synchronized risk exceeds 0.0207 by the alternating sine series. The guaranteed relative reduction exceeds 56 percent. This is a comparison of worst expected whole-field errors. It does not mean that every field improves, nor is it a classification probability. The staggered estimator discards higher frequencies and has a bias floor. It is designed for this finite accuracy target.

## SFR3 · CONDITIONAL · Sufficient control and loss ranges

For a dimensionless realization use the input of [804 PHT1–5](../phase-804-paid-phase-transfer/FINAL-MEMO.md) with w_code=1/2, unit initial contrast and no initial loss. Use triangular transfer of duration g and area π/2, with peak π/g and slew 4π/g². Let d_loss=(γ+ν)/2 during transfer and require d_loss g≤0.01. Duhamel comparison with the undamped transfer costs at most 0.01 in single-slot amplitude. Thus the four-slot coherence factor is ≥0.99⁸. Follow with crossed balanced rotations of duration g, area π/4, peak π/(2g) and slew 2π/g². Require uniform all-four readout survival ≥0.99, ideal number resolution and the indicated axis accuracy. Accept exactly the code-sector pair totals of CPF2. They exclude the fixed four-particle background. The resulting signed parity has v≥0.99⁹/2>0.45 and W≤1/2. Equal loss commutes with the passive layer, and the independent rail capture assumption is essential. Encoding over g/4 and the two gates leave 11g/4 per channel for other operations within 5g. Parallel operations require independent controls. This prices a normalized control box, not an identified device. The local phase-wrap hypothesis of PVT4 or an equivalent hidden averaging response is still required.

The rational receipt checks amplitude, bias, variance, series and shot constants. No physical calibration was performed. Timing labels, offsets and acceptance must be stable against private randomization. Shared electronics that alter gain depending on the axis or target assignment can invalidate the guarantee. A single faster channel, a scheduler with independent queries per simultaneous batch and all unrestricted marginal or signal-subspace receivers are outside the synchronized benchmark. Gate IV stays OPEN. Next test how much of the comparison survives detector calibration and excess noise with a priced independent standard.
