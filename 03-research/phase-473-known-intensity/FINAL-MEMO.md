# CLOSED · Known intensity and hidden signs

## Record check

[472-1](../phase-472-joint-monitor-budget/FINAL-MEMO.md) reopens with exact intensity metadata. [Search](bibliography/). Priority OPEN. The cube construction, dimensions and scales were selected after design. This changes θ from 5 and grants very large finite slew.

## KIS1 · PROVED · Two codes on one known envelope

Use [HTC1](../phase-466-hidden-thermal-cost/FINAL-MEMO.md) with one writer and reader, b=1/10000, unit early window, fixed late design and θ=4M, M=16d, d=16384. Estimate J(g), the integral over positive frequencies x in cycles per window of |ĝ(x)|²/(1+exp(x/θ)). All waveforms are real. Divide each of d blocks into 16 equal cells and the full window into H=1000θ² equal microcells. Each cell contains an even number of microcells. On each microcell use a common trapezoid u of height one with linear ramps of fractional width 10⁻⁶ at both ends. Let a alternate ±1 on successive microcells.

Within each block choose 16 real cell heights c in the unit cube [−1,1]^16. Require both cu and acu extended by zero to satisfy the four real homogeneous late orthogonality equations of HTC1. At least eight entries can be saturated in absolute value. Indeed starting at zero whenever more than eight entries are free, move along a nonzero kernel direction supported on free entries until another face is hit. Normalize cu within each block to unit norm, using the same factor on acu. Both are Lipschitz because all jumps occur at zeros. Combine the d disjoint block functions with each row of a normalized Walsh matrix (tensor powers of the two by two normalized sum/difference transform). This gives d orthonormal low candidates and multiplying by a gives d orthonormal high candidates. Every candidate has the very same modulus and mass 1/d per block. Thus F, |β|, |h| and the entire terminal channel are common by HTC1. The observer can know the two lists and perform unlimited separate terminal calibration at this temperature.

For a low candidate remove u and renormalize to obtain a unit step function p on M cells. Since every cell has the same taper, g=pu/‖pu‖. Thus ‖p−g‖≤2√(2·10⁻⁶)<.003. The Fourier transform of p is sinc(πx/M) times a phase and a periodic sum of exponentials with coefficients the heights divided by M. Orthogonality gives integrated squared modulus of that sum one per period M. Hence mass outside ±4M is at most 2Σ_{k≥4}1/(πk)² ≤2/27 by integral comparison. Reality halves the central mass on the positive side. Its weight exceeds 1/4 since e<3 by the exponential series. Plancherel and the multiplier norm 1/2 give

    J(g) ≥ (1−2/27)/8 − .003.

For a high candidate pair adjacent microcells. The second is a negative translate of the first, so the Fourier magnitude is at most 2π|x|/H times half the L¹ norm, hence ≤4|x|/H. Splitting at 6θ gives

    J(ag) ≤ 6θ(24θ/H)² + 1/400

since exp(6)>400. The gap exceeds .08.

## KIS2 · NO-GO · Disclosing the intensity cannot ensure uniform accuracy

Use the full [JMB1–3](../phase-472-joint-monitor-budget/FINAL-MEMO.md) joint POVM protocol with one preselected mode per fresh trial and classical adaptation. For either list the average squared writer change in the purified null comparison is ≤8b/d by the two fixed thermal orthogonalities and Bessel. For an early test v of norm at most one, h is g times a common multiplier of norm ≤1/√(1−b), so the mean emitted contribution is ≤b/((1−b)d).

For clarity, put D(t)=1−b+bF(t). The early field defect kernel up to sign is b g(t)g(s)/D(t) for s<t, by multiplying the two couplings by the propagator √(D(s)/D(t)). At each s the adjoint defect on v has squared modulus b²|g(s)|² times the squared overlap of g with v restricted to t>s and divided pointwise by D(t). Both the prefactor and the test are common across the list. Bessel followed by integration therefore bounds the average by b²/((1−b)²d). No temporal disjointness between candidates was used.

The JMB3 stopped comparison now gives mixture TV at most

    (8/3)√(8Nδ),    δ = (8b + b/(1−b) + b²/(1−b)²)/d.

At N=100000 this is below .56 by the rational [check](checks/signs.py) and [receipt](experiments/signs.txt). Thresholding any estimate midway between the J bounds distinguishes the lists whenever error is at most .04. Equal-prior testing error is at least (1−TV)/2, so worst failure exceeds .22.

## OPEN

The microcell count exceeds 10¹⁵. This refutes a uniform guarantee over scales, without implying hardware feasibility or failure at θ=5. The unknown signs describe device calibration, not an unknown incident electron. Can a quantitative control cap exclude such codes and yield a constructive upper risk bound?
