# CLOSED · Phase tracking on the full ladder
## Record check
[Search](bibliography/). Reopen [1772 A–C](../phase-1772-selective-analyzer/FINAL-MEMO.md) with its exact Hamiltonian, domains, preparation, sorters and fault assumptions. Duration selected after bounding constants. Priority OPEN.

## CA1773A · PROVED · Compensation
Measure time in units 1/χ. Use the same interaction-picture D,G,B with χ scaled to one, d_n=√((n+1)/(j+1)), and phase φ(t). Write f=θ(1−cos(2πt/T))/T. For the Fourier blocks θ≤1 suffices. Eliminating the last entry of the uniform first row uses π/4, then atan √2. Each other row now has last modulus |exp(2πi/3)−exp(−2πi/3)|/√6=1/√2, so the final angle is π/4. The binary rotation is balanced. Taylor bounds give tan 1 ≥ (5/6)/(13/24)>√2.

On a ladder cut above all active edges by at least two levels let H=−i diag(DB), with entries
    h_n=d_{n−1}²/(n−1−j)−d_n²/(n−j)
omitting absent and resonant terms. Each fraction has modulus ≤2, so ‖H‖≤4. Evolve effectively by fG+f²H. Carry forward diagonal phases exp(−iΦ_n) initially one, with Φ'_n=h_n f² on each pulse. Set φ=target−Φ_{j+1}+Φ_j. Factoring the diagonal on the left then leaves exactly the desired rotation by conjugation. Final diagonal phases disappear under number readout. Active phases stabilize independently of cutoff. Since |φ'|≤8f², laboratory peak and slew bounds for β are
    2χθ/(T√(j+1)),   χ²θ[2π/T²+2(ω/χ+j+32θ²/T²)/T]/√(j+1).
These are finite slew controls without strict frequency support.

## CA1773B · PROVED · Uniform remainder
Let U be the effective pulse. Applying i∂t−fD to (I−ifB)U gives
    [f'B+f²C+fφ'∂φB−if³BH]U,   C=H+i(DB−BG).
Indeed the fast derivative of B is D−G. The last two terms cost ≤36f³ by the shift bounds of 1772. BG has zero diagonal. C has only two-step paths between n and n+2 with fast frequencies ±(2(n−j)+1). Form B1,C1 by dividing oscillatory entries of B,C by i times their signed fast frequency.

The bounds on B1, ∂φB1, DB1 are 3,3,12 by 1772 since extra denominators have modulus at least one. For C each directed path uses DB if its first step is off resonance and −BG otherwise. Its modulus is ≤3 since d_n d_{n+1}≤(n+2)/(j+1) and division is by the absolute nonzero detuning of one of edges n,n+1 (for edge n+1 use n+2≤j+1+|n+1−j|). Hence C1, ∂φC1 have bounds 6,12. The extra left step in DC1 has weight ≤√((n+3)/(j+1))≤2|2(n−j)+1| by separating n≤j and n>j. Four paths give 24.

Both the correction fB and primitive L=f'B1+f²C1 vanish at endpoints. In the residual Duhamel integral between backward exact evolution and U, integrate the fast derivative of L by parts. Its slow derivative costs at most 3|f''|+12f|f'|+8f²(3|f'|+12f²). The propagator derivatives cost f(12|f'|+24f²)+(f+4f²)(3|f'|+6f²). Including the direct terms gives the pulse norm error bound
    ∫(3|f''|+27f|f'|+66f³+36f²|f'|+120f⁴) ≤ 351/T²+717/T³.
The five unweighted integrals are bounded by 8π/T², 4/T², 5/(2T²), 16/(3T³), 35/(8T³) by monotonic half cycles and cosine averages. The Dyson domination in 1772 B is unchanged by unit phases, and effective evolutions stabilize on finite support. Thus the norm estimate passes to the infinite ladder.

## CA1773C · CONDITIONAL · Quadratic loss
Write Δ=12(351/T²+717/T³) by telescoping. For correct trits through n=11 use the weighted squared neighbor residuals of [1770 A](../phase-1770-orbital-parity/FINAL-MEMO.md). With ideal mixing record both final number and faulty port in the same dilation. Reporting the correct residue from number attains b_n, so both required equations hold there. Replacing the report by the faulty port changes each pointer or adjoint action on the input by ≤10·15·12·10⁻⁵ since output number ≤12. Extend this fixed sorter isometry to a unitary and pull the noisy pointer back to the input including ancilla. Changing the mixing now changes either conjugated operator by ≤10Δ from radius five. Neighbor target vectors in this representation are fixed. Thus the excess is ≤(.018+10Δ)² since the weights sum to one.

Charge all n≥12 at 4n+52, summing to 104/4096. Add .000832 for wrong trits and .0056 for whole-run faults as in 1772 C.

## CA1773D · NUMERICAL · Decision
[Rational replay](experiments/local.txt) gives ≤.331652 at T=600 versus .75 unassisted. At 400 the bound is inconclusive. Twelve pulses cost 7200/χ versus 3600000/χ previously, with 500 times the peak at equal angle and increased slew. This compares sufficient schedules, not minimum times. Sorters and latency remain extra. OPEN — test confinement mismatch and attainable rates before claiming physical gain. This known-preparation example alone cannot close pillar IV.
