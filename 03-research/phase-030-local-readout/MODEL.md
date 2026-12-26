# What information fixes the optimal test at depth d?

## Record check

13 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [brief](../../01-context/RESEARCH-BRIEF.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 029-24](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md), [NP1–5](../phase-029-finite-collection/PASSIVE.md), [ND3–4](../phase-029-finite-collection/DECISION.md), [earlier kernel reduction](../phase-022-positive-kernels/FINAL-MEMO.md) and [spectral reduction G10](../phase-004-global-modes/FINAL-MEMO.md). The resource restriction is new relative to 029-17, 029-18 and 029-24. Local searches included support function, semidefinite dual, light cone, Slater, minimax, folded geometry and circuit depth. Searches on quantum state verification, local optics, semidefinite optimization, constrained measurements and adversarial verification found prior uses of spectral gaps and convex optimization. See the [source comparison](bibliography/). The finite reduction below uses standard positive-operator and minimax arguments. No priority claim.

## LD1 · Definition · Apparatus and calibration constraint

Start with a known unit target f, $F=|f\rangle\langle f|$, and one arbitrary incident electron in the signal guide. Work on the incident orbital Hilbert space with inner product linear on the right and its tensor product with arbitrary internal spectators. Fix a known contraction C to m stored modes, including all failed launches and collections in its complementary outcome. On a separate guide the independently prepared reference is collected with probability r. It can supply randomization, never coherent control of the signal. Its absence or any failed collection rejects. All orbital operations must act identically on spectators. A generalization allowing interfering particles, an uncontrolled reader register, shared entanglement or a third output for losses would require a different reduction.

In [the physical example](../phase-029-finite-collection/CAPTURE.md), C is the finite signal contraction of NP1 with interaction off. The nominal energy space is $L^2([.05,2.05],du)$, extendible to $0<u<8$ on the same incoming direction, by the stated flux change of variables. The target vanishes outside the nominal band. The empty chains, exact one-electron sectors, time and units of NC1 apply. In particular $s=\|Cf\|^2=r$ for a matched mirrored reference. The folded output at time +80 has 344 columns indexed 41 to 384, two modes each. Local edge unitaries are on one rung or two horizontal neighbors. The bypass has no relative phase and is deterministically recombined before the declared stored input. Charge this fixed routing separately. Count depths from that input, including any rotation of the sign pair. Phase shifts may be included in a gate. All gates are particle-number preserving. A depth-d setting is a product U of d disjoint layers, with identities allowed. A count has acceptance probability $a_i\in[0,1]$ on site i. A private probability law over settings permits the compact convex set
$$
 \mathcal D_d=\operatorname{conv}\{U^\dagger\operatorname{diag}(a)U\}.
$$
Classical conditioning on the independent reference, or extra randomness after counting, is included. In this finite dimension one needs at most $m^2+1$ deterministic settings by affine dependence. Indeed a mixture with more terms admits a signed dependence preserving total weight, along which one can perturb probabilities until a term vanishes. This also proves compactness by the finite product representation. Closed convexity then includes general probability mixtures.

For $0<\lambda<1$ and $A\in\mathcal D_d$ require
$$
 Q=I-r C^\dagger A C\succeq \lambda(I-F),\qquad
 \alpha=\langle f,Qf\rangle\ \text{as small as possible}.
$$
Here Q is rejection per incident and A is acceptance on stored signals. All operators are bounded on their full spaces. Every failure is charged. The inequality controls **every** orbital state, including its correlations with arbitrary internal labels. It gives a lower bound on departures and needs a separate bound on the aligned false-alarm rate. A two-packet discrimination experiment alone cannot verify it.

## LD2 · PROVED · Exact finite value and dual

Define
$$
 w=Cf,\quad K=CC^\dagger,\quad H=(1-\lambda)I+\lambda F,\quad
 B=r C H^{-1} C^\dagger=\frac{r(K-\lambda ww^\dagger)}{1-\lambda},
 \qquad L=rww^\dagger .
$$
At every fixed depth,
$$
 \boxed{1-\alpha_d=
 \max_{\substack{A\in\mathcal D_d\\ B^{1/2} A B^{1/2}\preceq I}}
        \operatorname{tr}(LA)
 =
 \min_{Z\succeq0}\left\{\operatorname{tr}Z+
      h_d(L-B^{1/2}Z B^{1/2})\right\},}
$$
where
$$
 h_d(Y)=\max_{U\text{ allowed at }d}\sum_i[(UYU^\dagger)_{ii}]_+ .
$$
The ordered data $(K,ww^\dagger,r,\mathcal D_d)$ suffice even with an infinite-dimensional input. The full matrix K can be obtained from the input Gram matrix of the 384 launch rows, followed by the finite sine propagator and masks. Specifically the negative-launch row pair with indices n and l uses the integral of $e^{i(l-n)p}$ over the admitted arc with measure $dp/(2\pi)$, since the input phases cancel and the flux Jacobian is exact. Integrate the exponential explicitly with the arc length on the diagonal. A wider input changes K even though w stays fixed. Aperture norm bounds and the full finite program are distinct ways to cover the complement.

