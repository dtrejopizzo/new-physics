# CLOSED · An eight-segment storage echo

## Record check

[Offset obstruction](../phase-192-colored-storage/FINAL-MEMO.md), [exchange](../phase-179-flat-slater/FINAL-MEMO.md), [thermal interface](../phase-173-touching-windows/FINAL-MEMO.md), [comparator](../phase-138-finite-memory-gap/FINAL-MEMO.md), [sources](bibliography/). Route 192-1 reopens by controlling the storage Hamiltonian rather than estimating a static phase. Priority OPEN.

## SRE1 · PROVED · Bounded smooth symmetrization

On the four first-packet storage levels during the second capture of duration Δ take the one-body Hamiltonian in angular units to be a designed Hermitian matrix plus an external diagonal detuning. After subtracting a scalar function suppose the latter is D(t) with norm ≤A and Lipschitz constant B in operator norm. Scalar phases drop out on fixed charge. Allow different trajectories on different pairs, fixed independently of all private choices. Assume number-conserving second quantization and isolated storage.

Let S cyclically shift the four rails. Take a Hermitian logarithm G with exp(−iG)=exp(iπ/4)S and norm 3π/4 by choosing principal eigenangles. It commutes with S. Split Δ into R cycles of length ℓ=Δ/R. In each cycle use four forward pulses of duration w=ℓ/8 then their negative time reverse. Each forward control is G times 2 sin²(πt/w)/w in local pulse time. Both value and derivative vanish at joins. The ideal trajectory U retraces exactly and returns to identity. Control norm is at most 3π/(2w), derivative at most 3π²/(2w²). This assumes programmable complex hopping over the full four-rail matrix.

Freeze D at the cycle midpoint, writing D₀. In the interaction picture V(t)=U(t)* D₀ U(t) is symmetric under time reversal. At corresponding times in the four forward segments the trajectory equals a common partial pulse times successive powers of exp(−iG). The partial pulse commutes with S, so summing V at these times gives tr(D₀) I. The reverse half repeats the sum. Thus the integral over the cycle is ℓ tr(D₀) I/4. The ordered second integral is half the square of the first integral because reflecting and reversing the time variables interchanges product order.

For a traceless frozen residual of norm ≤A the first two Dyson terms therefore vanish. More generally remove the frozen trace scalar before expansion, using the bound A on the **trace-centered** detuning throughout this memo. This is an explicit convention for the scalar subtraction above. Iterating the integral equation three times leaves an ordered integral bounded by (Aℓ)^3/6 because the final propagator is unitary. Duhamel comparison to the varying centered D costs at most Bℓ²/4 by integrating distance to the midpoint. Telescoping the cycles gives one-body distance from identity up to phase at most

    e=(AΔ)^3/(6R²)+BΔ²/(4R).

No instantaneous switching approximation is used.

## SRE2 · PROVED · From unitary error to exchange gain

After stripping the scalar the two-particle exterior square W has distance at most 2e from identity by telescoping tensor factors. Let a_x be its diagonal amplitudes. Then Re a_x≥1−2e² by squared vector distance, and |Im a_x|≤2e. For e≤1/2 this gives Re(a_{x'} conjugate(a_x))≥1−8e². These are precisely the real FSL2 transfer terms. The output may redistribute populations, so a purely diagonal storage calculation would be insufficient.

The uncontrolled design can lose all unmasked exchange contrast. Take constant integrated phases (0,0,π/3,−π/3) in rail order. The three signed sums are 0 and ±2π/3, averaging to zero as complex exponentials. The example lies inside the bound below and only rules out that unmasked statistic without control.

## SRE3 · CONDITIONAL · No pilot schedule

Use the TWC2 stream with Δ=8192/Ω, B_thermal=25 and contiguous packets. Take R=6, AΔ≤2 and BΔ²≤1/5. Thus e≤49/1080. Storage control norm is below 0.028 Ω and its derivative below 0.00051 Ω² by the [check](checks/echo.py), using π<22/7. These are separate from capture controls. Use 50000 all-data pairs, one preparation from each unknown disk source with fair order and corrected random quadrature as in CNO3. No pilot substitutions. Maintain the common independent per-pair twirl. Select the first 47500 total-charge-four successes or return zero on shortage.

In the vacuum comparison the success count is binomial with q=(199/200)^8. Markov applied to (4/5) raised to that count gives shortage below one millionth. Conditional on flags and external path the retained vectors are independent with means C_i h and second moments 24 by FSL2. The mean gain belongs to [1−2u,1] for u=4e². Divide their average by 1−u and project onto the disk. Variance and squared bias give risk at most

    [24/47500 + u²]/(1−u)² + 2 × 10^(−6),

including shortage and TWC2 thermal transfer. The [receipt](experiments/echo.txt) bounds this by 585 millionths. The FMG1 comparator may simulate local storage operations and swapping input order preserves separability. Its worst risk exceeds 869 millionths on the same thermal interface including the zero-detuning submodel. Thus the ratio of minimax risks is at most 585/869, a relative reduction exceeding 32 percent against that specified class. This is not a percentage-point change in single-shot accuracy. The target is the relative disk overlap, not the full electronic state.

No hardware feasibility, unrestricted marginal benchmark, source cost certification or priority is implied. In particular the drive requires all-to-all hopping and drift during capture is excluded. Next test a sparse hopping graph.
