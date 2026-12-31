# CLOSED · Paying for readout calibration within 100000 trials

## Record check

[724-1](../phase-724-adaptive-resonance-bound/FINAL-MEMO.md) relied on external displays. Routes on gain calibration and [111](../phase-111-weak-gain-calibration/FINAL-MEMO.md) concern related nuisance costs. [Search limits](bibliography/README.md). Allocation, shrinkage, offset and the sharper prior estimate were selected during analysis. An intermediate fourth-root bound of 0.22 on centered noise failed its arithmetic check. The final calculation expands the fourth moment of the entire numerator. [Exact check](checks/charged.py), [receipt](experiments/charged.txt). No priority or experimental claim.

## CRD1 · PROVED · A sharpened adaptive benchmark

Keep the ARB disk, physical caps, known transfer, deterministic classical filter memory with 20 idle units and two signal pulses. Replace the displays by unknown **constant** readout intercept d in [0,0.001] and slope η in [0.9,1] with d+η≤1. Trials have conditionally Bernoulli outcomes from fresh preparations. Both sides can spend trials on trusted empty and occupied bit standards with probabilities d and d+η, independent of z. These standards bypass capture and leave the filter idle. This is an additional physical capability. It does not certify the preparation of the standards themselves. All schedules use at most 100000 trials. No prior display is supplied.

The resonant lower bound fixes d=0.001 and η=0.9 and may give both to the receiver. Use ARB1's prior, axes and history-uniform row bounds. The two rounded rows B₁,B₂ differ by norm below 0.00589. Each actual row has error below 0.000001. With p the conditional click probability and r=||z||, replace its zero-coordinate baseline by the lower value b=0.0257. Expanding the reciprocal exactly gives for the selected actual row B

    1/p ≤ (1/b)[1 − 0.9 Bz/b + (0.00585 r)²/(b·0.0198)].

Here b−0.00585≥0.0198. The negative linear term can only increase to the larger of the two rounded negative projections plus 0.000001 before multiplication by 0.9. Under the isotropic prior the mean of that maximum without rounding error equals half the expected absolute difference. Since each unit coordinate has second moment 1/8, the expected negative projection including error is at most 0.00589/(2√8)+0.000001 < 0.0059/4. This pointwise envelope permits history-dependent choice even though the history depends on z. Calibration terms have zero phase score. Using E r²=1/4 and the same prior score argument yields

    K = 100000·0.81/(0.963 b) [1+(0.9·0.0059/4 + 0.00585²/(4·0.0198))/b],
    risk ≥ Σ_{h in {0.00292,0.00576}} 1/(12+K h²) > 0.0317.

## CRD2 · PROVED · In-budget shifted construction

Use detuning 10. Spend 12500 shots on the empty standard, 6500 on the occupied standard and 40500 on each unknown-input pulse in a fixed order. Denote sample proportions by E,F and the vector Y respectively. Put G=F−E. For G≤0 output zero. Otherwise estimate the reflected real disk coordinate z by projecting

    s A ((Y−E 1)/G − h) + u

onto the disk, then undo reflection. Here s=0.925, u=(0.034,0.059), h=(0.007257,0.009132), and A is the inverse of the rounded B₀ of ARB2. The offset partially cancels the linear dependence of the shot variance on the disk coordinate. No runtime fit is required.

Let δ=(G−η)/η and T be the raw error multiplied by G/η, defined by expansion even at zero. Write ξ for each sample proportion minus its expectation. The true occupation mean vector is h+B₀z+e with each |e_j|≤0.000002 by ARB2, including residuals. Then

    T = μ + X,   μ=(s−1)z+u+s A e,
    X = [s A ξ_Y − (s A 1 + v) ξ_E + v ξ_F]/η,
    v = u−z−s A h.

All individual centered trials are independent since the schedule and filter history are deterministic. The check uses ||A||_F<276, ||A 1||<175, ||A h||<1.5, ||v||<2.6 and ||s A e||<0.0008. In particular ||μ||≤0.145.

Let w_j be the squared column norms of A, n=40500, m=0.9, and define

    k=s²/(mn),    l=k Σ_j w_j B₀,j,
    C=k Σ_j w_j (0.001/m+h_j+0.000002)
      +0.001(s·175+2.6)²/(12500 m²)+0.1·2.6²/(6500 m²).

Since the squared-error contribution of each signal mean uses its Bernoulli variance divided by η², bounding variance by probability and η below by m gives E||X||²≤C+l·z. The standard variances per shot are at most 0.001 and 0.1 respectively. Thus E||T||² is bounded by

    R=C+(1−s)²+||u||²+||l−2(1−s)u||₁+2·0.0008·0.144+0.0008².

Here ||(s−1)z+u||≤0.144. The certificate gives R<0.029892.

### Random denominator

Write V=C+0.0103, using ||l||<0.0103. Each individual centered vector summand of X has norm at most D=0.016 by the three coefficient bounds in the check. The paired-index expansion in MIR3 gives E||X||⁴≤3V²+D²V. In E[X||X||²] only single-index terms survive, giving norm ≤DV. Expanding around μ therefore gives

    E||T||⁴ ≤ M⁴+6M²V+4MDV+3V²+D²V < 0.09²,    M=0.145.

Also Eδ²≤J=(0.001/12500+0.1/6500)/m²<0.0044² and Eδ⁴≤3J²+J/(6500m)² by the same expansion. For |δ|≤1/8, (1+δ)⁻²≤1+2.5|δ| by the secant on the negative half interval. Projection is contractive. Else squared loss is at most four. Cauchy–Schwarz and the fourth-moment tail bound give

    risk ≤ R + 2.5·0.0044·0.09 + 4·8⁴ [3J²+J/(6500m)²] < 0.0309.

This proves a strict separation with readout calibration included. It does not require individually attaining the much smaller display tolerances in ARB2. The comparison grants the resonant side arbitrary inference and adaptive allocation within the two-pulse menu, including the option to skip calibration.

## Next dependency

A drifting gain invalidates the independent sample decomposition. Test exchangeable scheduling or a different estimator against predictable drift, and price the reliability of occupied standards. Exact timing, known source and a fixed pair of waveforms remain assumptions. This is not a macroscopic advantage over all signal-plane receivers.
