# CLOSED · Phase calibration at fixed attempted count
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1427](../phase-1427-band-clock/FINAL-MEMO.md) with a calibrated reference source. The separation concerns a continuous disk and a common unknown |δ|≤d=0.13 radians.

## PR1428A · CONDITIONAL · Reference experiment
Use the first 49 consecutive 2000-slot signal blocks of [1413](../phase-1413-common-attenuation/FINAL-MEMO.md) at r=−0.90, unchanged divisors, averaging over 49. In the ideal port model the bound on summed risk for Rδθ increases by at most a factor 50/49 relative to the certificate. Indeed the per-block bias envelope is unchanged. The X covariance estimate in CT1409B sums absolute geometric tails per block independently of block count, giving BP1410B variance F/49. JD1411A's negative signal terms still sum nonpositively on the shorter even-length train (pair successive alternating lags within blocks and use the nonpositive geometric square factor between blocks), and the absolute drift sum still uses the infinite geometric envelope. Thus JD1411B noise and mixing divide by 49. Multiplying the old bounds including squared biases by 50/49 is conservative. Project the vector report Z onto the radius 0.1 disk. Its root mean square error is <0.01172.

In the final 2000 slots switch to independent single electrons in (a+exp(iδ)b)/√2 in one-particle notation, c empty, using the same band construction on the whole train. Assume a trusted pilot source bypassing Gibbs addition but experiencing exactly the same unknown azimuth, calibrated Y basis and independent one percent bit flips. Switching fits the existing pauses by assumption. These are extra source capabilities. The spectator attenuation leaves these ideal pilot states unchanged. The signal word is stationary up to the switch. The ideal port state factors across the switch. Both blocks together consume 100000 attempts and at most the previous 1000 pause durations.

## PR1428B · PROVED · Rotation correction
Identify vectors with complex numbers. Divide each signed Y report by v=0.98 to obtain independent X_i of mean s=sin δ and variance τ²≤1/v². For n=2000 use

    H = 1 − U/2 − i mean(X),    U = mean over i<j of X_i X_j.

Then E H differs from exp(−iδ) by (1−cos δ)²/2 ≤ d⁴/8. Expanding X_i=s+ξ_i gives U−s²=2s mean(ξ)+mean over pairs of ξ_i ξ_j. Distinct centered monomials are orthogonal by independence. Consequently

    E|H−E H|² = (1+s²)τ²/n + τ⁴/[2n(n−1)].

Conditioning on Z removes the centered multiplier cross term. Minkowski for the deterministic multiplier bias and |Z|≤0.1 give risk for HZ at most

    (0.01172+d⁴/80)² + 0.01 [(1+d²)/(nv²)+1/(2n(n−1)v⁴)].

## PR1428C · CONDITIONAL · Fixed capture comparison
Clip again before applying BC1427A to all 300000 columns. This avoids assuming independence after finite capture. Add at most 0.04 times 10^−8. [Check](experiments/local.txt) gives risk <0.000143 versus >0.000160365 for separable controls using up to 101000 signal slots even with δ known. At fixed δ pilots add only parameter-independent product factors in the ideal model, which contract separable effects to separable effects. The same transfer applies with a terminal pilot block. Reduction exceeds 10 percent. This improves the sufficient certificate by exploiting centering, without ranking the actual two clock risks.

No claim for source mismatch, temporal wandering, extra field ports or physical coupling speed. Next test pilots generated through the same interacting addition channel, removing the trusted bypass. All gates OPEN.
