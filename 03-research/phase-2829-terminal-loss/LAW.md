# Independent transmission and uniqueness of the terminal map
## Record check
[Screen](bibliography/), [2828 G](../phase-2828-hidden-storage/LAW.md), [finite response](../phase-2812-tail-design/LAW.md), [free tests](../phase-2810-selective-storage/LAW.md), [linewidth](../phase-2804-lorentzian-bank/LAW.md). Reopen 2828-7. Test the finite bank itself, not just the infinite linewidth relaxation. Bounds rounded after evaluation.

## TL2829A · CONDITIONAL · Contract
Use the exact two-row finite response of TD2812 on the entire 65-unit clock as the target S. Its construction already uses η=.8. Keep the same static bank with N=11800, b=3.5, a=3b²/4, c=b²/2, λ=a+c, L=36, τ=tanh(aL/2), angular carrier ω=11.8. Permit any passive terminal contraction with vacuum ancillas and uniform independent intensity transmission p, equivalently an effective row operator of norm at most √p. This includes replacing the original rows entirely. The target is the transfer on arbitrary incident waveforms. Statistical equivalence for the chosen source is weaker.

## TL2829B · PROVED · Exact criterion
In rotating coordinates write h=(I+K_N)r as in PS2810B. The transformation is boundedly invertible on this finite interval by Volterra iteration. Every row of the terminal bank therefore acts through a free trigonometric polynomial on r. Different rows cannot agree on all inputs: one complete period is available, the frequencies ν_n=2πn/L are distinct and all coupling weights b√μ_n are positive. Orthogonality over a period proves uniqueness up to the fixed terminal phases.

For a unit output combination let v be the corresponding unit rotated target column on the aperture, zero extended and periodized. Write v_n for Fourier coefficients with Parseval LΣ|v_n|²=1. The free target coefficients w_n have modulus √η |v_n|√[(λ²+ν_n²)/(a²+ν_n²)] on the retained indices. The unique squared row norm is therefore

    R(v) = η L Σ_{|n|≤N} (λ²+ν_n²)|v_n|² / (2ab²τ).

The exact threshold p_* is the largest R(v) over the unit output sphere. Necessity follows from uniqueness. Sufficiency follows by dividing the row map by √p and completing this contraction with vacuum modes using the positive square root of the output defect. Output basis rotations leave p_* unchanged.

## TL2829C · NUMERICAL · Infinite sum
Let S₀ be the raw two-column Gram and J the raw derivative Gram after rotation. The full Parseval sum gives maximum η(λ²+d)/(2ab²τ) with d the largest generalized eigenvalue of (J,S₀). In the [replay](checks/control.py) the matrix slack is (5b⁴/16)S₀−J. In the TD2812 basis the derivative of e_j+e_{j+2} is −2(2j+3)(−i)^j P_{j+1}(2t−1). Thus physical differentiation contributes D₀, rotation contributes ω²S₀ and the cross term is 2ωC₀ as in LB2804E. The real symmetric form also controls complex combinations. Bisection tests strict positive definiteness of slack minus t S₀ with exact leading minor and determinant, enclosing 5b⁴/16−d between lo and hi. Since η(λ²+5b⁴/16)=2ab² and 1−τ<10⁻¹⁰, this gives the upper bound in E.

## TL2829D · PROVED · Uniform tail
Apply TD2812C to the same polynomial endpoint jets, now weighting each omitted coefficient by √(λ²+ν_n²). For the shifted frequency magnitude u=|ν_n±ω|>W=2040, this weight is at most √1.02 u by direct substitution. Every unit combination of the raw columns after normalization has coefficient norm at most one since S₀ exceeds I. Thus TD2812's endpoint bounds E_j remain valid. Integration by parts terminates because the unrotated profiles are polynomials and orders zero through two vanish at the edges. For order j≥3 the remaining inverse power after the u factor is j. Apply the two half-line squared endpoint estimate with exponent 2j, then triangle inequality. The omitted Parseval energy weighted by λ²+ν_n² is at most 1.02 times the square of

    Σ_{j≥3} √[2 E_j²/(3(2j−1)W^(2j−1)) · (1+84(2j−1)/(36W))].

Here one first removes the common √1.02 multiplier pointwise before summing squared coefficients, retaining the oscillatory cancellation of the unweighted endpoint differences. For a lower bound on the maximum use the maximizing full-sum direction and subtract this uniform loss.

## TL2829E · NUMERICAL · Threshold
[Output](experiments/control.txt) gives 0.999994060215 < p_* < 0.999994557926. Thus independent loss of six parts per million is already too large for exact reproduction, whereas five parts per million is feasible under A. This is a threshold for this particular synthesis and static port. It is not a measured transmission.

## TL2829F · PROVED · Stable separation
Choose a maximizing direction in B, with terminal vector z of norm √p_*. For competing effective vector z' and full-clock response difference δ in L², the free polynomial difference has norm ≤Dδ with D=1+c(4/a+65aL/(9N)). Indeed taking adjoints multiplies the measured difference by I+K_N*, and Young's inequality uses at most two complete periods of the positive periodized exponential kernel, plus the uniform omitted weight sum of HI2828F integrated over 65 units.

Take the terminal inner product with z. In free coefficients its weights are conjugates of w_n divided by b²μ_n. Parseval over one contained period and Cauchy yield

    |〈z,z−z'〉| ≤ Dδ √η [(a²+λ²)/2+1700]/(2ab²τ).

This uses √[(a²+ν²)(λ²+ν²)]≤(a²+λ²)/2+ν² and ||v''||≤1700 from TD2812's curvature check and carrier product rule. Extension introduces no derivative atoms because both endpoint jets vanish. This dual test avoids multiplying noise by the worst inverse coupling.

## TL2829G · NO-GO · Independent 80 percent
The left side is at least p_*−√(p p_*). With p=.8 the replay puts the right multiplier under 36.253, and requires δ>.002912. This also lower bounds the full transfer operator norm difference and hence Hilbert–Schmidt error. Even against the ideal aperture columns the distance exceeds .0029055 by TD2812's 6.431 ppm approximation. A response within the earlier approximation budget is impossible. This does not bound all estimators on other waveforms. OPEN — optimize information or bound risk directly for the independently attenuated bank without imposing waveform matching.
