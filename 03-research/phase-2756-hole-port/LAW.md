# A hole memory replaces the second edge mode at a resource cost
## Record check
[Screen](bibliography/). Resume [2755](../phase-2755-exterior-strength/LAW.md) with additional access to a processed exterior mode. This is a different experiment from aperture-only [2754](../phase-2754-matched-holes/LAW.md). Priority open.

## HP2756A · CONDITIONAL · Port
Keep the original full-line sea plus one of the two incident packets. Store one normalized temporal mode v supported outside the aperture and orthogonal to both incident orbitals. Its stored annihilator is b=√κ a_v+√(1−κ)e for independent empty memory input e, κ=.99. Supply both receivers only its converted output z=√η b*+√(1−η)d with independent empty d, η=.8, besides the usual aperture after η loss. No raw b, discarded outputs or other reference bits are accessible. A pair rotation through π/2 with a spare mode realizes b* as one output up to phase. Read two occupations. Phase lock, storage without decay and ideal quadratic gates are assumed. The memory may span times before and after the aperture. Decide only after all storage is complete.

## HP2756B · PROVED · Passive benchmark
In the normal covariance the port is a common scalar block independent of the aperture because the original line is gauge invariant. Its anomalous cross entries are common because v is orthogonal to the packets. On every passive output plane the anomalous square therefore cancels in all probability differences as in CP2753E. For those differences replace the state by the unpaired aperture times an independent port with the same mean. Project the two passive output modes onto the aperture. Their span has dimension at most two and may be padded. Any event on that span and the independent port induces a positive contraction on the span by taking the port expectation. Paper 02's two-mode number-sector argument bounds its success by the global passive optimum, attained by ignoring the port. This is a bound for the specified postconversion interface.

## HP2756C · PROVED · Exterior tolerances
Use the fixed feasible x,y and normalized exterior residual v₀=r/√k in ES2755B–C. Its sea occupation is α=〈v₀,P₋v₀〉, and |〈Jx,P₋v₀〉|=√k since Jx is orthogonal to v₀. Choose smooth compactly supported exterior v with ||v−v₀||≤.003 and exact packet orthogonality by the finite overlap correction in ES2755D. No balance correction or log arch is needed. The occupation changes by at most .006 and the cross amplitude by at most .003. Set the phase of the rotation so the residual phase error has cosine at least .99. For the ideal x,y use c a_x+s z* with s/c=.23, c,s positive, where a_x denotes the attenuated field. The effective added occupation and real interference amplitude are bounded below by

    B=1−η+ηκ(α−.006),    H=η√κ(√k−.003)·.99.

The contribution 1−η is vacuum loss converted to filling by the final conjugation. The port has zero contrast and its cross contrasts vanish. By the same coincidence expansion as ES2755F the success is bounded below by

    [1+ηd{t(1−A_y)+u A_x + 2uHcs − s²[t(1−A_y)+u(A_x−B)]}]/2.

## HP2756D · NUMERICAL · Scored trials
[Control](checks/control.py) replays the exterior projection and interval graph from 2755. [Output](experiments/control.txt) bounds the empty-memory .99 capture trial above .67399 with C's tolerances. The other capture and initial-fill rows are sensitivity checks. The unrounded ideal converted trial is near .674335. After the smoothing allowance in E use .67390 as floor. With 100000 independent blind scored guesses reject the passive ceiling at 67130 correct. The outward binomial sums of ES2755G at .66874 and .67390 bound false rejection by .04295541 and missed detection by .03950643. This is a preselected model test without nuisance fitting or calibration shots.

## HP2756E · PROVED · Control prices
Smooth compactly supported orthonormal aperture approximants to x,y exist by density followed by Gram–Schmidt. Choose errors at most 0.00002 per mode in L². The CAR annihilator norm equals the one-particle norm, so an occupation changes by at most twice the mode error and the product decision effect by at most four times the common error by telescoping. This also bounds the change of equal-prior success. The floor in D survives. The passive upper bound is unchanged.

Use the [Paper 02 capture model](../../04-papers/02-optimal-capture-modes/main.tex), Passive realization and bandwidth, for the two simultaneous aperture cells. For the separate exterior cell the same inverse solution uses coupling

    b_d(t)=√κ conjugate(v(t))/√(1−κ∫_t^∞ |v(s)|² ds).

It is zero throughout the aperture. Its integrated squared modulus is −log(1−κ)=log 100, its peak squared is at most 99||v||∞², and its derivative magnitude at most √99 (||v'||∞+99||v||∞³/2) by differentiation. These are finite for the chosen smooth profiles. With the aperture the total integrated squared coupling is log 100+2 log 5 by integrating the log determinant of the storage Gram. This is dimensionless coupling exposure, not electrical energy. No numerical peak, duration or hard frequency cutoff follows from density. The protocol replaces the second edge arch with an extra time span, storage level and conversion gate.

## HP2756F · NO-GO · Raw-access rival
After double conversion the field actually used is z*=√η b+√(1−η)d*. Thus this event can be reproduced exactly by passive mixing of raw b with a filled loss port followed by passive mixing with x. The complementary inaccessible modes need not be simulated. If instead attenuation precedes the initial conjugation the two conversions cancel around no loss and ordinary vacuum attenuation followed by passive mixing suffices. At unit storage efficiency with v₀ and vacuum attenuation the identical angle already gives about .673093 by [direct calculation](experiments/control.txt). This is a feasible raw trial, not a global raw optimum. The converted-interface gap cannot be interpreted as an intrinsic advantage over all receivers with exterior access. The change from vacuum to filled noise at the same angle contributes exactly ηd u s²(1−η)/2 to success.

## HP2756G · PROVED · Cost of the original arch
For comparison return to the original ES2755E real exterior trial. Let the duration be T. The unit log sine arch fits its interior partner in the aperture, so its outer distance is at most T. By log symmetry at least half the exterior norm squared lies at distances t≤T exp(−25). Take the smooth corrected real trial r within .005 in norm of that arch, as allowed by the strict approximation in ES2755E. At least .49 of its squared norm remains there by the triangle inequality.

With Fourier frequency in cycles per time, Plancherel on differences gives

    ∫∫ |r(x)−r(y)|²/|x−y|² dx dy = 4π² ∫ |ν| |r̂(ν)|² dν.

Indeed integrating the squared translation multiplier divided by shift squared gives the constant by Plancherel on an interval indicator of length |ν|. Restrict the left side to both orders of one point in that exterior strip and one inside the aperture, where r vanishes. The inner integral is 1/t−1/(T+t)≥1/(2t). At n=1/2 the second electron-hole pair alone costs h times the right-hand spectral integral without 4π² by MH2754E. Thus its energy exceeds .49 exp(25) h/(4π²T) > 8·10⁸ h/T. The [rational check](checks/control.py) uses a lower Taylor sum and π<22/7. This is specific to the width-50 trial and close approximants. It is not a lower bound on all matched-hole preparations. The exterior memory does not establish a priced aperture-only replacement.
