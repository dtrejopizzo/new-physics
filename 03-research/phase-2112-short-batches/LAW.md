# Resettable collective readout under a pulse clock
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FS2109](../phase-2109-fixed-scores/LAW.md), [ER2110](../phase-2110-endpoint-risk/LAW.md), [FR2111](../phase-2111-fourier-registers/LAW.md). The variance, allocation, gain, timing model and cutoff were selected after exploration. The replay adapts the reviewed ER2110 block and moment routines. Independent priority remains open.

## SB2112A · CONDITIONAL · Finite schedule
In the ER2110 experiment spend 4000 preparations on direct pilots and 96000 on data. At capture .9 use 160 independent batches of 600 triples. At capture 1 use 250 batches of 384. Each batch starts with three fresh ten-qubit registers. Reuse the hardware after readout. Keep the same outer random frame and pilot gain for the whole run. With the noise and control assumptions below the projected RMS ceilings are .014402 and .013631 against adaptive one-copy lower bounds .014410 and .013640. These are sufficient coherent lengths, without a claim of optimality.

## SB2112B · PROVED · Batch correction
Use variance V=25/4 and the rational generator recipe of ER2110B at mesh 10^(−110), checked again for norm L=1.000001. Earlier angles now have standard deviation 1/5, including for the direct pilots. Use G=7.90−12 mean(U) at .9 and G=7.06−10 mean(U) at 1. Both have magnitude below 25. For B batches and n=96000, let f be any signed-permutation averaged intercept or slope at fixed earlier angles. In the square of its batch average replace the one-batch expectation by

    E(f²)/B + (B−1)(E f)²/B.

The first term keeps all same-batch angle correlations. The second follows from independent resets conditional on pilots and outer frame. In the replay this is applied separately for every pair of bath corners by polarization, before the frame average. The subtracted local square still divides by n. Add 3B(V+1/4)/n² to K for pointers with independent cumulative Gaussian position translations of variance at most 1/4 each. This is an upper bound at smaller variance. The conditional mean is unchanged. The remaining two-endpoint Bernstein calculation follows ER2110D with the changed pilot count.

## SB2112C · PROVED · Error control
Expand to total degree 34. ER2110E's Taylor RMS bound becomes

    L² (2L/5)^35 √(2^70 · 69!!)/35! < 10^(−15).

Here there are at most two earlier independent standard normals and the commutator multiplier per normal is 2L/5. For δ=10^(−110) the maximum entry error in a nested term increases by at most the recurrence E'≤(6L/5)E+2δ, starting below 2δ. Thus E<10^5 δ for 34 steps. Each trace contracts at most 20 entries with input error ≤10δ, so coefficient error is below 10^8 δ. All 630 monomials have RMS below 10^25 by the checked moment bound. Each scalar RMS error is below 2·10^(−15). Exact scalar RMS is ≤L², so each averaged product error is below 5·10^(−15), including independent-batch products by Cauchy. The three intercept and nine slope terms, local corrections, w and rounding of radius squared give K error below 10^(−13). Both K values are below 20 by these same term counts with squared radius below .004. The second gain moment is below 625 and its error below 2·10^(−12) by the formula in ER2110D. Substitution gives risk error below 10^(−8). All subsequent Bernstein arithmetic uses fractions.

## SB2112D · PROVED · Thirty persistent qubits
Use circumference 768 and modes −512 through 511 with amplitudes proportional to exp(−V p_k²), p_k=2πk/768. Keep the independent diffusion model of B. By FR2111C each balanced batch has conditional marginal mean of magnitude below 35 and sub-Gaussian variance proxy at most 600L²+V+1/4. The probability outside the cube of half-width (k−1/2)768 is at most 6 exp(−99 k²). The sum of noncentral tile norms is below 10^(−19) by summing 26k² times 3·10^(−21k). Normalizing the periodized state costs at most that amount plus the missing central probability. The omitted one-axis frequency weight is at most 6 exp(−200) by geometric summation with ratio ≤2/3. Hence the finite state is within 210·10^(−21) in norm of the central restriction per batch, by the Fourier intertwining of FR2111D–E.

