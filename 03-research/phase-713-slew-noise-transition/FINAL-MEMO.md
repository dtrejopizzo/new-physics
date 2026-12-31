# CLOSED · Absolute slew, weak loading and false positives

## Record check

[712-1](../phase-712-priced-local-moments/FINAL-MEMO.md) charged normalized captured modes. [005](../phase-005-detector-response/CAPTURE.md) and [703](../phase-703-finite-strength-loader/FINAL-MEMO.md) already treat inverse loading. Route 474-1 prices thermal slew. [Search limits](bibliography/README.md). The uniform dark-rate crossover and fixed loading comparison were chosen during analysis. No priority or device readiness claim.

## SNT1 · PROVED · Statistical experiment

Keep the entire PLM2 phase disk, positive-energy carrier L, templates f,g and filled negative half-line on one chiral channel. Fix the aperture (0,T) and units. Use the resonant Markov input-output model for a single initially empty dot with no recirculation. In a frame fixed at the Fermi edge take

    b' = −c² b/2 + c a_in,     0≤c≤A,   |c'|≤S,   c(0)=c(T)=0,

with positive fixed A,S and absolutely continuous real coupling (units time^(−1/2)). The input is an operator distribution with delta CAR. The integrated solution defines the model rigorously as a row on the initial dot plus L² line. Its terminal signal kernel and norm are

    w(t)=c(t) exp(−∫_t^T c²/2),     q=||w||²=1−exp(−∫ c²).

Indeed integrating the scalar equation gives this row and differentiating the squared attenuation yields q. The remaining squared coefficient is 1−q, preserving CAR. Conversely for nonnegative w with q<1 set D(t)=1−∫_t^T w² and c=w/√D. Then D'=w² and the formula holds exactly. In particular

    ||c'||∞ ≤ ||w'||∞/√(1−q) + ||w||∞³/[2(1−q)^(3/2)].

A binary readout has probability d+η p for occupation p, known slope 0<η<1 and unknown stationary intercept 0≤d≤d_max≤1−η. This models false clicks on empty and missed clicks on occupied dots. No extra timing information is returned. Each shot resets independently. Allow arbitrary classical feedback between shots including source-off controls. Because w is real, half its spectral mass lies below zero. Writing b_j=〈w,e^{iLt}j〉 for j=f,g gives exactly

    p_off=q/2,   p_on=q/2 + (|b_f|²+|b_g|²)/2 + Re(z b_f conjugate(b_g)).

The added covariance is supported above zero, so p_on≤q. These statements follow by evaluating the row covariance. Hardware applicability is conditional on this wide-band model, real resonant drive and calibrated slope and templates.

## SNT2 · PROVED · Adaptive lower bound and matching construction

For large L, worst-case squared complex error over |z|≤1 and the allowed intercepts, optimized over the stated experiments with N total shots, satisfies

    R ≍ min(1,(L² + d_max L⁴)/N).

Constants are uniform in d_max. For a fixed d the same order holds with d replacing d_max, even if the lower-bound receiver knows d. The upper estimator does not need d.

**Lower bound.** Put H=√T(S+A³/2) and C=max over j=f,g of H||j||₂+||j'||₂. The derivative of w has norm ≤H by differentiation. Integration by parts and Cauchy–Schwarz give |b_j|≤min(√q,C/L). Write x=C²/L². Two click probabilities at z,z' differ by at most η|z−z'| min(q,x). Every click probability is ≥d+ηq/2 and its complement ≥η exp(−TA²). The Bernoulli relative entropy is bounded by squared difference divided by the second probability times its complement by log t≤t−1. Discard identical deterministic records. Since min(q,x)²/(d+ηq/2) is maximized at x over q≥0, conditional divergences sum to at most

    N η exp(TA²) |z−z'|² x²/(d+ηx/2).

Settings under the same prior transcript have the same policy and blank shots add zero. With K the coefficient of N|z−z'|², take z=±i min(1,1/√(8NK)). Pinsker gives total variation ≤1/2. Nearest testing then forces risk ≥min(1,1/(8NK))/4. This uses only equal-marginal Pauli partners.

**Upper bound.** Use the two compact smooth complex h from PLM2 with overlap pairs (1,1),(1,i). For each choose a real smooth compact envelope M≥2|h| by a constant times a cutoff equal to one on its support. Set

    v=M+2 Re(exp(iLt)h),     w=a v/L.

This is nonnegative. Let V=max(||M||∞+2||h||∞), U=max(||M'||∞+2||h'||∞+2||h||∞) over settings. For L≥1 we have ||w||∞≤aV/L and ||w'||∞≤aU. Choose fixed a>0 so Ta²V²≤1/2, √2 aV≤A and √2(aU+a³V³)≤S. The exact inverse in SNT1 is feasible. This is absolute slew control with arbitrarily fast small oscillations. There is no fixed spectral cutoff on the drive.

For each template j the scaled overlap L b_j/a differs from the target 〈h,j〉 by at most

    E/L,    E=max [||(Mj)'||₁ + ||(hj)'||₁/2]

over both templates and settings, by integrating the L and 2L side terms by parts. For L≥10E the real two-row map of scaled cross terms differs from identity in operator norm by ≤√2(2/10+1/100)<1/2. Indeed complex coefficient error equals the Euclidean row error. Use its exact inverse of norm ≤2.

Allocate floor(N/4) independent samples per setting and on/off status. Subtract the blank mean, divide by η, remove the known diagonal and scale by L²/a² before inversion. For N≥8 the squared error after disk projection is bounded by

    128 L⁴ (d+Ta²V²/L²)/(N η² a⁴).

Each raw mean has variance ≤8(d+Ta²V²/L²)/N and there are four means. Projection gives also a uniform bound of four. Zero estimation suffices for smaller N at large L. This proves the claimed order and prices blank subtraction. No finite hardware constants have been measured.

## SNT3 · PROVED · Fixed loading restores quartic cost

Require additionally q≥q₀>0. The previous lower proof now uses d+ηq₀/2 directly and gives quartic cost even for d=0. For attainability assume a smooth nonnegative compact baseline w₀ with q₀<||w₀||²<1 whose inverse has strict amplitude and slew slack. Such baselines exist for sufficiently small q₀ by scaling any nonzero nonnegative bump. Use w₀+a v/L. For sufficiently small a the inverse stays feasible uniformly for L≥1 since w changes by O(a) in W¹∞, D stays bounded away from zero and c'=w'/√D−w³/(2D^(3/2)). The norm floor holds by nonnegativity. The baseline adds O(L⁻²) to each unscaled overlap by two integrations by parts. Thus the same scaled rows converge and the estimator has error O(L⁴/N) using bounded variances.

## Next dependency

The sharp distinction is between normalized mode speed and absolute physical coupling slew. The weak protocol pays with q of order L⁻² (the target overlap gives the lower bound). A fixed readout floor or a positive minimum loading removes its rate advantage. Test finite drive response, uncertain slope and template drift before making a shot-budget claim. No conclusion about arbitrary many-dot hardware or a thermodynamic ceiling follows.
