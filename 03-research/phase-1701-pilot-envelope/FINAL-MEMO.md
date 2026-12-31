# CLOSED · Sharp envelope for imperfect reference electrons
## Record check
[Screen](bibliography/). Reopen [1700 C–D](../phase-1700-drift-radius/FINAL-MEMO.md) with unknown preparation and transmission. The finite menu extension and numerical example were selected during analysis. Priority OPEN.

## PE1701A · PROVED · A pilot upper bound
Keep 1700 A including independent preparations, disk loss, capture p≥a>0 with a<1, and optional drifting blanks. In pilot setting j the electron has rail Bloch vector s times a known unit axis with 0<L≤s≤U≤1, and capture P in [(1−e)p,(1+e)p] intersected with [0,1], 0≤e<1. Constants may differ across settings. Each pilot has its own fixed residual word distribution as in [1699 A](../phase-1699-sea-calibration/FINAL-MEMO.md), independent of the incident electron. There are no shared nuisance constraints except the bounds through p. The settings are classical choices. A coherent superposition of preparations is outside this model.

Suppress j. The pilot spin along the known axis is v=P s. Thus k p≤v≤K p with k=(1−e)L and K=(1+e)U. The signal spin is u=p r. Put l=clip(v/K,a,1), b=clip(v/k,a,1), where clip projects to the stated interval. With D projection to the disk, use
    G(u,v)=[D(u/l)+D(u/b)]/2.
The two points bracket r on one ray and are at most 1−l/b apart by splitting at ‖u‖=l. Since l/b≥k/K, the worst population error norm is at most ρ=(1−k/K)/2.

Use n even split-axis signals and m pilots along the commanded axis, estimating u and v by 4/3 times the corresponding signed Bell readout means as in 1699 A. Their root mean squared errors are bounded by 8/(3√n) and 4/(3√m). For any fixed vector w and denominators a≤d≤f the projected outputs differ by at most (f−d)/f, by maximizing over the length of w. Thus even if the empirical v is negative, clipping and projection bound the change of G by ‖error in u‖/a + |error in v|/(ak). The total worst-case squared risk is at most
    [ρ + (8/(3√n)+4/(3k√m))/a]².
Known partial polarization L=U with e=0 costs samples but leaves zero limiting error.

## PE1701B · PROVED · Simultaneous least-favourable preparations
Allow any finite nonempty pilot menu together with signals and blanks. Define Δ as in 1700 A and
    B=min(a+Δ, min_j a K_j/k_j).
The minimax squared risk tends exactly to
    [(B−a)/(2B)]² = min(Δ²/[4(a+Δ)²], min_j ρ_j²).
The upper bound follows by using only the control with the smallest limiting bound, by A or 1700 B. To prove the converse use signal captures a and B with target spins (1,0) and (a/B,0). The matched signal and blank construction of 1700 B applies with gap B−a in place of Δ: it only requires B−a≤(1−a)² and (B−a)/[2(2−a−B)]≤δ. Both follow from the definition. In particular the blank and signal channels agree between worlds for each setting separately.

For each pilot choose high-world capture y=B(1−e) and low-world capture x=min(y,a(1+e)). Both are allowed. Use low-world polarization U and high-world polarization Ux/y. This lies in [L,U] since Bk≤aK. Hence the pilot spins agree. The remaining test is whether charge resolution distinguishes the two pilots.

In fact y−x≤(1−x)². This is immediate for x=y. Otherwise
    y−x=(B−a)(1−e)−2ae ≤ (1−a)²−2ae ≤ (1−a−ae)².
For either pilot capture z=x,y take residual h=1/2 and c=1/2−(y−z)/[2(1−z)²]. These are admissible since z≤y≤B<1 and the preceding inequality holds. They give M=1 and single probability q=y, so the entire pilot states coincide by 1699 A. The construction is simultaneous because the menu imposes no common residual or mismatch law. These residuals can be prepared on the orthogonal continuum modes of 1699, with scalar attenuation realized by a passive rotation into an unused mode. This argument assumes access only to the retained pair, with no environmental readout.

Induction over adaptive choices gives identical accessible states even with quantum memory. The midpoint lower bound therefore holds at every sample size. The equality concerns the asymptotic worst case. It does not preclude a finite-sample benefit from pooling or an improvement under physically linked errors.

## PE1701C · CONDITIONAL · Tolerance test
Within this model a pilot improves the blank limit exactly when
    (1−e)L/[(1+e)U] > a/(a+Δ).
Equivalently e must be strictly below [(a+Δ)L−aU]/[(a+Δ)L+aU]. If the numerator is nonpositive no allowed e suffices. This is an asymptotic threshold, not the finite-budget threshold. It presumes independently justified uncertainty intervals, including the common lower capture bound.

## PE1701D · NUMERICAL · Equal trial budget
At a=1/2, δ=1/10, L=.95, U=1 and e=.02 the asymptotic mismatch threshold is 2/17. With 66666 signal and 33334 pilot trials the worst-case risk is below .0065 by A, whereas the blank-only floor is 1/64=.015625. The combined limiting risk is 7921/4161600. [Exact replay](experiments/local.txt) uses rational lower bounds on square roots and checks 6270 pilot pairs. These are model bounds, not observed errors or a hardware advantage over all controls. Next test a physically common transfer law across pilots, where the independent least-favourable constructions may be impossible. Priority and all gates OPEN.
