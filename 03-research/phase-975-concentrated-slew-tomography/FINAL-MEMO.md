# CLOSED · Single real loader with a capture promise

## Record check

[601](../phase-601-moment-minimax/) and [605](../phase-605-live-sea-minimax/) precede the rate of [974](../phase-974-aperture-minimax/). The contribution tested here is the joint restriction below. Use [713](../phase-713-slew-noise-transition/) for inverse loading and the first-order response convention of [926](../phase-926-slew-aperture-loader/). [Design](DESIGN.md) and [sources](bibliography/). The explicit floor example was selected after design.

## CST1 · PROVED · Joint law

In APM1 require aperture mass at least p, with one normalized g satisfying both strict inequalities (mass above p and derivative norm below 10). On each independent shot allow one initially empty Markov dot, real nonnegative coupling c vanishing at endpoints, drive v=c+τc' with fixed τ>0 and |v|≤A, |v'|≤S for arbitrary fixed positive A,S. Drive may be signed. The terminal count has ideal mean given by the occupation of the subnormalized row w of SNT1. Allow a fixed known efficiency η in (0,1] multiplying this mean. Each binary conditional probability may differ from its ideal value by at most ε, adversarially within [0,1]. Charge all blanks. For L=min(√N,1/ε), taking 1/0 infinite, the minimax expected half trace loss is

    Θ(log log L / log L) as L tends to infinity.

Any fixed positive ε gives a nonvanishing floor. Constants can depend on the strict point and hardware. This is a slew and response constraint, not a hard frequency cutoff or a drive precision budget.

## CST2 · PROVED · Lower bounds

Among the first n+2 band Dirichlet sines choose a unit h orthogonal to g and powers of frequency offset from 2 of degrees below n. Then ||h'||≤π(n+2)/2 and its aperture norm δ≤2^(−n)/n! by APM2 with band length two. For b=κ/(n+2) with fixed sufficiently small positive κ, the entire circle √(1−b²)g+b exp(iθ)h obeys both constraints for all large n by triangle inequalities. Opposite points have distance 2b√(1−b²). The local effect argument of APM2 gives risk at least b√(1−b²)(1−8Nbδ) even at zero drift. Choose n=ceil(3 log L/log log L) when L=√N. When L=1/ε use the same n and note 8bδ≤2ε eventually by the factorial bound. At every setting choose the midpoint of the two ideal probabilities under both alternatives. This gives identical adaptive transcripts including blanks. For fixed ε choose a sufficiently large fixed n. These are physical orbital alternatives without hidden labels.

Finite example at N=100000. Take g=cos(π(ω−2)/2) on the band, n=10, h in sine indices 2 through 12 satisfying the ten moments, b=2/5. The derivative norm is at most π/2+12π/5<10. The aperture norm squared of g is at least 8(23/24)²/π³ by averaging the carrier-removed real amplitude over I (sinc at half offset is at least 23/24), then squaring. This exceeds 0.23 using π<22/7. Thus the perturbed mass exceeds 0.19 since √0.84>0.916, √0.23>0.479 and δ<10^(−9). The risk exceeds 0.36 by the preceding bound. Mass is the source probability in the window, not terminal dot efficiency.

## CST3 · PROVED · Real drive reconstruction

The real symmetric kernel H=Re K of APM3 suffices. Its operator is half the sum of the positive-band projector and its complex conjugate supported in the negative band. Compression to [1,3] in frequency and multiplication by two therefore returns the desired projector. This separation requires the positive carrier.

Use taper a(t)=(1−4t²)^3 on I and zero outside. For degrees through m use real window rows proportional to a, a(1+P_j(2t)) and sums of any two such rows, with P_j the Legendre polynomials. They are nonnegative and vanish with two derivatives at the ends. Each unscaled row has C² norm O((m+1)^4) by the polynomial Markov inequality twice and |P_j|≤1. Multiply by λ=κ₀/(m+1)^4. The inverse c=w/(1−∫_t^{1/2}w²)^(1/2) has C² norm O(κ₀) uniformly for small κ₀ since the denominator squared is ≥1/2 and its first two derivatives are w² and 2ww'. Thus fixed small κ₀ meets both drive caps including switch-on and switch-off.

Blank subtraction and division by ηλ² estimate quadratic forms of H. Sums give all real cross terms by polarization, and subtracting the baseline gives the tapered Legendre rows. With O(m²) settings divided evenly, each entry for rows a L_j of APM3 has expected absolute error O((m+1)^10/L). Indeed centered shot differences are martingale differences of variance ≤1, conditional biases contribute ≤2ε and the two normalizations cost O(m+1).

Fit the polynomial of total degree ≤m by weighted least squares in the sense of solving its moment equations against a(t)a(r)L_j(t)L_k(r), j+k≤m. The Gram inverse costs only polynomial growth. For any polynomial z of degree ≤m on I, Legendre expansion gives sup |z|≤(m+1)||z||₂. Removing endpoint strips of width 1/[4(m+1)²] leaves at least half its squared norm and a≥[1/(2(m+1)²)]³ there. Apply twice by slicing. The Gram minimum eigenvalue is therefore at least 1/[256(m+1)^12]. The total-degree Taylor polynomial of H is reproduced exactly in the absence of remainder. Each remainder moment is bounded by 3^(m+1)/(m+1)! as in APM3.

Consequently on radius R=m/1000 the expected Hilbert–Schmidt error is bounded by a fixed polynomial in m times

    (6R)^(m+1)/(m+1)! + (5R)^m [3^(m+1)/(m+1)! + 1/L].

This follows by summing the coefficient bounds with the Legendre recurrence of APM3. With m=floor(log L/(2 log log L)) this is o(1/m). Zero extension adds O(1/R) by the same second moment bound. Frequency compression is contractive in Hilbert–Schmidt norm. Double, then choose the nearest pure projector as in APM3. This proves CST1 without complex drive phases.

## Limits

A fixed capture floor with slack leaves small hard-to-see coherent components. The boundary at maximum concentration is excluded. Unknown transfer functions, finite setting precision and genuine interacting propagation remain open. Next compare with estimation of physically specified local coherences under the same drive constraints. No hardware or novelty verdict.
