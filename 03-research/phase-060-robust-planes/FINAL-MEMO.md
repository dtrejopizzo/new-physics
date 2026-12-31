# CLOSED · A common direction for two-mode access

## Record check

[Design](DESIGN.md), [search](bibliography/), [G1–3](../phase-004-global-modes/GLOBAL-THEOREM.md), [FRC1–3](../phase-059-fixed-reader/FINAL-MEMO.md). Reopen 059-2 with both columns free. Post-design generalization removes stationarity, ordering and compactness of the nuisance family. The cancellation example tests that extension.

## RPC1 — PROVED · Robust alternative

On a complex separable one-particle space fix orthonormal e,v, P their plane projection, Q its complement and a conjugation J exchanging e,v. Use any nonempty family of gauge-invariant quasifree covariance pairs
$$
 K_\pm=C\pm d(P_e-P_v)/2,\qquad 0\le K_\pm\le I,\quad JCJ=C
$$
with fixed d>0. Uniform vacuum transmission 0<η≤1 and equal priors are known. Set r=QCv, so QCe=Jr. Define s as the norm distance from zero to the closed convex hull of all r, in the real Hilbert geometry. This number is invariant under simultaneous unitary transport. Let f₂ and f₀ be optimal worst-case signed decision advantages divided by ηd for fixed planes and fixed binary effects, respectively unrestricted and retaining e or v. Success is (1+ηd f)/2. No switching between planes.

Then both optima are attained and
$$
 s=0\Rightarrow f_2=f_0=1,\qquad
 s>0\Rightarrow 1+\frac{\eta s^2}{1+s^2}\le f_0<f_2\le1+\sqrt2\eta s .
$$
The strict middle comparison is between worst cases. It need not hold relative to every background's separately optimized reader. For 058–059, s>0 by compactness and convexity of the residual family and conjugation. For faithful reference backgrounds differing from C only on P, MDA2 characterizes each individual zero. The robust condition additionally tests cancellation between backgrounds.

### Decoder and threshold

As in G1, diagonalize the plane compression of P_e−P_v with eigenvalues t,−u. This basis is independent of C. All binary effects reduce to fixed randomized word decisions since the state difference is diagonal there. In units ηd the differences for 11,10,01,00 are j,t−j,−u−j,j−t+u with −u≤j≤t. Include 10, exclude 01. The remaining two decisions interpolate the four signed scores t,u,t−j,u+j. For probabilities p,q on 11 and 00 the score is t−j+(p+q)j+q(u−t). At fixed sum take q at the favorable endpoint, independent of C. This interpolates one of the last two scores with a constant ≤1. Thus above one a single branch suffices even for worst-case optimization. Applying J to the plane exchanges the last two branches simultaneously for every C. The fixed word 10 suffices after this choice. Singular projections onto P cannot exceed one by G1.

Write the plane as the graph of columns h,k in Q above e,v and M their Gram matrix. Put L=QCQ restricted to Q. By the algebra of G2, for normalized word score F=t−j and f≥1,
$$
 \det(I+M)(F-f)=1-f+2\eta\operatorname{Re}(\langle Jr,h\rangle-\langle r,k\rangle)
 -\langle h,(fI-\eta L)h\rangle-\langle k,((f-1)I+\eta L)k\rangle-p_f(M).
$$
Here p_f is f det M plus half the difference between 2+tr M and the square root of (2+tr M)²−4|M₁₂|². It is increasing in positive matrix order by the derivative proof in G3 and lies between zero and f‖h‖²‖k‖². The original numerical efficiency plays no role in those identities.

At f=1 drop both nonpositive quadratic terms and the penalty. Average this inequality over finite convex combinations of backgrounds with residual average tending to the nearest hull vector r₀. This bounds the infimum by the same linear expression with r₀. Since det(I+M)≥1+tr M and 2√x≤1+x the upper bound follows. Averaging signed scores does not require a quasifree mixture. The plane itself guarantees one by reading e alone. The nearest vector exists since the parallelogram identity makes any norm-minimizing sequence in the closed convex hull Cauchy. Its segment derivative gives Re⟨r₀,r⟩≥s² throughout. Taking h=0,k=−r₀ yields the claimed lower bound by FRC1.

### Attainment

For either class maximize the infimum over C of the displayed right side at fixed f>1. Each right side is weakly upper semicontinuous on bounded sequences. Indeed the two positive quadratic penalties are weakly lower semicontinuous, and on any subsequence realizing a limiting penalty one can extract converging Gram matrices whose limit dominates the weak limit Gram matrix by lower semicontinuity of every column combination. Apply G3 monotonicity. Taking the infimum preserves the upper bound on the limsup by testing each C separately. Coercivity is uniform since both quadratic operators dominate (f−1)I and r is bounded by one. Weak subsequence compactness on bounded Hilbert balls gives attainment, also on the union h=0 or k=0. On compact subintervals above one the maximizing columns stay uniformly bounded, giving local Lipschitz continuity in f since slopes are −det(I+M)≤−1. The maximum decreases strictly and becomes negative for large f by the same quadratic bound. For s>0 it is positive just above one by the explicit trial. Its unique zero therefore gives the attained optimal score in each class. For s=0 the plane already attains the upper bound.

### Strict gain

At f=f₀>1 suppose a maximizing retained graph has h=0 and ‖k‖²=N. Its threshold expression is nonnegative for every C. Add h=ε Jr₀. The increase is at least
$$
 s^2[2\eta\epsilon-f_0(1+N)\epsilon^2]
$$
uniformly by the penalty upper bound and L≥0. For retained v use k=−εr₀ instead, N=‖h‖² and (f₀−1)I+ηL≤f₀I. Taking ε=η/[f₀(1+N)] yields
$$
 f_2-f_0\ge\frac{\eta^2s^2}{f_0(1+N)^2(1+\epsilon^2s^2)}>0
$$
by the determinant upper bound. No optimal plane contains an individually optimal mode.

## RPC2 — PROVED · Individual modular leakage can cancel

Use three orthogonal modes e,v,w and conjugation exchanging e and v and fixing w. Take two midpoints I/2 plus or minus c times the sum of the outer product of w with e+v and its adjoint. Fix d=1/2,c=1/10. All alternatives are strictly positive contractions since √2 c+d/2<1/2. Each midpoint is a faithful reference with nonzero residual ±cw and hence noninvariant signal plane by [MDA2](../phase-052-modular-access/FINAL-MEMO.md). Yet s=0. Even random switching among fixed pairs with the setting recorded cannot beat one here, since averaging the two backgrounds cancels the linear j dependence for every fixed decision and gives the scalar midpoint score at most one. This example lies outside the ordered family.

## Decision

060-1 and 060-2 isolate a common orientation as the operational requirement for uniform improvement. The result is restricted to a fixed binary contrast, a shared conjugation and two modes. Next test which part survives when higher correlations are allowed while all one-body covariances remain fixed.
