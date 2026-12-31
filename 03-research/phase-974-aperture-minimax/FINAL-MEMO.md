# CLOSED · A finite window resolves a continuum, slowly

## Record check

[973](../phase-973-hidden-memory-drift/) allowed invisible labels. Here every parameter is a physical orbital and the target is its one-body excess projector. Use the sea representation of [643](../phase-643-filled-sea-diameter/). [Design](DESIGN.md) and [priority limits](bibliography/). The finite budget example was added after the rate calculation.

## APM1 · PROVED · Experiment and rate

Time is in aperture units and angular frequency in inverse aperture units. On each fresh sea inject one electron with unit spectral amplitude f in H¹₀(1,3), extended by zero, derivative norm at most 10. Thus its unitary inverse Fourier transform u has RMS time about zero at most 10 by Plancherel. Target P is the excess projector onto u, with loss half trace norm between density operators. This equals the largest discrepancy in occupation probability over orbital projections for two pure targets by diagonalizing their traceless rank-two difference.

Allow N independent preparations including blank sea calibration. Access is confined to I=[−1/2,1/2] on every copy. Even allowing collective local effects for the lower bound, and using only one passive orbital count per copy with changing settings for the upper bound, minimax expected loss has order

    log log N / log N     as N tends to infinity.

Settings are compatible within each copy only. No shot-wise simultaneous sharp values are inferred. The sea is stable between blanks and signals. Control complexity is unrestricted.

## APM2 · PROVED · Continuous phase obstruction

Take g the normalized first Dirichlet sine on (1,2). In the first n+1 normalized Dirichlet sines on (2,3) choose a real unit h orthogonal to powers (ω−5/2)^j for 0≤j<n. Dimension gives existence and derivative norm at most π(n+1). Set

    f_θ = √(1−b²) g + b exp(iθ) h,    b= 14/[5(n+1)], n≥3.

The derivative norm squared is at most π²(1+196/25)<100. All energy densities coincide. The phase is observable globally by mixing g and h. On I the time norm δ of h is at most 4^(−n)/n! by real-axis exponential Taylor remainder after removing the carrier, Cauchy–Schwarz and unit interval length.

For any even local effect A, the transition between the two one-electron vectors equals

    ⟨Ω, [a(h), A] a†(g) Ω⟩.

Indeed h annihilates the sea and is orthogonal to g. The portion outside I commutes with A by CAR locality, so the absolute value is at most 2δ by the CAR norm. This holds on the local von Neumann closure by weak continuity. Odd parts have zero matrix elements by parity. Hence opposite phases have local operational distance at most 8bδ (a conservative bound). Telescoping product states costs at most N times this distance, since slicing an effect by the other normal states leaves an effect. This includes adaptive processing and independent blanks.

Opposite targets have distance 2b√(1−b²). Integrating the triangle inequality against the common part of the two outcome laws gives worst expected loss at least

    b√(1−b²) max(0,1−8Nbδ).

Take n=ceil(2 log N/log log N) for large N. The bound n! ≥ (n/e)^n makes Nδ tend to zero. For N=100000 take n=7, b=7/20. Then 8Nbδ ≤ 280000/(16384·5040)<1/250 and √(1−b²)>93/100. The risk exceeds 0.32 even with exact sea knowledge. This is a worst-case reconstruction loss, not a percentage of failed detections.

## APM3 · PROVED · Matching reconstruction

On I use orthonormal real polynomials L_j(t)=√(2j+1) P_j(2t) with P_j the ordinary Legendre polynomials. Estimate the matrix of K(t,r)=u(t) conjugate(u(r)) through degree m in each variable. Occupation differences between signal and blank equal the quadratic form of K by the CAR and empty positive band. Use basis vectors and normalized sums with relative phases 0 and π/2 for each unordered pair. Polarization recovers both components by subtracting the mean of the diagonal entries (with the appropriate imaginary sign). There are (m+1)² settings per preparation type. Divide N evenly, discarding leftovers. Bernoulli variance at most 1/4 and triangle inequality give expected absolute coefficient error O((m+1)/√N) uniformly as N/(m+1)² grows.

Retain only j+k≤m and evaluate the resulting polynomial on the square of radius R=m/1000, zero elsewhere. To control extrapolation, expand the Fourier integral for K in the single real phase ωt−νr through total degree m. The spectral L¹ product divided by 2π is at most one. Thus uniform remainder on radius a is bounded by (6a)^(m+1)/(m+1)!. The polynomial part is reproduced exactly by total-degree projection. On I each remainder coefficient is at most 3^(m+1)/(m+1)! by Cauchy–Schwarz. For R≥1 the Legendre recurrence gives |P_j(2t)|≤(5R)^j by induction (4R+1/(5R)≤5R). Hence expected Hilbert–Schmidt error inside the large square is bounded by

    2R { (6R)^(m+1)/(m+1)! +
      (m+1)²(2m+1)(5R)^m [3^(m+1)/(m+1)! + O((m+1)/√N)] }.

With m=floor(log N/(4 log log N)) the factorial terms decay exponentially in m since 15e/1000<1, and the noise term is N^(−1/4+o(1)). Outside the square the Hilbert–Schmidt tail is at most √200/R by the time moment. Select a nearest unit rank-one projector in Hilbert–Schmidt norm by taking a largest eigenvector of the Hermitian finite-rank estimate including its zero eigenspace (fixed tie breaking). Triangle inequality costs at most twice the total error and pure-state trace distance equals Hilbert–Schmidt distance divided by √2. This proves the rate. Exact local data identify the projector by the same approximation with vanishing noise.

## Scope

The lower family has appreciable amplitude outside the aperture. It does not impose identical time densities or a lower capture threshold. The upper asymptotics give no useful finite-budget guarantee here. An informative next test is the rate for a specified smooth phase observable or a preparation class with certified temporal concentration, with finite slew and imperfect blank matching. No claim about universal thermodynamic ceilings, interacting seas or priority.
