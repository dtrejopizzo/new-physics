# CLOSED · Moving-edge spill and the distinct cost of driving a sea

## Record check

[698-1](../phase-698-causal-phase-line/FINAL-MEMO.md) permits sharper transient bounds and occupied modes. [Search](bibliography/README.md). The sea comparison and off-diagonal score improvement were added after design. Floors selected after evaluating the bounds. [Rational check](checks/moving.py), [receipt](experiments/moving.txt). No novelty verdict.

## MSP1 · PROVED · A weighted moving-edge bound

Keep all notation, domains, pulse, tolerances and isolated one-electron assumptions of CPL1–3. Frequencies are in units 1/L. Write D₁=.801 for the bound on the first two voltage derivatives, Y=1.1 for the voltage bound by CPL1 and |y−r|≤.000032. Let K(t)=k(t/d)/d and λ(s)=|y(s)|15/(8d). Its integral is ≤J from CPL3. All pointwise derivative statements are essential bounds. Define

    ||h||_* = ess sup_t (∫ λ(s)|h_s(t)|² ds)^(1/2).

For m_s=exp(−iφ_s) and unit input f supported at frequencies ≥b,

    (∫ λ(s)||Q m_s f||² ds)^(1/2) ≤ ||m_s'''||_* / b³.

Indeed lift f to the field of products m_s f with output Hilbert space L²(λ ds;L²(dt)). A multiplication field has operator norm at most its star norm by Tonelli. Use the output negative frequency generator acting fibrewise and the input generator restricted to ≥b. Iterate the semigroup integration of CPL2 three times: the successive differences are multiplication by i times the t derivative with the same projections. The product rule on H¹ applies at each step since the first three weak derivatives below are uniformly bounded. Both spectral semigroups have the same decay bounds as for a single output. The factor b^(-3) follows without any derivative of the input.

Write Z_s(t)=1_{t≤s}y(t), so φ_s=K*Z_s. Distributional differentiation gives

    φ_s′ = K*(1_{t≤s}y′) − y(s)K(t−s),
    φ_s″ = K*(1_{t≤s}y″) − y′(s)K(t−s) − y(s)K′(t−s),
    φ_s''' = K′*(1_{t≤s}y″) − y′(s)K′(t−s) − y(s)K″(t−s).

K and K′ vanish at both edges so K″ is a bounded function. A rectangular kernel fails this step. For j=0,1,2 the translated kernel derivative has star norm at most T_j=sqrt((15Y/8)∫₀¹ |k^(j)|²)/d^(j+1) by bounding λ and integrating the moving support. The three integrals are 10/7,120/7,720 by polynomial expansion. Thus the successive derivative star norms are bounded by

    A = D₁ sqrt(J)+Y T₀,
    B = D₁ sqrt(J)+D₁ T₀+Y T₁,
    C = D₁ (15/4d) sqrt(J)+D₁ T₁+Y T₂,

where 15/4d denotes 15/(4d). Also |φ_s′|≤P₁=D₁+15Y/(8d). Differentiating the exponential gives orthogonal real and imaginary parts after division by m_s, namely −3φ_s′φ_s″ and (φ_s′)³−φ_s'''. Hence the required star norm is at most sqrt((C+P₁² A)²+9P₁² B²).

The positive-sector forcing integral in CPL3 is bounded by sqrt(J) times the weighted spill by Cauchy–Schwarz. At final time the moving boundary terms disappear, so the final spill adds at most [15D₁/(4d)+3D₁²+D₁³]/b³. Summing gives a final driven-arm vector discrepancy strictly below 110161/b³. The checker uses the smallest allowed d and rounds every auxiliary square root upward to a multiple of .001. No hardware parameter was relaxed.

## MSP2 · CONDITIONAL · Repricing the same statistical target

The sign expectation on a bin is the cross term Re ∫_bin conjugate(reference) × driven × phase, since each arm enters with amplitude 1/sqrt(2). For any unit real direction of the update multiply the integrand by the projected bin vector, of magnitude ≤5/4. The bins are disjoint. Cauchy–Schwarz with the unit reference packet gives a score change at most 5/4 times driven-arm discrepancy before signed weighting. This improves the general observable bound in CPL4 because the balanced sign difference has no diagonal contribution. The second moment bound is unchanged. The recursion of FRS2 therefore uses effective error .000048 plus the discrepancy.

| Sufficient b | Vector error ceiling in ppm | Normalized joint mean square error ceiling |
|---|---|---|
| 550 | 663 | .012012 |
| 1500 | 33 | .010552 |
| 2000 | 14 | .010539 |

At 550 the normalized root error is below .11 with 50000 signal and 50000 reference emissions. At 2000 even the earlier 14 ppm vector target holds. This disproves necessity of the earlier 120000 floor for these guarantees. No minimum is established. The floor concerns the entire driven input band after translation. The capture, independent reference, timing and contrast assumptions of 698 remain.

## MSP3 · PROVED · A high carrier does not silence the sea

Separately let a full-line chiral zero-temperature sea fill all negative frequencies with covariance Q. Apply the full multiplication m=exp(−iφ) from CPL1 to this rail, without the positive-sector Hamiltonian compression. Frequencies here are relative to the Fermi level. The expected number of electrons promoted above it is ||P m Q||²_HS by summing occupations over an orthonormal positive basis. Write h=m−1, which lies in H¹ and is integrable by the pulse and exponential tails. In frequency variables the kernel is the unitary Fourier transform of h at the frequency difference divided by sqrt(2π). Integrating pairs across the cut gives

    N_e = (1/2π) ∫_{ν>0} ν |hat h(ν)|² dν.

The opposite crossing counts holes. Their difference vanishes since ⟨h,i h′⟩=0: the constant term integrates a total derivative and the m term integrates φ′ with zero net phase. By Plancherel on time differences,

    N_e = (1/8π²) ∬ |m(t)−m(u)|²/(t−u)² dt du.

Indeed the displacement integral of |exp(iνx)−1|²/x² equals 2π|ν| by applying Plancherel to the indicator of an interval of length |ν|. This also proves finiteness.

On an extreme slope command |B|=.5 take opposite cells [−1,−.5] and [.5,1]. The absolute phase difference is between .5−.000096 and 1+.000096 by CPL1, so the chord exceeds .49 by the sine lower bound. Both orders have combined area .5 and squared distance ≤4. Thus N_e>.49²/(64π²)>.00037 per such pulse. This bound is independent of the injected carrier. It is a mean excitation count, not a sign error probability or proof that the recorded observable sees those pairs. A positive-only Hamiltonian and a driven filled full line are different models.

## OPEN

Determine the actual scored counting law in the filled model, including exchange and unresolved background events. Test whether the common sea contribution cancels in the mean while increasing variance. The isolated risk bound cannot be assigned to that experiment without a new derivation.
