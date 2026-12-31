# CLOSED · An unconditional Gaussian bound with charge fluctuations

## Record check

[Design](DESIGN.md), [screen](bibliography/), [fixed score and private routing](../phase-1220-pentagon-loss-audit/FINAL-MEMO.md), [pairing inequality GW1](../phase-091-paired-mixture-witness/FINAL-MEMO.md). Keep the independent single-electron quadrature probe, trusted ten-port network, four extra vacuum inputs, secret phase and fresh private permutation. Allow any convex fermionic Gaussian state on the four background modes, including anomalous pairing, arbitrary one-body matrix and charge fluctuations. For each history the detector is diagonal with arbitrary deletion conditioned on the physical occupied subset, without extra current side information. We score **R=w·r per launch**, with zero for every record outside the prescribed triples. No subtraction of an acceptance indicator.

## FP1221A · PROVED · Exact charge lift

Let p_n denote the input probability of n background particles (0 through 4). Number coherences do not contribute because the passive network and diagonal count effects commute with total charge. Conditional on n the ideal total count is n+1. Let q_n be the probability of retaining exactly three after private routing for an input subset of that size. This depends only on n and history. Indeed the uniform permutation sends any fixed logical subset uniformly onto physical subsets of the same size. Conditional on its image, its bijection onto that image remains uniform. Hence conditional on a retained triple every logical subtriple is equiprobable, regardless of the physical deletion rule. Set q_n=0 for n<2.

Let Γ_n be the **unnormalized** two-particle reduced matrix of the n-sector with trace p_n times binomial(n,2), in normalized wedge coordinates. Its entries are expectations of pair creation and pair annihilation in that sector, ordered so that at n=2 it is the density block itself. With H the operator of PL1220A,

    E R = Σ_{n=2}^4 q_n Tr(H Γ_n) / binomial(n+1,3).

To verify this identity sum the triple rewards over all three-element subsets of the ideal occupied set before dividing by the number of available triples. Each term uses a product of three number operators, hence is a normally ordered three-body expectation. Expand the three annihilation factors into signal, ancillary and vacuum parts. Vacuum terms vanish, and two signal annihilations kill the input. The term with no signal is phase independent and averages to zero against w. Cross terms between zero and one signal vanish by fixed signal charge. The remaining terms have exactly one signal on each side, leaving a pair expectation with the same signed minors as for an input of exactly two background particles. By linearity in the pair matrix these coefficients give precisely H. For n=2 the denominator is one, providing a normalization check. This argument does not use Wick factorization.

## FP1221B · PROVED · Sharp Gaussian ceiling without matching

Write a=(2+√2)/10, b=(4+√2)/40 and g=(a+b)/2 as in PL1220A. The spectrum of H is a,b,b,b,b,0. For the cyclic top ray Φ let F=⟨Φ,Γ₂Φ⟩. Then

    Tr(H Γ₂) ≤ b p₂ + (a−b)F ≤ g p₂ + (a−b)√(p₀ p₄).

For the last inequality GW1 applies because Φ has one-body matrix I/2. Explicitly contraction with any first basis vector gives an orthogonal partner of norm 1/√2, and occupation of that partner is exhausted by this pair. The residual wedge lies in the orthogonal two-plane with norm 1/√2. A passive basis change therefore carries Φ to the equal two-determinant vector of GW1. This uses the full input Gaussian mixture before projecting on charge. Conditioning a paired Gaussian on two particles need not preserve Gaussianity.

Every pure three-particle state on four modes is a determinant: its Hodge dual is a single orbital and the state fills the orthogonal three-plane. Thus Γ₃≤p₃ I with trace 3p₃ by mixing rank-three pair projections. At n=4, Γ₄=p₄ I. Positivity of H permits replacing all survival factors by one. Therefore

    E R ≤ g p₂ + (a−b)√(p₀ p₄) + (a+2b)p₃/4 + (a+4b)p₄/10
        ≤ g.

Indeed √(p₀ p₄)≤(p₀+p₄)/2, (a+2b)/4<g and (a−b)/2+(a+4b)/10<g since a<6b. The unused p₁ has nonnegative mass. Equality is possible using the complementary pair of PL1220A with perfect survival. Thus the sharp ceiling over this enlarged source and deletion class is unchanged. The witness excludes convex Gaussian preparations under trusted transformations; arbitrary classical sampling with access to the probe is outside the null.

## FP1221C · PROVED · Statistical price without an efficiency estimate

Use the finite gate of PL1220B with ΩT₀=200π. The same coupling error 1/2000 in mean applies to R for all charges: the ten independent capture errors each have probability at most 1/40000 after commuting the identical channels through the unitary, and the reward range is two. For an ideal coherent background Φ with predictable mean triple survival at least 3/4 along every history, the average conditional mean is at least (3/4)(341/1000)−1/2000=0.25525. The Gaussian conditional mean is below 0.2395 without any survival floor. With 100000 launches reject at average R above 0.2474. The smaller margin is 0.00785. PL1220B's conditional exponential argument gives each error at most exp(−100000·0.00785²/2)<1/20. Independent common transmission 91/100 suffices for the power assumption since (91/100)³>3/4. The test itself takes no efficiency, particle-number distribution or one-body estimates as input.

For a more tolerant variant require predictable mean target survival at least 4/5. Allow an additional conditional total variation error 1/250 in the complete probe and record law under either hypothesis. The null mean is then below 0.2475 and target mean above 0.26429 (using 0.341 as a lower bound gives 0.2643). Threshold 0.256 retains margins at least 0.008 and the same error guarantee. These are model power statements. No experimental calibration of the error allowance is claimed.

## FP1221D · NO-GO · Conditional score spoof

In the basis giving Φ=(12+34)/√2 prepare the product

    (1+a₁* a₂*)(1+a₃* a₄*) |vac⟩ / 2.

This is pure Gaussian: on each disjoint pair the normalized state is annihilated by (a_i−a_j*)/√2 and (a_j+a_i*)/√2, canonical Bogoliubov modes. Its charge probabilities are 1/4,1/2,1/4 at 0,2,4 respectively. With perfect counting a retained triple projects exactly onto the cyclic target on the background side. The conditional score is a, exceeding g, whereas the unconditional score is a/2. Even the subtracted statistic of PL1220B would have mean (a−0.29)/2>0.0085 here, outside that phase's fixed-charge hypotheses. The raw statistic is essential to the present guarantee.

## OPEN

The source relaxation covers the four background modes only. Additional occupied inputs, source-probe correlations, uncertain label privacy, phase and network miscalibration beyond the stated error model, and arbitrary detector architectures remain open. No device-independent or experimental claim follows.
