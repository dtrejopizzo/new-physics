# CLOSED · Decision-specific exposure and exact binary signaling

## Record check

[350-1](../phase-350-commitment-window/FINAL-MEMO.md) reopens for the [MLG2](../phase-344-matched-leakage/FINAL-MEMO.md) audit decision. [Search](bibliography/). Priority OPEN. Use the explicit row design of [SATG1](../phase-341-sparse-audit/FINAL-MEMO.md), with z=(1,−1,0,0). Times below were selected by scanning deterministic bounds before exact certification. We retain the entire CWN1 open-loop white Gaussian channel and timing assumptions. CWN2's information formula beyond its proved interval is never used.

## DRL1 · PROVED · All-waveform upper bound

Fix a pretrial history, including the old command and pole states. Let r=√E be the norm of the fastest centered clipped response from CWN1 at duration D. For every admissible setting-dependent waveform the observation is a Gaussian shift of norm at most r relative to the common midpoint reference. Independent coins can be appended to this observation. A decoder chooses a table of four local signs on each arm, each site subsequently using only its own setting. Allow arbitrary randomized encoders independent of fresh channel noise. Shared setting-independent seeds can be conditioned upon before the argument.

Write Φ for the standard normal distribution function and J(p)=Φ(Φ⁻¹(p)+r), with endpoint limits. A set of reference probability p has shifted probability at most J(p). Indeed the likelihood ratio is increasing in the scalar projection onto the shift. Taking its upper p tail maximizes the integral since exchanging any mass with the complement cannot increase it. The projected normal mean increases by at most r in unit standard deviations. This argument also works with randomization and mixtures of shifts. J is increasing and concave since its derivative is exp(−r Φ⁻¹(p)−r²/2).

For each setting consider two events on the decoder space, the designated hit and any win. Under the reference the table is independent of the setting. The setting averages of their probabilities are at most 3/8 and 3/4 by SATG1. Apply the shift bound and Jensen separately. Thus the expected reward (in excess of one before normalization) is at most

    U(D) = .007 J(3/8) + .011 J(3/4).

Indeed the audit-averaged reward is at most .018 on a hit, .011 on the opposite win and zero on a loss, simultaneously attainable by a truthful processor. Neither knowing the whole observation at both sites nor optimizing the encoder evades this bound. The two tail inequalities need not be jointly tight.

## DRL2 · PROVED · Exact optimum for at most two signal waveforms

The sharp worst-history reward for any setting encoder using two common waveform choices (arbitrary probabilistic assignment) is

    B(D) = [174 + 86 (2Φ(r)−1)] / 16000.

The [integer enumeration](checks/reward.py) lists each supported setting with weight 16μ and multiplies its reward by 1000. For each of 256 deterministic sign tables the total is at most 174. For every ordered pair of tables the sum of settingwise maxima is at most 260. These are exhaustive finite checks of the local table geometry, not a discretization of the channel.

Let the two observation laws have TV distance δ. They have a common submeasure of mass 1−δ (the minimum density) and two residuals of mass δ. On the common part no setting information is supplied, giving at most 174 in these units. Even revealing the choice perfectly on the residual gives at most 260 by the pair bound, since randomized table pairs are mixtures of deterministic pairs. The optimal distinguishing region for Gaussian shifts is the half-space where the likelihood ratio exceeds one, so δ=2Φ(distance/2)−1≤2Φ(r)−1 by CWN1.

For equality take initial command zero and the fastest first pole, assigning the positive or negative clipped ramp according to which of the following tables pays more at the actual setting, breaking ties consistently:

    (+,+,+,+ | +,+,−,−)
    (−,−,+,+ | −,−,+,+).

Order on each arm is 0−,0+,1−,1+. Both totals are 174 and their settingwise maximum totals 260. Decode by the sign of the projection onto the positive response after subtracting inherited common output. The two conditional correct probabilities are Φ(r) irrespective of the choice frequencies. The wrong-table total is 348−260=88. Thus the score is [260Φ(r)+88(1−Φ(r))]/16000. At D=0 use a fair coin. This proves equality for unrestricted continuous binary signaling in the specified class.

## DRL3 · CONDITIONAL · Longer certification and its limit

Both displayed functions increase continuously from .010875. The [receipt](experiments/reward.txt) brackets their crossings of the fixed normalization reward .01161:

| Function | Below at D | Above at D |
|---|---:|---:|
| All-waveform upper U | 2.67 | 2.68 |
| Binary optimum B | 4.51 | 4.52 |

For D≤2.67, MLG2 therefore has conditional factor mean ≤1 under the classical model directly, regardless of whether the information budget holds. Its unchanged product test has size ≤10⁻⁹ and power above .626433 under the same independent honest alternative, 50000 shots and 3350 reads. With CWN4's nonoverlap and commitment assumptions this allows combined pre-exposure and delay up to 1.67T. The binary-only restriction permits 3.51T. This does not imply a hardware clock speed.

At D≥4.52 an admissible single-history binary encoder can make the factor mean exceed one. This breaks that proof condition, without showing the final false rejection probability exceeds its target. Between 2.67 and 4.52 the unrestricted decision threshold remains unresolved. In particular no global optimality of binary signals for reward is assumed.

**Certificate details.** The checker reuses the CWN3 ramp integral with a larger duration. For exponential arguments above 100 it evaluates a quarter argument and takes the fourth power, with error below 10⁻¹⁷ by telescoping. With length below five, each expanded coefficient is bounded by 12, at most 88 terms and three exponential factors per term as in CWN3, so energy error below 10⁻¹² is conservative. Integer square roots enclose r. Alternating arctangent sums at 1/2 and 1/3 bound π. Integrating the exponential series for exp(−x²/2) to arguments of magnitude below one gives alternating bounds from 12 and 13 terms. Bisection for each quantile proceeds only after the interval comparison is decisive. The final two rows give directed bounds in billionths.

## OPEN

Can multiple waveform directions improve on B? Bound the achievable joint hit and win probabilities using the shared Gaussian observation instead of separate tail majorants.
