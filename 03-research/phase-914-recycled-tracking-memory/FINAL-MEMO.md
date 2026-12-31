# CLOSED · Recycled memory with paid phase tracking

## Record check

[913](../phase-913-minimax-drift-tracking/FINAL-MEMO.md) MDCV3 allocates linear block span. [872](../phase-872-stationary-ladder/FINAL-MEMO.md) SCRL1–2 stabilize populations. Here bound pilot correlations and the final angle jointly, without assuming independent phase errors. [Search](bibliography/), [check](checks/span.py), [receipt](experiments/span.txt). Numerical margins selected after design.

## RMTK1 · PROVED · Span brackets

Keep MDCV1 with a persistent quantum memory restricted to P consecutive integer charges at every classical history (arbitrary degeneracies). Transient instruments and classical records are not counted. For small σ, N≥2 ceil(σ^(−4/5)), the same Θ(σ^(2/5)) minimax deficit is attainable with P=ceil(σ^(−3/10)). It requires P=Ω(σ^(−1/5)). The exponent gap is open.

Indeed the trace norm of the first memory mode conditional on any history is at most cos(π/(P+1)). Factor each adjacent block through the square root of the state and use Schatten Cauchy–Schwarz to bound its trace norm by the geometric mean of the populations. Sum and apply the sine path eigenvalue. The invariant data score bound of MDCV2 thus gives deficit at least 0.532(1−cos(π/(P+1))) even with adaptive pilots. This proves necessity. The remainder proves sufficiency.

## RMTK2 · PROVED · Recycle a weighted harmonic

Use blocks of B attempts starting with n known zero phases, then independent Haar data. Initialize the memory diagonal q_l proportional to sin⁴(π(l+1)/(P+1)), l=0,...,P−1. No charge coherence is supplied. At each available attempt use the Fourier sum instrument of [909](../phase-909-shared-drifting-burst-clock/FINAL-MEMO.md) followed by SCRL1 recovery with r the current normalized received energy populations on 0,...,11. Assume this population law known for the disclosed endpoint. For intermediate charge l and discarded charge k the shift coefficient is √(r_k q_(l−k)/(q*r)_l). Ignore zero denominators on inaccessible sectors. On misses do nothing. The averaged diagonal returns to q exactly, even conditional on any exogenous drift path. Report values affect only classical corrections.

For a pilot j write Z_j=exp(iα_j) on arrival and zero on erasure. Condition throughout on the path. Let Φ_i be cumulative drift within the block and m_j the mean amplitude including availability as in PPTC1, with m=0.533≤m_j≤0.54 by the VPR2 arithmetic without clock attenuation. Just before a later attempt i define Y=exp(iφ) by a hypothetical canonical angle read on the conditional memory, with density sum τ_ab exp(i(a−b)φ) relative to Haar. This angle is for analysis only. The actual data report has conditional first moment relative to its input phase equal to m_i times the conditional mean of Y.

The following two estimates hold for every j<k≤n and j≤n<i:

    |E[Z_j conjugate(Z_k)]| ≤ m_j m_k,
    |E[Z_j conjugate(Y)] − m_j exp(i(Φ_i−Φ_j))| ≤ B Δ,
    Δ = (16/3)(P+11) 11² π⁴/(P+1)^5.

To see this weight the memory by Z_j and average histories. At j the premeasurement memory averaged over earlier reports is diagonal. Fourier integration selects the incoming raising entries, all nonnegative in the unswapped encoder. Thus the weighted memory immediately before recovery has just its raising diagonal with sum m_j, including the availability factor. Later unweighted measurements translate that diagonal by mixtures of energy increments and preserve its sum. Drift rotates it by a common phase. Recovery multiplies each entry by the affinity of the two adjacent shift laws before redistributing it, so dephased magnitudes remain nonnegative and the sum cannot increase. Testing by the conjugated report at k multiplies this sum by m_k, proving the first estimate.

For the second estimate each intermediate weighted entry is bounded by √(p_l p_(l+1)) with p=q*r. This follows by positivity in each record, |Z_j|≤1 and Cauchy–Schwarz after averaging, conditioning on present availability. Hence each recovery loses at most F(q*r)−F(q) by the SCRL1 affinity sum, where F denotes adjacent square-root overlap. SCRL2 bounds this by Δ. There are at most B recoveries. Testing by the conjugate virtual angle gives the second estimate. No physical angle measurement on the stored reference is required.

## RMTK3 · PROVED · Directional risk

Let Z be the pilot mean, μ the arithmetic mean of the m_j, and define d_j=Φ_i−Φ_j with weighted mean d=sum m_j d_j/(nμ) and weighted variance W. Use the classical correction arg Z on data, with independent uniform fallback at zero. Define U=Z conjugate(Y) exp(−id)/μ and e=arg U with the same fallback. Let

    V=(0.72−m²)/(n m²),   b=BΔ/m.

The first estimate above and E|Z_j|²≤0.72 give E|U|²≤1+V. The second and |exp(ix)−1−ix|≤x²/2 give |EU−1|≤W/2+b because the linear phase deviations cancel. Thus E|U−1|²≤V+W+2b. The direction inequality 1−cos e≤2|U−1|² and |sin e−Im U|≤|U−1|² imply

    E(1−cos e) ≤ 2V+2W+4b,    |E sin e| ≤ V+1.5W+3b.

The actual directional deficit is E[1−cos(e+d)]. Expand the cosine, use |sin d|≤min(1,|d|) and average over paths. Since E W≤(nσ)² by comparison with the first pilot phase and ‖d‖₂≤iσ by the triangle inequality, this gives

    D_i ≤ 2V + 3.5(nσ)² + 7b + V iσ + (iσ)²/2.

For blocks of length L to 2L as in MDCV3 take n=ceil(σ^(−2/5)), L=ceil(σ^(−4/5)). The pilot fraction, 1/n, BΔ and (Bσ)² are all O(σ^(2/5)) at the stated sufficient span. This proves RMTK1.

## RMTK4 · PROVED · Finite example

At 100000 attempts take 50 blocks of 2000, n=80, P=1000 and σ=0.00015. Averaging the preceding bound over i=81,...,2000 gives score at least (1920/2000)(m−0.54 mean D_i)>0.481012 by [rational replay](experiments/span.txt). This spends 4000 pilots rather than the 1120 of MDCV4. The reduction is in persistent quantum levels, not total resources. The memory starts in a known incoherent mixture, allowed by MDCV1, and the recovery requires charge-resolved control and calibrated endpoint populations.

## OPEN

Close the memory exponent gap or construct a more efficient tracking instrument. Test population mismatch, reset work and finite controls. The certificate concerns expectation, not independent errors, experimental feasibility or priority. All gates OPEN.
