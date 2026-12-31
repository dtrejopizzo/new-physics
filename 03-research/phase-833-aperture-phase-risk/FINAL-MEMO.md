# CLOSED · Continuous phase risk under local control

## Record check

[832](../phase-832-local-aperture/FINAL-MEMO.md) LAP1 defines the compressed aperture interaction and Duhamel comparison. This analysis gives a prior risk bound without requiring a prefix simulator. [Search limitations](bibliography/). Priority OPEN.

## APR1 · PROVED · A pointwise information ceiling

Take any orthonormal positive-band packets f₀,f₁ in LAP1 and inject (f₀+exp(iθ)f₁)/sqrt(2). The pointer is the only output. Set D=lΔ/(2πℏv), d=min(1,D), g=∫ b(t)dt and

    q_j = sqrt(d) ∫ b(t) ||R_t f_j|| dt,
    C = min(1, 2(q₀²+q₁²)) ≤ min(1,4d²g²).

Here Δ is the full energy width. Since ||R_t||≤sqrt(d), the backward Duhamel argument gives ||e_j||≤q_j for the difference of final and free joint vectors on packet j. This holds even when the pointer includes a purification. Denote those final vectors by u_j. The actual joint output is Ψ=(u₀+exp(iθ)u₁)/sqrt(2).

For any pointer POVM the classical Fisher information is ≤C at every θ (ordinary score on positive probability density). Indeed subtract iQΨ from the derivative, with Q the system projection onto f₁ tensored with pointer identity. This leaves probability derivatives unchanged because Q commutes with pointer events. The corrected derivative is

    i[−Q e₀ + exp(iθ)(I−Q)e₁]/sqrt(2).

Orthogonality bounds its norm squared by (q₀²+q₁²)/2. For a POVM event the squared derivative divided by probability is at most four times the corrected derivative's effect quadratic form by Cauchy–Schwarz. Summing gives the claim for partitions and hence all records: the derivative measure has a density relative to the probability by the same inequality, and simple functions are dense in its L² test space. Alternatively subtracting iΨ/2 gives the cap one since the two u_j are orthonormal. No assumption on contrast at null events is required.

## APR2 · PROVED · Prior and finite sample consequences

Use a uniform fixed θ and estimate the real vector X=(cos θ,sin θ) with summed squared loss, allowing disk-valued estimates. Let G=E||E[X|record]||². Optimal risk is 1−G by conditioning. For one shot the outcome law relative to its phase average has density 1+a cos θ+b sin θ with a²+b²≤1, by expanding Ψ and positivity. Thus G is the outcome average of (a²+b²)/4. At each outcome the phase average of squared density derivative divided by density is at least (a²+b²)/2: pair θ with θ+π and use the average reciprocal of 1±x being ≥1. Isolated zeros are negligible. Therefore

    G ≤ min(1/4,C/2).

For N independent fresh electrons with the same unknown phase, allow settings based on the previous classical transcript, with fresh independent pointer preparations and conditional bounds C_i uniform over histories. The total score is the sum of conditional scores, each of conditional mean zero. Its second moment is at most F=sum_i C_i. Formally use the product of the conditional phase-average kernels as a parameter-independent reference on standard Borel records. The likelihood is a product of the bounded first-harmonic densities above, differentiable for each fixed transcript. At zeros the derivative vanishes. Finite N permits integration by parts around the circle.

Let m be the posterior vector and S the transcript score. Since X''=−X, integration by parts gives G=E[(m·X')S]. Also (m·X')²=||m||²−(m·X)² and E[m·X]=G. Hence G²≤(G−G²)F, including the trivial G=0 case. In particular

    optimal prior risk ≥ 1/(1+F) ≥ 1/(1+4 N d² g²)

for a common action cap g. The same lower bound applies to worst-case risk. At 100000 shots a risk at most 1/100 therefore requires d²g²≥99/400000. This is necessary only. It counts all outcomes and assumes known packets. Nuisance uncertainty cannot improve the optimum over a calibrated oracle. This analysis does not cover coherent memory between shots.

## APR3 · PROVED · Matching small-action order in a narrow aperture

Take I centered at zero, f₀ and f₁ with constant positive normalized envelopes on the lower and upper halves of the band respectively and zero elsewhere. These have identical energy density across phase choices in the superposition. Their time densities need not agree. For D≤1/8 and T≤ℏ/Δ the real part of ⟨R_t f₀,R_t f₁⟩ is at least D/4 throughout the pulse. Indeed the phase difference of any pair of integrand frequencies is bounded by πD+1<π/2, which alone is insufficient for cosine ≥1/2. Center the free arrival at T/2 by multiplying **both** packet spectra by exp(i E T/(2ℏ)) for the protocol. Then the bound becomes πD+1/2<π/3. Integrating the resulting cosine lower bound of 1/2 against the positive envelopes gives D/4 since the zero-phase overlap integral is D/2. The claim throughout this paragraph uses this centered preparation.

Use a ready +Z qubit, B_t=b(t) I tensor X on the aperture with b nonnegative and smooth of integral g, and read pointer −Y. Write s=gD. In the interaction picture ∫||G_t||dt≤s. The mean of −Y equals

    2 ∫ b(t) ||R_t (f₀+exp(iθ)f₁)/sqrt(2)||² dt + remainder,

where the absolute remainder is ≤2s². Indeed the Heisenberg derivative is the conjugate of i[G_t,Y]=−2b(t)R_t*R_t tensor Z, so the displayed positive sign uses the reversed readout −Y. Replacing the conjugation by identity costs at most 4||G_t||∫₀ᵗ||G_u||du by unitarity. Use −Y consistently as the recorded sign. Averaging this sign times cos θ gives at least s/4−2s²≥s/8 when 0<s≤1/16. By conditional Cauchy–Schwarz the explained square is at least the squared correlation. Thus

    s²/64 ≤ optimal single-shot G ≤ 2s².

This establishes order only. The fixed binary readout extracts one component and need not identify the full circle. A finite smooth pulse such as 2g sin²(πt/T)/T has peak 2g/T and slew 2πg/T² in angular units. No optimization of those constants or claim of a device is intended.

## OPEN

Determine whether both quadratures can attain the finite-sample order at the same calibrated resource cost. Test coherent memory and phase-blind marginal pairs separately. The result is a model-specific one-electron bound without sea, losses or electronic capture dynamics.