**Proof.** Conjugate $r C^\dagger A C\preceq H$ by $H^{-1/2}$. The resulting operator is a contraction exactly when $A^{1/2} B A^{1/2}\preceq I$, by equality of the norm of a map and its adjoint. Apply the same argument once more to exchange the factors. No inverse of the transfer and no rank hypothesis on K are needed. The objective is the acceptance on f. The support function formula chooses each count independently and then maximizes the linear expression over circuits. For the dual, maximize the Lagrangian $\operatorname{tr}(LA)+\operatorname{tr}(Z[I-B^{1/2}AB^{1/2}])$ on the compact convex setting set and minimize over positive Z. The finite-dimensional convex minimax theorem applies to the bilinear part plus affine terms with one compact side. Equivalently first restrict $\operatorname{tr}Z\le M$ and let M grow. Any convergent subsequence of maximizing A at diverging M must be feasible since a violation would incur a diverging penalty and zero acceptance is available. This proves equality. The dual minimum is attained since $h_d\ge0$ and $Z=0$ costs $r\|w\|^2\le1$. It suffices to search $\operatorname{tr} Z\le1$.

**Computable characterization.** Enumerate matchings, use finite operator-norm $\epsilon$ nets of the two-mode unitaries at each layer, and allow deterministic count subsets before mixing. Nets exist by compactness and can be generated by rounding bounded two-by-two Hermitian logarithms and exponentiating. Layer error is the maximum over disjoint blocks. A telescoping sum and conjugation give effect error $\delta=2d\epsilon$ in norm. The finite convex problem has value no larger than the optimum. Conversely a rounded maximizer scaled by $1/(1+\|B\|\delta)$ is feasible, because zero belongs to the same set. The loss of value is at most $(1+\|B\|)\delta$. Finite convex weights can themselves be rounded down on a common mesh, assigning the surplus to zero. Rounding down preserves feasibility and loses at most mesh size times the number of terms. Arbitrarily accurate coefficient approximations with a slack allowance or a further scaling handle boundary eigenvalues. For instance a norm error $\eta$ in B increases $A^{1/2}BA^{1/2}$ by at most $\eta I$ for every effect. This is a convergent characterization, not a claim of efficient enumeration. No exhaustive search over 688-mode circuits was performed.

**Invariance and limitation.** A simultaneous change of coordinates on the stored output conjugates K, L, B and the admissible effect set, and leaves both expressions unchanged. The incoming coordinate change cancels in the two Gram objects. A mere permutation of modes without rewiring the gate graph need not preserve the answer. The separated examples in [LS2–LS5](SEPARATION.md) test this distinction. A difference of two preparations instead has a linear score on the same effect set, with no leakage constraint. This explains why success on one decision cannot be substituted for the other. Neither this characterization nor the [earlier two-mode result](../phase-004-global-modes/FINAL-MEMO.md) implies a common scalar uncertainty bound.

## LD3 · PROVED · A convenient full-space certificate

For the matched reference put $\chi=Cf/\sqrt s$, $s>0$. Let $A$ have eigenvector a of unit norm with eigenvalue one and other eigenvalues at most $1-\lambda$. Thus
$$
 A\preceq(1-\lambda)I+\lambda aa^\dagger,\qquad
 B\preceq\frac{s}{1-\lambda}(I-\lambda s\chi\chi^\dagger).
$$
When $a=\chi$ the two upper bounds commute, so the required contraction follows if $s(1-\lambda s)\le1-\lambda$, always true at $\lambda\le1/2$ and $s\le1$ since $(1-s)(1-\lambda-\lambda s)\ge0$. The false-alarm rate is then $1-s^2$, the minimum allowed by missed shots alone.

For an approximate direction a put $\epsilon=\|aa^\dagger-\chi\chi^\dagger\|$. In the upper bound for B replace the projector by $aa^\dagger$ plus the scalar allowance $\lambda s\epsilon I$ inside the parentheses. Congruence by $A^{1/2}$, or the equivalent test on $B^{1/2}$ using the two commuting majorants, gives the sufficient inequalities
$$
 \frac{s(1-\lambda s+\lambda s\epsilon)}{1-\lambda}\le1,\quad
 s(1+\lambda s\epsilon)\le1,\qquad
 \alpha\le1-s^2+s^2\epsilon^2 .
$$
For the last inequality use $A\succeq aa^\dagger$. The loss of reference collection provides a small amount of slack **even for an arbitrary unmeasured input complement**. For $s=1$ this particular sufficient argument would require the exact target. For $s=0$ rejection is certain. The [filter calculation](FILTER.md) uses the estimates with $\lambda=1/4$. This is distinct from the rank-one extremum in [LS1](SEPARATION.md).
