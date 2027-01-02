# Phase retention versus dimension on a shared record
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LD2563](../phase-2563-loop-dimension/LAW.md), [GC2564](../phase-2564-grid-cost/LAW.md), [SB2550](../phase-2550-shared-bell-record/LAW.md). Replace known-arm calibration with an unmarked continuous input. This is a different record from the Bell settings.

## SG2565A · CONDITIONAL · Interface
On one fixed decoded pair take twice the lower-left path coherence x=v exp(iφ), 0<v≤1, independent of fresh mediator and settings. Count symmetric setting-independent loss as a zero-mean fair replacement bit, absorbing its survival into v. Require trusted common phase axes, fixed preparation across shots, and the controlled commutator of LD2563 with private uniform grid. Read spectator occupation r and path Pauli X or Y, rotating the analyzer by arg(z^(ab)) for r=1. The two readouts commute for fixed settings. Equivalently prepare r deterministically in each stratum, since r is conserved and measured diagonally. This permits balanced fixed quotas. Retain r and analyzer but pool grid labels after correction. No inference about phase intrinsic to a packet without a calibrated reference.

## SG2565B · PROVED · Identifiability
In branch zero the loop cancels. In branch one only the marked path applies C, so its off-diagonal amplitude is multiplied by Tr(ρC). Therefore the two complex means reconstructed from the real and imaginary settings are

    x, y=xw,     w=mean_ab z^(−ab) Tr(ρ C_ab).

They identify φ modulo 2π and the complex response w=y/x even with unknown v. At v=0 the entire pooled record is blind. LD2563C gives d≥m max(0,Re w)² and in fact d≥m|w|² since its projection proof bounds absolute inner products too. Hence a dimension lower certificate can be obtained without a separate phase standard for w. Unknown relative analyzer offsets rotate w and preserve only its modulus.

## SG2565C · PROVED · Local information
For known w, at a nominal φ choose each analyzer perpendicular to its nominal complex mean (arbitrary for zero). The Bernoulli means vanish and derivatives are v and v|w|. With equal branch weights the per-shot Fisher information is v²(1+|w|²)/2. This is optimal among branch-tagged equatorial analyzers: at angle offset u and modulus q the information q² sin²u/(1−q² cos²u)≤q² at regular settings, attained at quadrature. Unknown v has zero score there. No collective optimality is claimed.

If w is an unrestricted unknown interior complex nuisance, then (v,φ,y) are local coordinates. The second branch is independent of φ at fixed y. Equivalently δw=−iw δφ cancels its phase derivative. Thus even the best regular local equatorial design with equal weights has efficient information at most v²/2, approached by placing almost all branch-zero axes at quadrature and a positive vanishing fraction radially to identify v (0<v<1), with both axes on branch one. At nominal quadrature the phase and radial scores occupy disjoint settings. This is a local design supremum, not a finite-sample attainment. The ambiguity is physical even at fixed dimension m=4. Use exponents 0 through 3, V the cyclic forward shift, input basis zero and diagonal U with U_00=1 and U_{−b,−b}=z^(−b) exp(−it_b) for b=1,2,3. The corrected response is (1+Σ_b f(t_b))/4 with f(t)=Σ_{a=0}^3 exp(iat)/4. At t_1=0, t_2=π/2 the derivatives f'(0)=3i/2 and f'(π/2)=(1−i)/2 span the plane. The inverse function theorem gives an open response patch. Taking t_2 arbitrarily small and nonzero also works since Re f''(0)=−14/4. Thus the ambiguity persists arbitrarily close to perfect dimension scores, without asserting regularity at the boundary itself.

## SG2565D · NUMERICAL · Joint confidence
Take n=25000 independent decoded events per branch and axis. Denote empirical complex means by X,Y. Each component of X deviates by .026 with probability at most 2 exp(−n·.026²/2), and each component of Y−X deviates by .036 with probability at most 2 exp(−n·.036²/4) by bounded independent sums. Joint failure <.0021. On success |X−x|≤.037 and |(Y−X)−(y−x)|≤.051. For |X|>.037 the angular error is at most asin(.037/|X|) by disk tangency and

    Re w ≥ 1 − (|Y−X|+.051)/(|X|−.037).

For m=4, v≥.90 and w=1, on that event |X|≥.863 and |Y−X|≤.051. Hence Re w>.876>√(.75), forcing at least four levels, and angular error <.044 rad. This is 100000 decoded events, not incident bundles. No GC2564 control error allowance or herald yield is included.

## SG2565E · NO-GO · Dimension as gain
The m-clock attains w=1 for any m, yet it only ties direct path quadrature at v². An identity loop with no correction and one-dimensional mediator also attains v². Even fixing the corrected protocol, U=V=I gives w=1/m by character orthogonality in any ambient dimension. Thus neither an increase beyond direct phase information nor high performance from ambient dimension follows. The certificate measures retention in this protocol.

## SG2565F · NUMERICAL · Replay
[Control](checks/control.py) checks confidence and separation by rational arithmetic. No measured data.
