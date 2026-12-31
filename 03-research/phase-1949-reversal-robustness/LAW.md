# Leakage, coherent reversal error and the reconstruction floor
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1948](../phase-1948-calibration-price/LAW.md), [1947](../phase-1947-protected-observables/LAW.md), [1018](../phase-1018-bounded-setting-leakage/FINAL-MEMO.md). Reopen 1948-3,4 with partial leakage and imperfect control.

Use fresh copies on the same real Bloch disk. In each trial the receiver chooses a fair bit B=±1, records B and the full raw label including misses, and has no external probes. The raw mean vector is x on the positive branch and −Rθ x on the negative branch, where Rθ is a planar rotation by an unknown signed angle |θ|≤Θ≤π. Write s=sin(Θ/2). The actual error angle can depend on past history. It stays inside the doublet. Conditional on history the adversary sees a classical message whose two laws given B have total variation at most d. All adversary randomness and hidden information about the current bit must be included in this channel. The message and device response are independent of the current quantum outcome given the setting and history, in the sense that an admissible deletion table is chosen before that outcome. Only the table entry may then depend on the raw label. The estimator does not see the message. Use the 1947 ten-label operator budget e=1/5 for every table. For each signed group its averaged click coefficient lies in [l,h]=[1/15,1/12], including the physical capture factor. No losses are postselected out of the trial count.

## RR1949A · PROVED · Sharp leakage distortion
Initially let θ=0. For one axis and raw sign j=±1 let b_j^B be its coefficient averaged over messages conditional on the setting. The table is common given the message. Thus |b_j^+−b_j^-|≤(h−l)d by integration against the two message laws. After correcting the sign, the two masses are

    a₊(1+x_i), a₋(1−x_i),   a_j=(b_j^+ + b_{−j}^-)/2.

Each a_j≥l and their difference has magnitude at most (h−l)d. Consequently the conditional mean of a corrected sign on this axis is

    y=(x_i+α)/(1+αx_i),   |α|≤q=(h−l)d/[2l+(h−l)d]=d/(8+d).

The possible means are an interval. Any average of these means remains in it. For any such y the input coordinate belongs to the interval with endpoints (y±q)/(1±qy). Its midpoint and half-width are

    g(y)=y(1−q²)/(1−q²y²),    w(y)=q(1−y²)/(1−q²y²)≤q.

On [−1,1] the derivative of g is at most K=(1+q²)/(1−q²) by direct differentiation.

## RR1949B · PROVED · Exact asymptotic leakage floor
In the perfect reversal model the minimax root mean squared trace distance tends to q/√2 for each fixed d, even allowing predictable drift. The upper bound follows from C. For the lower bound take the four physical corners (±q,±q). Use a message revealing the bit with probability d, otherwise a common blank. On blank trials delete every active label at rate e. On revealed trials retain the dimmer side of each raw pair fully and delete the brighter side at rate e. Leave inactive labels alone. These legal tables are fixed separately for each candidate input before the run. Conditional on either bit each bright group has probability l(1+q) and each dim group (l+d(h−l))(1−q), identical by definition. Repeated labels split equally. Inactive labels and the miss agree. Thus the complete recorded histories are indistinguishable, and opposite corners force RMS at least q/√2 by the triangle inequality. The statement concerns the worst classical channel at given total variation. An arbitrary channel of that variation need not attain the bound.

## RR1949C · PROVED · Joint finite guarantee
On the reversed branch a coordinate changes by at most 2s from its ideal value. Each corrected signed mass changes by at most hs after averaging the fair bit. For both actual and ideal tables the axis probability is at least 2l since each branch separately has this lower bound. If y is the ideal conditional sign mean under the same table, subtracting y times the actual axis mass from its signed numerator bounds the change in conditional mean by [(1−y)+(1+y)]hs/(2l)=hs/l. This argument also allows a message-dependent angle on the reversed branch within the stated bound.

Use the first L corrected signs per axis, L<2lN. Return the origin on shortage. Otherwise apply g to each sample mean and project to the unit disk. Write R for worst RMS trace distance. Then

    R² ≤ [ q/√2 + K hs/(l√2) + K/√(2L) ]²
          + exp(−(2lN−L)²/(4lN))/2.

To see this, continue beyond the deadline if necessary. At each next axis arrival, the conditional sign mean given previous arrivals is a mixture of the trialwise conditional means: sum over next arrival time and pretrial history weighted by the probability of an axis click and no earlier arrival. The conditional lower bound 2l ensures eventual arrival. Hence it is within hs/l of the ideal interval of A. The centered signs form martingale differences with conditional variance at most one, giving mean square at most 1/L for their average. Compare each sample mean to the average of the projections of its predictable means onto the ideal interval. Use A, Lipschitz continuity, Minkowski in vector L² and the factor 1/2 for trace distance. Projection cannot hurt. The first-L bound is unconditional. The shortage term follows from 1948 C and squared loss ≤1/4 at the origin. For s=0 and any L growing proportionally below 2lN this proves B's upper limit.

At N=100000, L=12600, d=1/50 and Θ≤1/500 radian, s≤1/1000. The exact rational controls give RMS below 0.0091. This is a sufficient operating point with no claim of hardware availability. In contrast, the fixed mixed-reference architecture of 1948 B cannot guarantee 0.01 with the same number of trials even in its stationary model. The switch is an extra physical resource.

## RR1949D · PROVED · Coherent error alone can hide phase
Put u=min(s,1/9) and c=√(1−u²). Choose inputs (c,±u) and signed errors ∓2 arcsin u. Each rotation reflects the second coordinate of its own input before inversion. Thus the first raw coordinate is Bc in both models, and the second is ±u with its sign fixed across the two settings within each model. Use no leakage. Leave the first axis and inactive labels untouched. On the second axis attenuate the bright group by fraction 2u/(1+u)≤e, constant across both settings. The full raw laws now agree because (1+u)(1−2u/(1+u))=1−u. The trace distance between inputs is u. Any estimator has RMS at least u/2 in the worst case, for every sample size.

Together the two obstructions give max(q/√2,u/2), not their sum. To guarantee RMS ≤0.01 it is necessary that d≤8√2/(100−√2) and s≤0.02. Neither condition by itself establishes sufficiency. For small fixed d,s the limiting worst error is of order d+s up to absolute constants by B–D. The exact joint constant is open.

## RR1949E · NUMERICAL · Scope
[Code](checks/control.py), [output](experiments/control.txt). Rational exponential and square-root enclosures, equal-law checks and threshold screens. No control tomography, extra reference pulses, detector crosstalk, out-of-plane leakage, fermionic background or hardware slew model is inferred. The partial setting leakage here is classical. This is a restricted one-copy measurement repeated on independent inputs.

The outward bound at the joint example is 0.008946788015. Post-design screening of the same sufficient inequality at RMS 0.01 gives angle budgets 0.00836, 0.00636, 0.00438 and 0.00040 radians for d=0,0.01,0.02,0.04 respectively. These are grid certificates, not failure thresholds.
