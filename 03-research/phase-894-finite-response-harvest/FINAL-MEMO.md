# CLOSED · Compact response amplitudes and a phase diffusion budget

## Record check

[893](../phase-893-causal-clock-harvest/FINAL-MEMO.md) CCH1 uses sharp spectral cells, CCH2–3 noiseless memory. Here replace the success transfer and include independent phase increments. [Search](bibliography/), [check](checks/response.py), [receipt](experiments/response.txt). Parameters chosen after design.

## FRCH1 · PROVED · Two smooth transfer branches

Retain CCH1's stable preparation. Write h for the uncut centered inverse Fourier amplitude there, real by pulse symmetry, and p=h². The incoming normalized amplitude is h restricted to [−8,8] divided by √Q after a known linear phase correction. Use a=1/8, ε=1/200, D(x)=p(x)+p(x+a)+ε. Cauchy–Schwarz on the pulse interval gives p≤4·0.9, so D<8. Put

    R(D)=8^(−1/2) sum_{k=0}^{19999} binom(2k,k) 4^(−k) (1−D/8)^k.

The binomial series has decreasing positive coefficients before the geometric powers. Its omitted tail is at most (1−D/8)^20000 times the full series by shifting indices. Hence 0.999/√D ≤ R(D) ≤ 1/√D by exp(−12.5)<0.001.

On input energy x send amplitude h(x+a)R(D(x))/√2 to residual x with token 0 and amplitude h(x−a)R(D(x−a))/√2 to residual x−a with token 1. The common carrier keeps residual energies positive. The two branches are orthogonal with squared gains individually ≤1/2, so this contraction admits an energy-diagonal failure completion. Both conserve energy. At residual x where both input energies are present the emitted components are identical, proportional to h(x)h(x+a)R(D(x)). This uses no measurement of x.

Each success multiplier is a polynomial in shifted h of degree ≤39999. Its Fourier response is supported in [−39999·4π,39999·4π] by convolution. A common delay makes both causal with duration ≤319992π in units ℏ/δ. Use the input energy phase for this delay, compensating the fixed relative token phase by a diagonal rotation. The bound concerns only success transfer functions. Failure completion is an abstract instrument, not a finite-delay unitary circuit synthesis.

## FRCH2 · PROVED · Loading budget

On the paired residual interval the good success probability conditional on arrival is at least 0.999² times the integral of 2p(x)p(x+a)/(QD(x)). Without ε the harmonic mean is at least min(p(x),p(x+a)). Regularization decreases it by at most ε/2 since 2uv≤(u+v)²/2. The integral of the minimum divided by Q exceeds 0.55 by CCH1. Thus per attempt good success exceeds 0.8·0.899·0.999²(0.55−8ε/0.899)>0.36. Over 6000 attempts shortage of 2000 good tokens has probability below 0.001 by the CCH1 exponential bound with margin 160.

Outside the paired interval only two residual strips of length a contribute. Each uses an incident energy of modulus at least 7. There p<10^−9 by the explicit bound 0.1/(6·256·49·48²) in [892](../phase-892-shared-clock-correlation/FINAL-MEMO.md). Hence bad success probability per attempt is below 2a·10^−9/0.899. Tracing over residual energy makes the good and bad components a mixture. No edge label is needed. Couple to an experiment replacing bad successes by failures until the first bad event. The score difference is at most twice its union bound.

## FRCH3 · PROVED · Loading and readout have different sensitivities

After each loading attempt let the memory undergo an independent mean-zero phase increment with rms ≤1/20000 radians per unit charge. The rotation is exp(iξH), H the dimensionless memory energy. Apply this noise even during idle loading slots, retaining the fine register until slot 6000. Assume no other imperfections. Compare with ideal loading on the good-token experiment. At an ideal prefix with k successes the memory is the pure binomial vector of CCH2. Center H on its mean. Its variance is k/256 and fourth moment (3k²−2k)/65536 by expanding independent centered Bernoulli sums. For its projector P,

    ‖[H,[H,P]]‖₁ ≤ 2√〈H⁴〉 + 2〈H²〉 ≤ 6k/256.

This follows by expanding into rank-one terms. Taylor expansion of the rotated projector with integral remainder, unitary invariance of trace norm and zero mean bound the trace norm change by 3k Eξ²/256. Telescope channels with ideal prefixes and noisy suffixes, conditioning on the classical loading history. Contractivity bounds the total score cost by 6000·3·2000/(256·20000²). This also covers subsequent imperfect compression of noisy inputs by the fixed ideal unitaries extended as in CCH2.

During readout allow independent symmetric increments with rms ≤1/2000 radians per unit charge before each attempt. Each channel multiplies adjacent entries by E cos ξ ≥1−1/(2·2000²). Guards and averaged shifts preserve their nonnegativity. CCH3 therefore retains at least fraction 1−94000/(2·2000²) of its noiseless lower bound. Combining all losses gives

    0.94·0.999²·(1−64/2001)·0.8·0.899·0.75·(1−94000/(2·2000²))
    − 6000·6000/(256·20000²) − 12000·2a·10^−9/0.899 > 0.48.

This is an expectation over 100000 attempts including loading and all misses. The tolerances are sufficient per attempt, not measured rates per second. Systematic drift is excluded.

## OPEN

Price gate duration against a physical coherence lifetime. Implement both success and failure in one causal passive device and bound dispersion. Exact rail spacing, stationary supplies and synchronized source packets remain assumed. All gates and priority open.
