# CLOSED · Joint calibration under correlated transmission

## Record check

[634-1](../phase-634-finite-risk-gap/FINAL-MEMO.md) reopens on widening the bath interval and allowing dependent losses. [Search limits](bibliography/README.md). The interval, proxy and session counterexample were chosen during analysis. An initial sufficient derivative check failed by bounding m and m² separately. Dividing first by positive m gives the verified inequality below. [Exact arithmetic](checks/drift.py) and [receipt](experiments/drift.txt). Priority open.

## CTM1 · PROVED · Finite risk separation

Keep FRG1's four active continuum modes, supplied fair tag, signal phase β+iθ, independent bath with probabilities (1−2m+h,m−h,m−h,h), h=m²+κ, s=.1275, |κ|≤.04s and unrestricted circular phases. Widen m to [.08,.15], ensuring positive probabilities. Risk is N times expected squared shortest θ error divided by four plus N times mean squared κ error divided by s², N=100000. The lossless prechosen two-plane class of FRG1 (past adaptation and arbitrary plane POVMs allowed) still has worst risk above 3.692 by its unchanged m=.15 prior.

Each attempt draws hidden binary flags a,b independently of settings, states and other attempts from one common joint law. A=Ea,B=Eb≥.99 (both marginals), C=Eab≥.98. A counter returns its occupation times its flag, with b shared across alternative second settings. On 5000 double-occupied standards observe both flags. Clip sample means of a,b,ab to their respective feasible intervals, giving Â,B̂,Ĉ with marginal RMS errors ≤e=√(.01/5000) and joint RMS error ≤j=√(.02/5000), by Bernoulli variance and projection.

On L=95000 live trials read Z=a n₁ on the bath. On click read the second bath occupation through b, otherwise read the signal through b. Record D=ab n₁ n₂ (zero on switching to signal). Thus u=EZ=Am, ED=Ch. Estimate

    κhat = mean(D)/Ĉ − Σ_{i≠j} Z_i Z_j / (L(L−1)Â²).

Conditional mean Ch/Ĉ−u²/Â² differs from κ in RMS by at most (M²+w)j/c²+2M²e/p³ by differentiation, M=.15,w=.04s,c=.98,p=.99. Expand Z=u+(Z−u). The centered quadratic residual is orthogonal to the linear part by independence and centering. Only identical and reversed ordered pairs survive squaring, giving residual variance 2[u(1−u)]²/(Â⁴L(L−1)). The linear variance is bounded by the second moment of D/Ĉ−2uZ/Â² divided by L. Split on D=1 and Z−D=1 to bound that moment by

    (m²+w)(1/c−2pm)² + 4m²(m−c(m²−w))/p⁴.

The double coefficient is positive even at its minimum. Both terms increase since 1/c>4pM+2pw/.08 and 2cM<1. Substitution gives scaled bath risk below 1.836.

Conditional on Z=0 the second efficiency is t=(B−mC)/(1−mA)≥1−.01/.85 by the unconditional missed-flag probability. Also |t−B|≤M·.01/(1−M) since C and AB lie between A+B−1 and min(A,B), an interval of width ≤.01. Selection leaves the signal state intact. Use FRG3's randomized polarity and B̂ as proxy. In 14000 pilots take 2500 corrected signs per tag and Cartesian axis. Coordinate errors ≤.14 imply angular errors ≤.21 by √2·.14<t sin(.21). In 81000 fresh attempts take n=32800 signs per tag on the pilot quadrature. Correct by arcsin of the mean divided by B̂ clipped to ±.3 and difference modulo 2π. Use defaults on failure.

The FRG3 shortage and deviation union bound f is unchanged since P(Z=0)≥.85. On good pilots the refinement means have expectations t sin Δ for pilot errors Δ. The same Taylor bounds apply since t≤1 and B̂≥p. On independent extended streams the centered linear errors remain orthogonal to the proxy error conditional on pilots and standards. The two-angle population correction error is at most .46|B̂−t| by differentiation. Thus the scaled phase risk is bounded by

    N/4 · ((√(2/(np²·.95)+(.46(e+M·.01/(1−M)))²)+1/n)²+10f) < 1.704.

The receipt uses rational upper square roots and reciprocal exponential partial sums. Total worst risk is below 3.540. No independence of the two estimation errors is needed.

## CTM2 · NO-GO · Two failure mechanisms

At A=B=C=.99 replacing C by AB even with perfect marginal calibration inflates h by a factor 100/99. This refutes the product correction alone. If serial dependence is unrestricted, use a single shared flag for both counters and all attempts, dark with probability .01. On darkness even standards convey no phase. Uniform θ forces average squared circular error π²/3 on this event for any estimator using these counts. Worst scaled risk exceeds 800. Thus marginal guarantees alone cannot sustain this upper bound.

## OPEN

What measured persistence bound suffices for finite separation? Common loading across standards and switched reads, reliable storage and tags remain assumptions. This does not settle hardware feasibility or a universal law.
