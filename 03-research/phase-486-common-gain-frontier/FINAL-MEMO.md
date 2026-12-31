# CLOSED · Common gain and the release frontier

## Record check

[485-1](../phase-485-cascade-retuning/FINAL-MEMO.md) reopens without measuring a common gain. [Search](bibliography/). Priority OPEN. The logarithmic slope construction, 80 modes and finite gain range are post-design. Only the calibration cascade is perturbed.

## CGF1 · PROVED · A dimension-independent upper bound

Use [CAB1](../phase-484-cascade-action/FINAL-MEMO.md) with fixed initial excitation, ordered proportional stages and a common unknown positive amplitude multiplier in [1−d,1+d], constant during a pulse. Normalize the design at the largest multiplier. Write r=((1−d)/(1+d))² and t for the squared gain relative to that maximum, so r≤t≤1. Take r≥.8 initially. In normalized action time s on [0,1] the desired tag density is

    w(s)=dF/ds=(1−b)H exp(Hs)/b,     H=−log(1−b), b=.0001.

Require conditional emitted density between l w and u w for every t, l=.996 and u=1.013. For a normalized preparation let f be the maximum-gain half-line amplitude and P(t)=∫₀ᵗ |f(x)|² dx. Scaling all coupling amplitudes by √t multiplies the generator by t and output row by √t. Thus release is P(t) and the conditional density is t|f(ts)|²/P(t). The same reasoning covers mixed preparations by summing intensities. Zero release cannot meet the target.

At s=1 continuity forces tP′(t)/P(t)≥α=l H/b. Integrating gives

    min release = P(r) ≤ P(1) r^α ≤ r^α.

Every finite cascade has P(1)<1 because the finite matrix exponential leaves nonzero residual norm for any nonzero initial vector. The bound relies on requiring the density envelope across an interval of gains. Checking only its endpoints would not justify this integral.

## CGF2 · PROVED · Sharp supremum over all finite sizes

For r<1 choose α<β<1 and a continuous slope p on [0,1] equal to one through r, decreasing linearly to β by r+ε<1 and constant thereafter. Define

    Q(t)=exp(−∫ₜ¹ p(x) dx/x),      q(t)=Q′(t)=p(t)Q(t)/t.

Extend Q by zero at zero. It is linear up to r, so q is continuous and positive including at zero and integrates to one. For s>0,

    t q(ts)/Q(t)=p(ts) exp(∫_{ts}^t (1−p(x)) dx/x).

The right side lies between β and r^(−(1−β)), also at zero by continuity. The lower endpoint exceeds l max w. The upper endpoint is at most 1.25^.004≤1+.25·.004 by concavity, strictly below u min w since min w≥.9999. Thus all density inequalities have uniform slack. Meanwhile Q(r) tends to r^α as ε decreases to zero and β decreases to α. For r=1 simply use q=1.

Apply [PTC2](../phase-483-passive-tag-cascade/FINAL-MEMO.md) to √q in normalized action time. Its polynomial construction provides finite equal-stage realizations whose release at one tends to one and whose conditional densities there converge uniformly to q. Consequently their unconditioned intensities on [0,1] converge uniformly to q. Their integrated releases converge uniformly to Q and denominators for t≥r stay bounded away from zero. All translated density ratios therefore converge uniformly as well. For each fixed slack choose the approximation sufficiently accurate before reducing the slack. This proves the supremum r^α. No bound on action or preparation precision is imposed in this limit.

## CGF3 · PROVED · Critical common drift

With .90 direct efficiency, supplying tags with probability at least .8 requires release at least 8/9. Some finite fixed design meets both this and the envelope throughout the uncertainty interval exactly when

    d < (1−(8/9)^(1/(2α))) / (1+(8/9)^(1/(2α))).

Equality fails by strict finite survival. Larger ranges with r<.8 also fail since they contain a forbidden subinterval. The [check](checks/gain.py) encloses the critical fraction between .029553 and .029554 by summing 30 terms of −log(1−x) and bounding the tail by x³¹/(31(1−x)). This is a threshold for the specified supply contract. A different estimator may accept more biased tags or fewer emissions.

## CGF4 · PROVED · One finite preparation

Use 80 equal stages of maximum-gain coefficient √(80/H) multiplying the physical β drive of HTC1 (distinct from the slope parameter above). Set nominal coefficients smaller by the factor 1/1.014. The maximum action is 6400. At d=.014 one has r=(986/1014)². Use the [CAB2](../phase-484-cascade-action/FINAL-MEMO.md) triangular preparation rule with 44 replaced by 80 and coefficient divisor 10^100. The embedded signed integers c[i] specify the unnormalized maximum-gain emission

    f₀(s)=exp(−40s) Σ_{i=0}^{79} c[i] · (40s)^i/(10^100 i!).

The [fit](checks/fit.py) uses 260-digit decimal arithmetic for regularized least squares as in CAB2. It is only a discovery step. Independent exact integer Bernstein subdivision compares the polynomial with .9989 and 1.0005 times the degree-180 exponential sum on [0,40]. The omitted exponential tail is bounded by twice the first omitted term. Hence .9988<f₀<1.0005 throughout. The squared half-line norm B is the CAB2 binomial sum with denominator 40·10^200. For every t the conditional density relative to w lies between (.9988/1.0005)²·.9999 and its reciprocal by averaging over [0,t]. Release exceeds r·.9988²/B>.889611. See the [receipt](experiments/gain.txt).

Consequently [CTS3](../phase-482-causal-tag-supply/FINAL-MEMO.md) gives combined risk below .098331 with 100000 attempts for the translated availability family and .90 detectors. This also holds for independent identically distributed gains in the interval, independent of the latent preparations, because the registered density is a release-weighted mixture of admissible densities and flags are iid. No per-shot gain readout is used. The weak monitoring branch stays fixed. This construction trades greater action and mode count for robustness without measuring the common offset.

## OPEN

The supremum permits unbounded action. The gap between the explicit 1.4 percent design and the limiting threshold is unresolved at fixed resources. Independent stage errors, unknown relative delays and common drift affecting the monitored writer are separate problems. Can a fixed design handle unknown nonuniform offsets without calibrating its input vector against each stage?
