# Controlling thermal concentration by free translations

## Record check
[Design](DESIGN.md), [screen](bibliography/), [harmonic loading](../phase-3031-harmonic-loading/LAW.md), [reciprocal energy](../phase-3030-floating-network/LAW.md), [risk](../phase-3028-screened-field/LAW.md). Reopen 3031-7 by evolving the reciprocal network and bounding the integrated overlap directly. Heights and the periodic majorant were selected after design.

## CM3032A · CONDITIONAL · Geometry and dynamics
Keep 3031 with the six full ring coordinates running from one grounded x wall to the other across width L=2ℓ, ℓ in [153,157] micrometers. Take the same height h on each line, pitch at least 2h, dielectric ε≥.1 fF per micrometer. Use straight sampling and the ideal periodic kinetic seam. The grounded values at the seam are both zero, but derivatives need not match. The kinetic coefficient B is at most .58·10⁻⁶ eV micrometer². Use time t in inverse eV, deadline T=10 ps/ℏ. Use 3030A's full common energy U and branch interaction W(t), including time-dependent source participation with nonnegative entries summing to at most one. Initial states are the free grand canonical products, stationary for the free motion. No thermal stationarity after switching is required.

## CM3032B · PROVED · Periodic majorant and force
For any such source a, let V=u bᵀC⁻¹a be its energy potential in the slab, u the electron charging coefficient of 3030. By 3031B and the network row sum, its nonnegative top data G at z=2h have horizontal integral ≤A=2hu/ε. Repeat G periodically in x and extend it by zero in y. Its harmonic extension from the top with zero bottom, periodic x and unbounded y, gives a nonnegative majorant F at mid-height by comparison on the original box. Positivity follows by the maximum principle, for instance by approximation with smooth compact transverse data and decay at infinity. The integral of F over x obeys the same mid-strip formula of 3031C since the periodic derivative terms cancel. Thus Σ_j ∫ F(x,y_j) dx ≤ u M/(2ε), where M is the pitch sum of 3031C.

For a longitudinal frequency k=2πm/L, the transverse Fourier multiplier at the midpoint is 1/[2 cosh(h√(k²+p²))], by solving the scalar vertical Dirichlet equation (including the zero limit). With x coefficients normalized by 1/L, the transform of the data is bounded by A/L. Since √(k²+p²)≥(|k|+|p|)/√2, integration in p gives

    |F̂_k(y)| ≤ (A/L) √2/(πh) exp(−h|k|/√2).

For either frequency step b=2π/L or π/L, the sum of m b exp(−h m b/√2) over positive integers is at most 2/(b h²), by the geometric derivative and sinh x≥x. Hence

    Σ_k |k| |F̂_k(y)| ≤ D/h³,    D=4√2 u/(π² ε).

The actual V has |∂_x V|≤2D/h³. Indeed expand in Dirichlet sines k=mπ/L. Each top coefficient has transverse L¹ norm ≤2A/L. The transverse strip equation is (Δ_yz−k²)v=0 with grounded sides. Its signed solution is bounded in modulus by the infinite strip solution for the absolute coefficient extended by zero, by the maximum principle applied to both signs. The same multiplier estimate and positive-frequency sum give the stated factor two. The absolutely converging derivative series bounds the periodic Lipschitz constant even across the seam. These arguments can first be made for smooth data and then passed to the midpoint by the exponential frequency bounds.

## CM3032C · PROVED · Many-particle translation estimate
Work at total number N, keeping the occupation of each ring fixed. On labeled coordinates, the potential is a symmetric multiplier. Its Lipschitz constant in any single coordinate is at most

    J_N=2(N+1)D/h³.

Indeed U is half the sum over ordered pairs of u b(x_i)ᵀC⁻¹b(x_j). Holding the second argument fixed makes it an admissible source by 3031A. The two derivatives, including self terms, cancel the half factor by symmetry. The additional rail field costs one more source. This argument includes Coulomb feedback within the stated circuit model.

For a fixed terminal time t and target multiplier exp(ikx_i), free backward transport through duration r gives a phase times exp(ikx_i) and a translation by 2Bkr, as follows on the periodic momentum basis. Its commutator with the actual potential has norm ≤2B|k|r J_N by the previous Lipschitz estimate. The bounded interaction-picture Duhamel identity comparing actual and free Heisenberg transport therefore gives a difference in norm ≤B|k|t² J_N. This argument takes place on the labeled tensor space before restricting the summed observable to fermions. It does not require differentiating wave functions at the seam.

## CM3032D · PROVED · Dynamic overlap
Freeze the target F associated with a(t) at the terminal time of each comparison. Sum the preceding estimate over its frequencies and all particles. Each branch expectation of W(t) is bounded above by that of the positive majorant and hence by

    (.541/153) u M/(2ε) + 2B t² (μ²+2μ) D²/h⁶,

where μ=6.492 bounds mean N. The free term uses uniform initial density, and E[N(N+1)]≤μ²+2μ follows from independent initial natural occupations. The finite second moment permits averaging the sector bounds. No derivative of the terminal test in t is used.

After removing scalar rail phases, the absolute derivative of branch overlap is bounded by the geometric mean of these two W expectations by positive-form Cauchy, since the common generator cancels. Integration gives a lower bound on the downstream coherence

    s ≥ 1 − T(.541/153)u M/(2ε) − 2B T³ (μ²+2μ)D²/(3h⁶).

This controls the observable even if pointwise density grows. It does not give a uniform pointwise density bound.

## CM3032E · NUMERICAL · Enclosures
Use the 3031E pitch bound for 2h and the 3028D oracle risk formula at 27500 targets and 22500 reference pairs against 100000 known-channel direct targets. The [exact replay](checks/control.py) and [output](experiments/control.txt) give:

| Minimum h in micrometers | Dynamic loss below | Coherence above | Oracle risk / joint risk below |
|---|---|---|---|
| 3 | .086848 | .832651 | .828044 |
| 4 | .015458 | .904042 | .702429 |
| 5 | .004052 | .915447 | .685036 |

The common static loss is below .080501. All larger heights in each row are covered by monotonicity at fixed minimum pitch ratio.

## CM3032F · NO-GO · Scope
Under A for h≥3 micrometers a passive segmented array cannot beat the stated oracle even with an arbitrary downstream receiver. This removes the conditional density assumption in 3031 for this subclass. Neither equal target counts nor unknown-channel direct calibration is covered. The argument permits arbitrary finite subdivision but excludes extra rail-dependent interactions.

## CM3032G · OPEN · Small gaps
The sixth inverse power comes from independently maximizing force and the derivative sum. It deteriorates at submicrometer heights. Test a spatially localized propagation estimate that charges only the occupied fraction exposed to the largest gradients. The periodic kinetic seam and quasi-static circuit still require physical validation.
