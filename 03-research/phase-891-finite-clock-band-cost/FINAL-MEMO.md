# CLOSED · Six levels for the positive-band source

## Record check

[868](../phase-868-static-reference-readout/FINAL-MEMO.md) SRDO1 assumes a kinetic band narrower than a step. [886](../phase-886-finite-clock-support/FINAL-MEMO.md) FCS1 resolves kinetic sums. [890](../phase-890-positive-band-emission/FINAL-MEMO.md) PFBE1 supplies a much wider band. [Search](bibliography/), [check](checks/cost.py), [receipt](experiments/cost.txt).

## FCBC1 · PROVED · Joint resource law

Use one PFBE1 output, known phase origin, uniform θ, no source remnant access, and an independent synchronized clock on M consecutive nondegenerate levels spaced by δ. Allow arbitrary final POVMs commuting with joint free energy, with invariant classical labels. No timestamp, pilot, extra drive or collective storage. Put the same independent 80 percent erasure before either receiver. No emission and erasure carry no phase. This compares final outgoing states without imposing a time gate on the invariant POVMs. The target 0.48 is an expected cosine per attempt, not a finite confidence threshold.

Let Q be emitted probability and p its normalized detuning energy density from PFBE1. For a clock population vector w define P(x)=sum_n w_n p(x−n). The optimal expected cosine is

    (3/4)(4/5) Q max_w ∫ √(P(x)P(x−1)) dx.

Indeed a pure clock with these populations has in the fiber of total energy 12+x four orthogonal rail components of norms √P(x−j)/2 conditional on emission. Normalize each present component, absorbing its known phase. The angle POVM on these directions with entries exp(i(j−k)α) relative to Haar measure integrates to identity, extended by uniform output on the complement. It attains the adjacent norm products. Conversely Haar averaging keeps only adjacent entries, whose integrated absolute values are at most one by positivity and Cauchy–Schwarz on diagonal effect measures. Mixtures cannot improve the maximum by linearity. Continuity follows from L¹ continuity of P and the squared root-distance bound by L¹, hence compactness gives attainment. The same covariant rule yields phase-independent risk.

A restricted decoder ignoring kinetic coherence already attains the prefactor times cos(π/(M+1)). Keep kinetic x fixed, mix rail and clock only within each fixed j+n by the same angle measurement, using known common detuning coordinates on all rails. This commutes with total energy. Choose clock amplitudes proportional to sin((n+1)π/(M+1)), n=0,...,M−1. Their adjacent sum is the largest eigenvalue of the path with off-diagonals 1/2, by substitution of the sine modes. Thus no advantage over this restricted class at the level of the minimum count follows merely from attaining the target.

## FCBC2 · PROVED · Five levels fail even exploiting the kinetic packet

In PFBE2 notation Q≥0.9−0.00055²>0.899 by orthogonal projection and Q≤0.9. For |x|≥1/2, integrating the inverse Fourier transform of M₀ sin²(s/8) on [0,8π] gives modulus

    M₀ |sin(4πx)| / (16 √(2π) |x| |x²−1/16|),    M₀²=0.9/(3π).

The band cut only removes tails. Since x²−1/16≥3x²/4, the conditional mass outside [−1/2,1/2) is at most

    (0.1/(π Q)) (1/256)(16/9)(32/5) < 0.0017.

Pad shorter clocks to five levels. In coordinates x=y+k, −1/2≤y<1/2, let z_k(y)=√P(y+k). Regard z as a unit vector of functions. The mass ε outside k=0,...,4 is at most 0.0017 by the preceding bound applied separately to each translate. The affinity is the quadratic form of the bilateral path with off-diagonals 1/2. Split the inside component along the normalized top five-site sine vector and its orthogonal complement of norm b, pointwise in y with norms integrated over y. The top eigenvalue is c=√3/2, the next 1/2. The two endpoint entries of the normalized top vector have combined norm 1/√6. Boundary crossing contributes at most √ε(1/√6+b) by Cauchy–Schwarz. The outside compression has norm at most one. Consequently the affinity is at most

    c+(1−c)ε+√(ε/6)−(c−1/2)b²+√ε b
    ≤ c+(1−c)ε+√(ε/6)+ε/[4(c−1/2)].

Multiplying by at most 0.54 gives strictly below 0.48. For six levels the restricted decoder gives at least 0.6 Q cos(π/7)>0.48 using cos x≥1−x²/2. The [check](checks/cost.py) verifies rational margins. Therefore six is the exact minimum for both receiver classes in this model. This is a span of five energy steps, with mean excitation 2.5 steps for the symmetric sine clock. It is not an optimum over arbitrary clock spectra or a cost for repeated use.

## OPEN

A synchronized fresh clock is itself a resource. Charge drift and recycling, impose local capture and compare reference preparation costs before any experimental conclusion. All gates and priority remain open.
