# CLOSED · What a detuning limit misses

## Record check

[TRF1](../phase-115-thermal-rate-floor/FINAL-MEMO.md), [CAL1](../phase-127-causal-loading/FINAL-MEMO.md), [SWK4](../phase-128-switching-work/FINAL-MEMO.md), [search](bibliography/). The reopening condition of 128-2 is met by explicitly pricing phase modulation. Priority OPEN.

## ISP1 · NO-GO · Detuning and peak slew alone at CAL1 limits

Use z′=(iε−|c|²/2)z+c y and yout=y−conj(c)z in phase 126 units (ε labels collected frequency). If z implements the real-coupling capture at ε*, the substitution z̃=exp(−iΔx)z implements it at ε=ε*−Δ with c=β exp(−iΔx). The full outgoing field is unchanged and the level differs only by a known phase. Take ε*=±ln 5 and ε=±ln 4 of corresponding sign. Since |Δ|<1/4, β²<0.002 and |β′|≤6/(√δ L^(3/2))+β³/2<0.001 at L=40000, even |c′|<0.013 meets CAL1. Compensation while isolated or a release phase adjustment leaves occupations invariant. The endpoint energy change of the full process with levels restored to zero is identical to SWK4 since the field outputs and final occupations coincide. The drive now supplies the difference in ramp work. Thus this cap admits contrast above 0.664 below 1.34 bare work.

## ISP2 · PROVED · Exact scalar control identity

For a finite interval let c be complex H¹ with zero endpoints, ε real bounded measurable, w(x)=exp(−∫_x^end |c|²). The incident terminal ket is g=√w conj(c) exp(i∫_start^x ε) up to a constant phase. It belongs to H¹ on the line by zero extension. Its squared norm is 1−w(start). Define D=c′−iεc. Then

    ||g′||² = ∫ w |D|².

Indeed writing s=|c|², the additional terms in w|D+sc/2|² are w(ss′/2+s³/4)=(ws²)′/4. Their integral vanishes. This identity counts both sidebands and the carrier, and is invariant under the simultaneous change of phase and detuning in ISP1. The uncaptured initial fair mode is at frequency zero.

## ISP3 · PROVED · Arbitrary passive processing after disjoint captures

Allow any finite number of separate initially fair levels, each collecting once in disjoint time slots on a common thermal line or on independent lines. For each require

    ∫ w |c′−iεc|² ≤ (ln 4)².

Allow all number conserving one-body processing of these memories and independent fair auxiliaries, with inaccessible outgoing fields. Include independent release noise modes of thermal mean 1/2 as fair auxiliaries. For the one-body covariance they can be represented at zero energy. The stored rows including initial components form an isometry from the memory space into the input space. Their differentiated field parts have disjoint support even for adjacent intervals. Thus every normalized superposition has second frequency moment at most (ln 4)², including the zero-energy inputs. This argument needs no independence between successive samples of the thermal sea.

For its spectral probability measure μ, the absolute displacement from half occupation is at most ∫tanh(|ν|/2)dμ/2 ≤ tanh((ln 4)/2)/2=0.3 by concavity and Cauchy–Schwarz. Hence every output pair has contrast ≤0.6. This includes randomized processors independent of outcomes. It excludes conditioning on measured occupations.

The four CAL1 rows have moment λ((ln 4)²+π²/L²) by direct differentiation of the sine packet, strictly within the cap at L=40000. The identical release interface is downstream in both cases. The quartic processor therefore delivers above 0.63936 at the common 1.70 bare work cap by CAL2 and SWK3. The gap exceeds 0.03936 in normalized contrast. This control class can use other envelopes and arbitrarily many slots. It still limits the spectral resource per coherent direction rather than total incident energy.

## ISP4 · PROVED · Extension test for overlapping channels

For vector memory with bounded Hermitian H and column coupling c in H¹ with zero endpoints, use generator iH−cc*/2 and noise column c. Write V(x) for propagation from x to the terminal time. Then V′=V(−iH+cc*/2) and the incident row kernel is R=Vc. Integrating (VV*)′=RR* gives the isometry including the initial levels. With B=c′−iHc+c||c||²/2, the full second moment matrix is

    ∫ R′R′* = ∫ V B B* V*.

Its largest eigenvalue is the maximum moment over normalized output directions by Plancherel. Requiring this matrix ≤(ln 4)² I suffices for the same proof, including overlapping coherent captures. Diagonal entries alone need not bound that eigenvalue. Next determine whether a practical bound on laboratory commands can enforce the matrix inequality without solving the propagator, and test the effect of measurement feedback.
