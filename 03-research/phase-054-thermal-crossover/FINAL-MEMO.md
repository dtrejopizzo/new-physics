# CLOSED · Thermal reversal of two aperture limits

## Record check

[Design](DESIGN.md), [search](bibliography/), [sharp control](../phase-053-aperture-limit/FINAL-MEMO.md), [M1](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [PA1](../phase-040-publication-audit/RECOVERY.md). Reopen 053-2 because the filling changes. The quantitative rate and iterated limits are post-design consequences.

## TC1 — PROVED · Source constraint

Use the normalized compact positive-band Pauli pair of AL1. On the line in energy coordinates take background multiplier A(E)=1/(1+exp(βE)), energy relative to the chemical potential, β finite positive inverse thermal energy. Use gauge-invariant quasifree alternatives with covariance A plus q times the corresponding orbital projector. The exact allowed range of nonnegative excess weight is
$$
 q\le \left(1+\int e^{-\beta E}|\widehat f(E)|^2 dE\right)^{-1}.
$$
Indeed the inverse square root of I−A applied to f exists on this band. Cauchy–Schwarz against the square root applied to the test vector proves sufficiency, and testing on (I−A) inverse applied to f gives necessity including saturation. The two ceilings agree. Fix 0<q≤1/2 throughout, including the sharp control. Unit weight fails at every finite β. This is an excess mean number q, not a deterministic added electron. Existence as a covariance does not certify a source circuit.

Use the same positive vacuum transmission η, one copy and equal priors. Write G for the optimal two-occupation-counter TV minus the best signal-plane TV, recomputing both on the same input at each setting. With Q the aperture, P the restricted signal-plane projection, B=(I−P)QAQP and d_Q the positive eigenvalue of the compressed covariance difference including q, PA1 sandwiches G between η³ d_Q times the squared Hilbert–Schmidt norm of B divided by four and 4η times its trace norm. The midpoint correction is supported on P. Rank two and trace zero follow as in AL1. Success increments are G/2.

## TC2 — PROVED · Fixed pulse

As the centered window expands, G converges to the strictly positive full-line two-counter gain. Indeed the restricted columns converge in norm and their Gram inverse converges by independence. Thus P converges in norm to the full signal projection P∞ by the column formula in AL1. Orthonormalizing by the positive inverse Gram square root gives converging frames. All two-mode state entries converge by the determinant rule, hence so does the optimal plane score by finite-dimensional trace norm continuity. The optimum counter score increases to the line supremum because any fixed orthonormal pair can be truncated and orthonormalized the same way, with converging word probabilities. This argument needs no optimizer.

The limiting B is (I−P∞)AP∞, with convergence even in trace norm since Q tends strongly to identity on each fixed column and the ranks of differences are bounded by four. This block cannot vanish. Otherwise the restriction of A to a nonzero finite invariant plane would have an eigenvector, impossible since each level of the strictly decreasing multiplier has Lebesgue measure zero. Thus PA1 gives a strictly positive lower bound with d_Q replaced by q times the incident d of AL1. For a flat background the block vanishes exactly. More generally the line block vanishes precisely for a reducing plane by self-adjointness. On the thermal line the one-particle modular generator is multiplication by βE on its maximal square-integrable multiplier domain, by MDA2. Energy dependence alone suffices without an aperture edge.

## TC3 — PROVED · Joint dilation

Dilate the incident pair and aperture by a≥1 as in AL2. In reference coordinates the plane and interval are fixed and the background is A(E/a). This tends strongly to half the identity by dominated convergence. Thus B tends to zero in trace norm by finite rank and G tends to zero. This is strong convergence on the tested plane, not uniform convergence on all possible counters. PA1 controls even counters moving with a.

For a finite bound let z run over two orthonormal reference plane vectors extended by zero. Put
$$
 C_z=\sqrt{\hbar/(2\pi)}\left(|z(l+)|+|z(r-)|+\int_l^r|z'(t)|dt\right).
$$
The interval endpoints are l,r. Compact incident bandwidth ensures smooth interior representatives up to both ends. Integration by parts with unitary energy transform gives absolute amplitude at most C_z/|E|. The multiplier difference from one half is bounded by the smaller of β|E|/(4a) and 1/2. Squaring the product and integrating both signs split at 2a/β gives
$$
 \|B\|_{HS}^2\le\frac{\beta}{2a}\sum_z C_z^2,\qquad
 G\le 4\eta\sqrt{\frac{\beta}{a}\sum_z C_z^2}.
$$
Here the projection kills the constant part and the trace norm is bounded by √2 times the Hilbert–Schmidt norm. This avoids assuming finite spectral variance after sharp gating. The bound is sufficient, not sharp. At fixed β the signals approach the Fermi edge. Scaling β to aβ instead preserves every score exactly by unitary transport.

## TC4 — PROVED · Noncommuting limits

Taking a to infinity first and then β to infinity gives zero. Reversing the order gives the strictly positive reference sharp-sea gain at weight q. For fixed a the plane score converges by strong convergence. To justify the counter supremum, the compressed thermal minus sharp multiplier has trace norm at most
$$
 \frac{|I|}{2\pi\hbar}\int |A(E)-1_{E<0}|dE
 =\frac{|I|\log 2}{\pi\hbar\beta}.
$$
Indeed integrate rank-one restricted plane-wave projectors against the signed multiplier difference, using the squared norm of each wave and Fourier inversion in forms. Each two-counter covariance entry changes by at most this bound after loss. The four word probabilities are determinant, two diagonal entries minus determinant, and one minus trace plus determinant. These polynomials are uniformly continuous on the compact contraction set, uniformly over counter choices. Supremum convergence follows. At sharp filling AL2 applies unchanged since q multiplies the signal difference and preserves reduction of the line midpoint. M4's nonzero residual argument depends only on the plane and background. This proves strict positivity for q>0.

## Decision

054-1 and 054-2 reject an edge-only explanation. At equal resources within each reader comparison, calibrated fixed-pulse tests can retain a positive increment at arbitrarily large apertures, whereas joint dilation at fixed thermal scale must obey TC3. A measured excess above the TC3 ceiling after uncertainty allowances would reject the joint model. It would not isolate the cause. The two dilation protocols have different energy resources. Next separate the geometric part of the thermal modular action from the source dependence and test independent calibration of the predicted contrast.
