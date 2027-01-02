# Learning Pauli blocking without a herald record
## Record check
[Comparison](bibliography/), [SC2636](../phase-2636-source-calibration/LAW.md), [PW2634](../phase-2634-packet-windows/LAW.md). Reopen 2636-5 for unknown blocking. Priority open.

## BB2637A · CONDITIONAL · Contract
Use SC2636 with unknown gauge invariant quasifree occupation. On the incident band assume known bounds 0<l≤L≤1 and Lip L≤K. The screen and controlled interaction satisfy the same uniform bounds as before. Count N accepted trials including standards and off. No acceptance frequencies. Write z,y for the first two real normalized Dirichlet sines. Set c=〈z,Lz〉 and R=L/c. Only R is needed. All calibration shots are independent of the contaminated target.

## BB2637B · PROVED · Visible denominator
For any fixed output event E on the aperture and real coordinates f=Xz+Yy+Zu with arbitrary unit u, the accepted probability is P_E/Q. Here Q=〈f,Rf〉 and P_E is the unnormalized positive quadratic expectation divided by c, including the off contribution. Both are real homogeneous quadratics by PW2634A, with 0≤P_E≤Q and uniformly bounded coefficients. Q is irreducible over the reals even for dependent u. Its restriction to Z=0 is positive definite and cannot be a product of real linear forms.

There is a finite family of events for which at least one P_E restricted to Z=0 has uniformly positive coefficient distance from the line through restricted Q. Indeed take a closed time interval with interior inside one window. The normalized diagonal kernels

    |Fourier(Lf)(t)|² / 〈f,Lf〉

cannot agree there for all unit real combinations of z,y. Otherwise real analyticity extends agreement to time zero where evaluation is a real linear functional up to normalization, nonzero on positive z but zero on another direction. The maximum difference from z over directions and times is continuous in L in uniform norm and therefore has positive minimum on the compact Lipschitz class. Uniform continuity permits a fixed finite time grid. By SC2636B the corresponding single-bin excess differs from b D(t,t) times this kernel by O(b²) uniformly. Choose fixed b sufficiently small. The bounded linear recovery of bin occupations from DI2635 features then forces a fixed contrast in some output event, since off cancels. This implies the claimed coefficient separation by Q≥l on unit anchor directions. For a design requiring no knowledge of these existence constants use the first ceil(log H) grid levels indexed by integer j=1,...,ceil(log H), with j equally spaced interior centers and width b₀/j for fixed sufficiently small geometric b₀. This includes a sufficiently fine fixed grid eventually and costs O(log² H) settings.

## BB2637C · PROVED · Stable spectral sampling
Partition the band into J=ceil(H^(1/12)) cells of width w=2/J, H=min(N,1/ε). In each take u the normalized first cell sine extended by zero. Program normalized z+t y+s u at five equally spaced values each in [−a,a] and [−aw,aw] respectively. For small fixed a>0 the derivative norm after normalization is at most (π/2+aπ+aπ)/(1−a−aw)<M for large H. Use half the shots split equally up to rounding across these probes and B's events. Expected maximum raw frequency error δ is O(J log² H/√N) by summing variances.

Per cell fit common Q' and event quadratics P'_E with bounded coefficients, Q'(1,0,0)=1, minimizing maximum absolute residual P'_E−frequency times Q' on this grid. Use a fixed box containing truth and measurable H^−1 approximate minimization as in SC2636. Then P'_E Q−P_E Q' has grid values O(δ+H^−1). Tensor interpolation at five fixed scaled nodes per axis bounds every coefficient by C w^−4(δ+H^−1) after undoing the scaling, since total degree is four and X is restored by homogeneity.

For the separated event the linear map

    (A,B) ↦ A Q − P_E B,    B(1,0,0)=0

on pairs of homogeneous quadratics is injective. Irreducibility and separation force Q to divide B, hence B=0 and A=0. The least singular value stays positive uniformly by compactness of the bounded closed coefficient set with the anchor lower bound and separation. Apply to the fitted differences. Thus the fitted Z² coefficient estimates the cell average of R weighted by |u|². Its bias relative to any point in the cell is ≤Kw/l. Fit a Lipschitz function S in [l,1/l] with slope bound K/l by minimizing maximum discrepancy at cell centers and linearly interpolating with constant end extensions. True center values are feasible. Consequently

    E ||S−R||∞ ≤ C(w+w^−4(J log² H/√N+H^−1)) = O(H^−1/12 log² H).

## BB2637D · NUMERICAL · Control
[Exact check](checks/) verifies full column rank on a dependent third direction and loss of rank at constant response. No estimate of experimental constants.

## BB2637E · PROVED · Packet risk
Condition on S. Run SC2636 on remaining trials with effective scale G=H^(1/8) in every design parameter, using S for L. To see why this works, first use the ideal R in the equations. Multiplying the SC2636B weights by 1/c changes both sides to the R convention (the kernel scales quadratically, the normalization linearly). Enlarge the ball by 1/l. For e=||S−R||∞ replacing R by S changes each raw weighted probability by O(e) and each bounded-vector kernel by O(e) by Cauchy–Schwarz. Synthetic rows therefore cost at most O(G^(2/7)e) extra, uniformly over fitted weights. This has expectation o(G^−1/8). The ideal prediction error on the actual tapered probes is still O(G^−1/8).

For clarity, the moment subspace now uses S times polynomials. For a unit vector orthogonal to it, restricted Fourier evaluations of R times that vector cost O(A^m/m!+e) by subtracting S. The same estimate holds in aperture norm. Thus SC2636E applies to the ideal R residual with only O(e) extra compression error. Pilot smoothness holds by the bounds on S. After division by bin width the expected node error for RρR/Tr(Rρ) is O(polylog(G) G^−1/16), including signal contamination since ε≤1/H. The kernel has uniformly bounded trace and time moment by the product rule. PW2634E interpolation and compression with scale G give O(log log G/log G) trace error. Invert with S instead of R and normalize. The additional error is O(e) since the inverse multipliers are uniformly bounded and the ideal pre-normalization trace is bounded below. Equivalently minimize trace discrepancy over the compact incident class mapped by S, using the true target as comparator to avoid unstable normalization of noisy matrices.

The PW2634C lower bound already holds for a fixed background, with identical standard laws. Hence the minimax expected half trace error is Θ(log log H/log H) even without a known occupation profile or success statistics. This is an order statement, not a shot-count guarantee.

## BB2637F · NO-GO · Constant response
If all calibration effects have P_E=p_E Q, every positive admissible denominator with numerators p_E times that denominator gives the same data. A channel replacing all outputs by a fixed state realizes this for distinct blocking profiles if the class permits them. This counterexample drops the transmission floor. It does not establish absolute-scale ambiguity for the retained channel class.
