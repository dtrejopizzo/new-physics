# CLOSED · Direct temporal certification with an explicit monitor budget

## Record check

[1004](../phase-1004-sampled-transfer-certificate/FINAL-MEMO.md) routes 1004-1 and 1004-2 reopen for direct command monitoring. Retain [1003](../phase-1003-physical-transfer-envelope/FINAL-MEMO.md) PTE1, timing, thermal feed and reset, [1002](../phase-1002-stationary-orientation/FINAL-MEMO.md) orientation and [1001](../phase-1001-blank-calibrated-coherence/FINAL-MEMO.md) science estimator. [Design](DESIGN.md), [search](bibliography/), [arithmetic](checks/monitor.py), [receipt](experiments/monitor.txt). Thresholds and allocation selected during analysis. No device data.

## TMB1 · PROVED · Conditional engineering specification

Use the four intended couplings c_j of PTE2 on the duration-12 window. In the monitor frame actual couplings are c_j+f_j. Assume fixed repeatable responses across calibration and use, with physical frame related by one unknown orthogonal matrix as in PTE2. No linear plant, frequency grid or impulse tail bound is needed. Assume each two-component residual has third weak derivative of L² norm ≤1/5 in the original time units and belongs to H³. Monitor the actual coupling before the known carrier, not just its command. Assume independent noise across records and coordinates, no monitor bias, no loading change after monitoring and fresh reset. These are substantial extra resources.

One monitor trial returns the coefficients of both components on the first three orthonormal Legendre functions of each of 128 equal time bins, plus independent centered Gaussian errors of standard deviation σ=0.0005 per coefficient. Subtract nominal coefficients. This is 768 scalar readings per trial. Call the orthogonal projection P. Taylor expansion at each left endpoint with integral remainder has L² error at most h³/6 times the local third derivative norm by convolution with t²/2 on [0,h], h=12/128. Projection minimizes error, so ‖(1−P)f_j‖≤h³/30. This approximation does not require periodic response.

Average n=5000 monitor trials for each command. Accept only if every squared residual mean norm divided by v=σ²/n is ≤768+200. Declare the monitor unsafe if any true norm is ≥0.00018. Uniformly on this unsafe set the probability of acceptance is below 1/20000. If all four norms are ≤0.00001 the rejection probability is below 1/5000. No guaranteed acceptance in between.

Proof. For d=768 the statistic X is a squared unit Gaussian vector norm with noncentrality λ=‖Pf_j‖²/v. Completing squares gives log E exp(t(X−d−λ)) = d[−log(1−2t)−2t]/2 + 2λt²/(1−2t). For 0<t<1/2 this is ≤(d+2λ)t²/(1−2t) by the log series. At −t for t>0 it is ≤(d+2λ)t² by log(1+2t)≥2t−2t². With B=d+2λ and x>0, Chernoff at t=√x/(√B+2√x) above and t=√(x/B) below gives deviations 2√(Bx)+2x and 2√(Bx), respectively, each with probability ≤exp(−x). Take x=10. An unsafe command has λ>630 by orthogonality, and λ−2√(10B) is increasing there and exceeds 200. One such command suffices. Near nominal λ≤2 and λ+2√(10B)+20<200. Union bound over four commands proves the result.

## TMB2 · PROVED · Total trial budget and interpretation

For a fixed safe plant, PTE1 bounds the capture probability error by 0.00018. Adding the PTE3 timing term at 0.012 gives 0.000288, below the inherited 0.0003 cell tolerance. Retain Θ≤0.0025 and common block efficiency ≥0.8. Use 200 four-trial orientation blocks as before, leaving N=79200 science and blank trials after 20000 monitor trials. The four commands use 15360000 scalar monitor readings, plus 800 orientation and 79200 science binary outcomes. The monitor coefficient precision and parallel recording capability are assumed. The trial count is not a comparison of equal instrument costs.

Here all waveform errors are charged directly to cell probabilities, so the ideal contrast ratio is exact. With τ=0.057, k≤0.36 and ε=0.0003 the BCC2 denominator rejection exponent N(0.064−τ−2kε)²/(2k²) exceeds 14. The centered contrast standard deviation is below 0.0038. Thus for safe fixed responses, conditional on monitor acceptance, the expected absolute error in θ is at most

    (0.0038+2ε)/τ + 2^(−14) + 2·2^(−11) < 0.079.

Fresh data make the bound independent of the acceptance record. Near nominal, returning zero on a monitor rejection adds at most 1/5000 to this upper bound. For unsafe responses this is an abstaining protocol: only the probability of issuing a certificate is bounded. It gives no posterior guarantee conditional on a rare false acceptance.

## TMB3 · PROVED · Necessary fixed allocation

Any monitor-only acceptance rule with the same two error guarantees and deterministic sample counts must spend at least 261 trials on each command. Hold the others nominal. In one command choose both quadratures of the real orthonormal sine and cosine system at harmonics 1 through 18 on duration 12, dimension m=72. Give each coefficient independent random sign and magnitude r/√m, r=0.00018. Each alternative has norm r and third derivative norm at most (2π·18/12)³r<1/5. No endpoint trace constraint was imposed on the residual.

Grant the monitor full access to these coordinates with Gaussian noise σ per record. This dominates the projected experiment on this submodel: project the noisy vector and add Gaussian noise of covariance σ²(I−AA*) for the contraction A mapping these coordinates to bin coefficients. For n_j records the mixture likelihood ratio L under the null satisfies

    E₀ L² = cosh(n_j r²/(mσ²))^m ≤ exp((n_j r²/σ²)²/(2m)).

Indeed a pair of shifts contributes the exponential of their inner product times n_j/σ² by Gaussian integration. Average independent signs and use tanh x≤x for x≥0. Cauchy–Schwarz on the rejection event requires E₀ L² ≥5000(1−1/20000)²>4999. For n_j≤260 the upper bound is below exp(8)<4999 (the factorial series gives e<11/4). This lower bound concerns uniform waveform certification, not the least cost of estimating θ by any device.

## TMB4 · NO-GO · Uncontrolled inter-bin structure

Without a regularity or equivalent tail constraint, even noiseless bin coefficients cannot protect this protocol. For each science command add a real multiple of the third derivative of a smooth nonzero bump supported in the last ℓ units of the final bin. Integration by parts kills all three bin moments. Leave orientation commands unchanged. For each ℓ choose the multiple large enough that the integrated squared coupling in this last segment exceeds 1/ℓ. By PTE1's terminal formula the field row before that segment has squared norm at most exp(−1/ℓ). In the last segment the row has norm at most one and every unit [1,3] packet has pointwise amplitude ≤1/√π. Thus the excess click probability is ≤(exp(−1/(2ℓ))+√(ℓ/π))². Use vacuum science background and zero jitter. At fixed trial count endpoint transcript variation tends to zero by summing per-trial differences. The monitor law remains nominal. Worst absolute loss approaches at least one by common overlap. This counterfamily allows unbounded actual coupling and violates the derivative budget.

## OPEN · Next dependency

A physical implementation must independently justify monitoring noise, bandwidth, frame transfer and reproducibility after disconnect. Compare direct estimation of the operational overlaps against full waveform certification, without granting an unpriced coherent pilot. Priority and independent proof review remain pending.
