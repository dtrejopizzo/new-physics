# CLOSED · Four ports suffice for a strict exchange gain

## Record check

[277-1](../phase-277-exchange-information/FINAL-MEMO.md) reopens by mixing both signal ports equally with reference modes. Use [SPR1](../phase-276-separable-readout/FINAL-MEMO.md), [CPH1](../phase-270-continuous-phases/FINAL-MEMO.md) and [OCR2](../phase-268-coherent-record/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## SXG1 · PROVED · Exact threshold within a passive family

Take equal positive contrasts c<1, local phases x near zero on the zero-sum plane, single-use Fisher trace per pass. SPR1 with the isotropic CPH1 inequality gives the separable ceiling 2c² even for arbitrary entangled preparation. Indeed each normalized effect obeys ||∇l||²≤2(c²−l²)≤2c²(1−l²) by CPH1, so the product-effect proof carries through.

Use two reference rails r₀,r₁ and code labels 0,1,2. With N=2+t and t≥0 prepare the normalized superposition

    (e^{iα}|r₀,0⟩ + i√t |r₁,1⟩ + e^{−iα}|r₀,2⟩)/√N.

Apply the phase plate and symmetric receiver as before. Count in the four modes (r₁±s₀)/√2 and (r₀±s₁)/√2 where s denotes output rails. These rotations conserve number and require no interaction between the electrons at readout. Preparation is still entangled for t>0.

Write g=cos(2α), d=e₀−e₂, f=e₀+e₂−2e₁. The two same-pair coincidences project onto r₁s₀ and r₀s₁. Each cross-pair coincidence projects onto (±r₁s₁±r₀s₀)/2 by antisymmetry. Pool these four by relative sign. At zero, probabilities and gradients multiplied by N are

| Record | N times probability | N times gradient |
|---|---|---|
| first pair | t/2 | 0 |
| second pair | 1−cg | c sin(2α)d |
| cross sign σ | (1+cg+t/2)/2 | c[−sin(2α)d+σ√t cos(α)f]/2 |

To see this, for the cross signs take amplitudes e^{i(α+x₀)}, σi√t e^{ix₁}, e^{i(−α+x₂)}. The pooled weight times 4N is their summed squared moduli plus c times all ordered cross products by the OCR2 Pauli blocks. The second pair uses the first and negative last amplitudes with divisor 2N. The two axes d,f are orthogonal with squared lengths two and six. Thus the ratio to the separable ceiling is

    R=[(1−g²)/(1−cg)+(1−g²+3t(1+g)/2)/(1+cg+t/2)]/(2+t).

With A=(3−c)/2 and B=(1+3c)/2−c², multiplying R−1 by (2+t)(1−cg)(1+cg+t/2) gives

    −2(1−c²)g² + tg(A−Bg) − (1−cg)t²/2.

Strict gain requires g>0 and A−Bg>0. Maximizing the quadratic in t gives t=g(A−Bg)/(1−cg), with positive maximum iff (A−Bg)²/(1−cg)>4(1−c²).
The left side decreases there since cA−2B+cBg≤cA−B=(c²−1)/2. Taking g down to zero gives the exact existence condition

    17c²−6c−7>0, equivalently c>(3+√128)/17.

The [check](checks/strong.py) brackets the root between .841 and .842 (an initial .842–.843 bracket failed). The [receipt](experiments/strong.txt) proves R>1.0009 at (c,g,t)=(.9,.2,.2) and R>1.0572 at (.999,.9,.7).

## SXG2 · PROVED · Simultaneous gain

Record a uniform random permutation of the three physical phase labels and implement the same design after relabeling. This is feasible without code processing after imprint: for permutation π the three channel matrices P_{πj} can be right multiplied by P_{π0} without changing any block products. The two nonidentity matrices then differ by phases from orthogonal Pauli axes. Absorb those phases into preparation and rotate the ordered axes to X,Z by a signal mode unitary (the third axis completes a proper rotation). Hence the Fisher matrices are permuted in phase coordinates. Their mean is scalar on the zero-sum plane by permutation symmetry, namely R c² I. A separable strategy can attain c² I by uniformly probing the three optimal edges but cannot match both improved directions by the trace ceiling.

One may also randomize the sign of α and of i together, conjugating the real-port experiment. Probabilities at zero are unchanged and phase gradients reverse while real contrast scores do not. This removes their cross information as in CPH2. No finite-risk claim follows from local information alone.

## OPEN · Unequal receiver

The seeded [exploration](checks/search.py) alternated input and frame perturbations for four and five ports. Equal contrasts suggested the balanced couplers above. Neither CAT2 run exceeded the weighted separable ceiling in this search. This is neither a converse nor evidence that preparation is free. Determine if asymmetry can be offset by changing the probe or the frame.