Condition on pilots and frame. Tensor telescoping costs at most B times this norm since all restrictions have norm at most one. On the joint central cube the squared loss of the average is at most (25·2·384/384+.057)²<2600. Thus coherent wrapping and truncation add below 10^(−10) to the full raw risk. Read each register with the doubled moment observable as in FR2111E, with one reusable extra qubit. This preserves the quadratic raw risk including cross terms. Project only the final estimate. A total residual record variation ≤.00002 over the entire run, including resets, adds at most 4·.057²·.00002 after projection. Neither this allowance nor the 4000 pilots may be reused separately for each batch.

## SB2112E · NUMERICAL · Directed replay
[Program](checks/control.py), [output](experiments/control.txt). Columns are capture, number of batches, coherent arrivals per batch, radius endpoint, maximum Bernstein coefficient rounded up in billionths, full risk upper bound in billionths, RMS ceiling and one-copy threshold in millionths. Exploration at V=4 with 600 arrivals, .9 and gain 9.09−20 mean(U) gave an approximate edge coefficient .000208962 above target. The selected variance and gains supersede this unsuccessful screening choice. Both selected cases include pilot variability and all bath values. A higher upper bound alone does not disprove an estimator.

## SB2112F · CONDITIONAL · Response and coherence window
Assume a clocked source with spacing Δ within a batch, one triple at a time and no pipeline. Let τ be the duration of a complete site update including transfer and switching. Let t₀ and t₁ cover coherent initialization and final readout. For m arrivals, coherent duration is

    T_run = t₀ + (m−1)Δ + τ + t₁.

If coherent lifetime is T_c and independent position diffusion variance grows at rate d per second including idle time, set H=min(T_c,1/(4d)), omitting the second term at d=0. The sufficient schedule requires τ≤Δ and T_run≤H. Equivalently the within-batch frequency must satisfy

    (m−1)/(H−t₀−τ−t₁) ≤ f ≤ 1/τ,

with a positive denominator. Such a frequency exists exactly when t₀+mτ+t₁≤H for this schedule. At an illustrative 1 GHz and τ=1 ns the coherent spans excluding endpoints are 600 ns and 384 ns. This is arithmetic under a chosen clock. No device speed is inferred. If the source can pause between batches, reset time t_r adds (B−1)t_r to total data duration B T_run, with pilot time additional. For uninterrupted arrivals on one bank require t₁+t_r+t₀+τ≤Δ at each boundary. Otherwise a pause, extra banks or an explicit loss model is needed.

## SB2112G · CONDITIONAL · Smooth control realization
Assume switchable exact controlled score Hamiltonians with drift removed. Each register needs ten binary score rotations of absolute areas θ_j=2π·2^j/768 for j=0 through 9, including a negative sign bit. With an envelope bound Ω in radians per second and slew bound Λ in radians per second squared, a signed pulse of shape (2θ_j/t_j) sin²(πt/t_j) on [0,t_j] has the desired area and zero endpoint value and derivative. Its peak derivative is 2πθ_j/t_j². Thus take

    t_j=max(2θ_j/Ω, √(2πθ_j/Λ)),   τ=t_transfer+3 sum_j t_j.

Here t_transfer includes all site overhead. Substitution into F explicitly prices both bandwidth proxies. Even without slew constraints, serial bounded envelopes need at least 3·2π·1023/(768Ω) seconds of active pulse time by the area inequality for these generators. Slew is not strict Fourier support. No elementary decomposition of the controlled many-body Hamiltonians is assumed available in an existing device.

## SB2112H · OPEN · Physical dependency
The result reduces coherent duration by reset while retaining a small certified advantage. Actual charge-preserving synthesis, integrated control errors, idle noise during terminal measurement and reset fidelity remain unverified. Next resolve whether quadratic fermionic controls suffice for the required score rotations and quantify the interacting resource if they fail.
