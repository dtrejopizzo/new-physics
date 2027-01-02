# Stationary cancellation inside a single aperture
## Record check
[Search](bibliography/), [AG2719](../phase-2719-aperture-gap/LAW.md). Reopen 2719-4 at high filling. Change the incident construction and use simultaneous internal controls instead of separate blank copies.

## SR2720A · CONDITIONAL · Experiment
Use model S of AG2719 at any nominal white occupation 0<b<1. Blocking on B is fixed and known. Permit all signal shots, no external blanks, on both sides. Fix an integer m≥2. Fit m+1 disjoint translates of one pair of smooth orthonormal time modes inside W. Write P for the isometry with these columns, J for the embedding of two coordinates into the first pair, and T for band to window restriction. Only the collective upper bound uses this finite menu. The separate lower bound retains the full aperture.

## SR2720B · PROVED · Simultaneous leakage and normalization control
For any c>1 and all sufficiently small t>0 there exists a smooth incident isometry U with

    P*TU=tJ,    U*T*TU=ct² I.

Indeed the range of T on smooth compactly supported inputs is dense by analytic uniqueness of the Fourier transform of an aperture vector. Hence P*T is onto there. Approximate PJ columnwise and correct finite overlap errors with a fixed smooth right inverse. This gives columns F with P*TF=J and D=(TF)*TF strictly below cI. Write H=F*F. In the smooth kernel of P*T impose also F*g=0 and (TF)*Tg=0. These finitely many constraints leave infinite dimension. Fix two orthonormal columns there with strictly positive compressed T*T by injectivity. For small t the eigenvalues of

    K=(I−t²H)^(-1/2) t²(cI−D) (I−t²H)^(-1/2)

lie below the smaller compression eigenvalue and above zero. Add two orthonormal columns in the constrained space orthogonal to the first two in both metrics, with compression norm below the smaller eigenvalue of K. This is possible since T is Hilbert–Schmidt on bounded bands and windows, so images of an orthonormal sequence tend to zero. Diagonalize each two-column compression, mix each high vector with one low vector by convex squared weights to reach the two eigenvalues of K, then rotate columns to obtain an isometry V with V*T*TV=K. Now U=tF+V(I−t²H)^(1/2) has both identities and U*U=I. Its moment budget is finite but not uniform in the design.

## SR2720C · PROVED · Internal calibration
Inject U(I+θ₁X+θ₂Y)U*/2. Put h=(1−b)t² and w(s)=2b(1−b)+(1−2b)s. The single-sector Pauli means on a pair are traces of its covariance against X,Y. All stationary off-band perturbations have identical pair compressions by translation. Only pair zero sees the injection update h(I+θ₁X+θ₂Y)/2 by B. Thus pair zero minus the average over the other m pairs has expectation hθ exactly, regardless of cross-pair bath correlations. Zero overlap of selected controls does not require a time gap in the incident packet.

## SR2720D · PROVED · Cost
At the white center and after discarding unselected modes, each pure update is supported on pair zero alone. The other pairs factor jointly by Wick, also after mixing, and carry single-sector weight w(0). Pair zero has weight w(h). Apply the collective Gaussian pointer and corrected second readout of [MP2718D](../phase-2718-matched-packets/LAW.md) to each pair across N copies. These even operations commute across pairs and the corrected means are exact also away from the center. Hence the limiting N-scaled trace cost of the difference divided by h is

    C=2[w(h)+w(0)/m]/h².

There are N trials, with 2(m+1) captured modes each. Independence is used for variance at the nominal point only.

## SR2720E · PROVED · Global comparison
By B and AG2719C the separate oracle on the entire window has optimal cost L=4w(ch)/(ch)², attained with known bath by balanced bases on TU/(√c t). For ct²≤1/2, w(ch)≥w(0)(1−ct²), since the relative decrement for b>1/2 is (2b−1)ct²/(2b). Also w(h)/w(ch)≤1/(1−ct²) by monotonicity for b≤1/2 and w(h)≤w(0) otherwise. Consequently

    C/L ≤ c²(1+1/m)/[2(1−ct²)].

Take m=4, c=21/20 and ct²≤1/20. The ratio is at most 441/608 < 0.726 for every interior b. This compares an attainable collective cost to a lower bound even with free separate calibration. The nominal b enters the scale h, not the packet construction.

## SR2720F · PROVED · Scope of the limit
By increasing m, taking c down to one and choosing t sufficiently small at each stage, the ratio to the oracle tends to 1/2 uniformly by E and the reverse bound w(h)/w(ch)≥1/c from linearity. The collective oracle itself costs L/2 by the same spectator reduction and MP2718D. These are sequential limits after local asymptotics. Absolute costs may diverge as t shrinks. This does not prove a hardware gain, solve the stationary efficient projection for arbitrary given packets or control a nonwhite nominal sea.

## SR2720G · NUMERICAL · Control
[Rational checks](checks/) test the bound and high/low compression identities. B–F DERIVED, priority open.
