# CLOSED · A variance certificate for lost binary information

## Record check

See [design](DESIGN.md), [screen](bibliography/) and [PW3–4](../phase-045-positive-witness/FINAL-MEMO.md). An independent internal review checked CG1, PW1, PW3 and RS1 and proposed the common spectator construction below. A separate review checked ST1–3 and TL1–3. In TL2 the sector masses are average masses. Finite q gives strictly sublinear exponents only. Neither review is external peer review.

## TVB1 — PROVED

Let D be the difference of two states on a unital C*-algebra, $V=\|D\|/2$, E a projection and $v=D(E)$. Define $C_E=\sup |D(J)|$ over contractions $J=EJ(1-E)$. Then
$$
 v^2+C_E^2\le V^2 .
$$
More precisely, let $D=Y-Z$ be its Jordan decomposition and assume $V>0$. The two positive parts have mass V since $D(1)=0$. Put $p=Y(E)/V$, $q=Z(E)/V$. For each J the Gram inequality on $E,J$ in the state $Y/V$ gives $|Y(J)|/V\le\sqrt{p(1-p)}$ since $EJ=J$ and $J^*J\le1-E$. Likewise for Z. Consequently
$$
 C_E/V\le\sqrt{\mathrm{Var}_{Y/V}E}+\sqrt{\mathrm{Var}_{Z/V}E}
 \le \sqrt{1-(p-q)^2}.
$$
For the last inequality apply Cauchy–Schwarz to $(\sqrt p,\sqrt{1-q})$ and $(\sqrt{1-p},\sqrt q)$. Since $v=V(p-q)$ this proves the claim. The zero case is immediate. For an attaining J equality requires equality in both Gram bounds (including any relevant slack in the contraction), opposite phases of the nonzero contributions, and proportionality in the last Cauchy–Schwarz bound. Equivalently for the last step $p+q=1$ unless a vector is zero, which also implies that sum. These preparations are the normalized positive parts of the signed decision problem, not generally the incident states. If D has a maximizing projection, these are the normalized optimal residuals of PW1, since equality forces Y and Z to be supported on its two opposite outcomes by positivity.

A direct operational proof avoids any decomposition theorem. Phase J so $D(J)$ is nonnegative real. The self-adjoint contractions $U=2E-I$ and $X=J+J^*$ anticommute and $X^2\le I$. Hence $(aU+bX)^2\le I$ for real $a^2+b^2=1$. The effect $(I+aU+bX)/2$ scores $av+b|D(J)|$. Maximizing over the circle gives the claimed disk and a constructive improved decision if $D(J)\ne0$ and $v\ge0$. In fact the pair of unbiased binary marginals with observables $aU,bX$ is jointly measurable throughout the disk via effects $(I+saU+tbX)/4$. On a qubit with U and X Pauli matrices this is exactly the [SG2](../phase-041-signal-geometry/FINAL-MEMO.md) frontier.

Sharpness holds at every disk boundary point. Use $E=|0\rangle\langle0|$, $J=|0\rangle\langle1|$, and states $(I\pm V(\cos\theta\,U+\sin\theta\,X))/2$ for $0<V\le1$. Their difference gives $v=V\cos\theta$, $C_E=V|\sin\theta|$. For $V<1$ one can also add a common sufficiently small Bloch component perpendicular to the displayed direction to make the input states noncommuting without changing D.

## TVB2 — PROVED · Two columns, one spectator

Use the [PW3](../phase-045-positive-witness/FINAL-MEMO.md) convention with $E=n_e(1-n_v)$ and $B=(I-P)CP$. For the same unit spectator w take
$$
 J_v=n_e a_w^*a_v,\qquad J_e=(1-n_v)a_e^*a_w.
$$
Both have the required corner. Their initial supports have e occupied and empty respectively. Their final supports have w occupied and empty respectively. These assertions follow by multiplying the occupation projections using CAR, and remain true with unmeasured modes present. Thus a sum with arbitrary separate unit phases is a contraction. Phase-aligning the two signed expectations and using PW3 gives
$$
 V^2-V_S^2\ \ge\ \eta^4 d^2\sup_{\|w\|=1, w\perp S}
 (|\langle w,Be\rangle|+|\langle w,Bv\rangle|)^2
 =\eta^4 d^2(\|B\|_{HS}^2+2|\langle Be,Bv\rangle|).
$$
Maximize the norm of $Be+e^{i\phi}Bv$ over phase and take w along that sum. If the complement is trivial take zero. The enhancement depends on overlap, so the sum of separate squared column norms need not exhaust this witness. No optimality for all possible corner operators is claimed. If B vanishes the common spectator slice gives equality at zero loss. Otherwise a two-counter improvement separately follows by the PW3 rotations. The stronger numerical bound here concerns full access. The combined effect can already be formed in the algebra of three modes and preserves charge, but it need not be a two-counter measurement.

## TVB3 — PROVED · Angular and recovery consequence

At fixed w phase each of the two settings separately to maximize the real cross term. Let $A_y$ be the absolute change in signed 10-word advantage between opposite angles $\pm t$ in PW4. Then $A_y=2|\sin 2t|\,|D(J_y)|$ for those phases, with an upper bound by that expression for arbitrary phases. For $\sin 2t\ne0$ define $Q=(A_e+A_v)/(2|\sin 2t|)$. The common-channel worst-case recovery error from the two original quantum modes satisfies
$$
 \epsilon\ge\tfrac12(\sqrt{V_S^2+Q^2}-V_S)
$$
by TVB1 and the channel triangle inequality in [PA1](../phase-040-publication-audit/RECOVERY.md). The same witness also applies to arbitrary input states if $V_S$ is replaced inside the square root by the actual signed E score squared and the subtracted term by the true restricted optimum. Use different copies for the settings, a common spectator, calibrated rotations and fixed word decoding. This does not imply a simultaneous measurement of the two transfers. It turns two directional tests into a lower bound on reconstruction error without requiring alignment to the individual column vectors.

## Decision

Route 049-1 proves a single quantitative connection from positive preparation forms through compatible effects to a measurable obstruction to recovery. The unrestricted disk has elementary operator proofs. The priority of the combined fermionic witness and the scope of the broader synthesis are open.
