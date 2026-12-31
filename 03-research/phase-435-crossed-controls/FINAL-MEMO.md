# CLOSED · Crossed control settings and an invisible interaction

## Record check

[434-2](../phase-434-twirled-audit/FINAL-MEMO.md) reopens with two separate controls, each permitted to affect detection. [Search](bibliography/). Priority OPEN. The arithmetic-mean estimator and phase interval centering were chosen after the population argument. No experimental records.

## XCT1 · PROVED · Two visible controls suffice under separable response

Keep the orthogonal continuum slots and seven-port FER1 receiver. Use independent uniform settings a,b in the nine-element group Z₃². Apply W_a to the signal, and prepare W_b P W_b* as reference, where P projects onto (0,1,−1)/√2. Here W_(j,k)=X^j Z^k with X the cyclic band shift and Z diagonal with entries 1,ω,ω² for ω=exp(2πi/3). These act separately on the prepared coefficients. The detector may know both commands. Since ZX=ωXZ, the ideal overlap is f_s=tr(ρ P_s) with s=b−a and P_s=W_s P W_s*. The unknown input mean ρ must be independent of the settings. These are the TWA2 projectors, so their sum is 3I, Σ f_s=3 and the centered dual is D_s=12(P_s−I/3).

For a fixed distinct physical pair e, with known nonzero signed contrast g=G cos(2πk/7) at its distance k, suppose its joint registration probability is u_e(a)v_e(b)>0. This is separability in the two commands, not necessarily independence of the two detector bits. For example, two serial acceptance stages responding to different controllers can have this form. In ideal optics the observed double-click table is

    q(a,b)=(2/49) u_e(a) v_e(b) (1−g f_{b−a}).

The geometric mean M_s of q(a,a+s) over a is C(1−g f_s), with C independent of s because translation permutes the second factor. Thus C=(Σ M_s/9)/(1−g/3). Recover all f_s and hence ρ from one positive pair table. Different pairs supply independent consistency conditions in the sense of algebraic constraints, without assuming statistical independence. Zero probabilities and setting-correlated source changes are outside this argument.

## XCT2 · PROVED · Exact population diagnostics

For positive q set L=log q, μ its grand mean, and R_a,C_b,S_s its means on a row, a column and a fixed difference respectively. Centered functions of each of a,b,s are pairwise orthogonal under uniform cell weights since each two of the three indices are independent. Thus the residual

    L(a,b)−R_a−C_b−S_{b−a}+2μ

vanishes exactly for sums of these three kinds of functions. The space has dimension 1+3·8=25 out of 81, giving 56 residual directions per edge. The [check](checks/) verifies the design rank independently. For exact ideal compatibility with edgewise factorization, require also that the normalized overlaps from XCT1 reconstruct one common positive trace-one density and that the inferred gains factor within the specified ranges. These conditions suffice for the double-click tables: divide by the predicted optical term to recover the gains. For bounds [.8,1] on each factor, write a positive rank-one gain table as U_a V_b using any pivot. Check whether the intervals [.8/U_a,1/U_a] and [V_b,V_b/.8] over all indices have a common point for the rescaling. This does not test singles or guarantee the physical mechanism. Sampling zeros make the logarithmic diagnostic unsuitable without uncertainty control.

## XCT3 · NO-GO · A joint response can pass all checks

Even recording all seven bits cannot certify absence of joint coupling. Take the first FPL3 model with ρ=I/3, independent equiprobable detector signs and port efficiencies .9±.1. Its joint gain on distinct ports is .81, separable with both factors .9, so its ideal double tables pass every diagnostic. In the FPL3 alternative use ρ'=I/3+diag(1/4000,−1/4000,0), replacing the reference index in that construction by s=b−a. The change of each overlap is at most 1/4000. The sign probability polynomial there is positive by its uniform bound. The matched single-bit and double probabilities are exactly the same at every a,b, hence all recorded probabilities coincide. The second mechanism sees the difference of the two commands and may change pair correlations accordingly. Each individual command alone averages uniformly over that difference. Thus a clean marginal check on either control does not exclude the coupling. The ambiguity concerns distinct state spectra, not an unknown overall phase.

## XCT4 · PROVED · Bounded loss at finite counts without fitting 81 logarithms

Assume iid attempts, fresh independent settings, and stationary joint gain u_e(a)v_e(b) with both factors in [.8,1] for each retained edge of distances 1 and 3. Conditional on settings and edge, gains are independent of other preparation and optical errors. Retain TWA3 bounds including reference trace distance .01, signal transformation trace distance .001, adjacent phase deviations .1 radians, delay skew .0001T and pre-loss mislabelling probability .001. Packet support and orthogonality must be maintained. No extra clicks. Use 50000 unknown and 50000 reference electrons.

Pool by s. For each e define w_e=(mean u_e)(mean v_e). The conditional mean gain at s differs from w_e by at most .01: it is a covariance of two variables in [.8,1], each of variance at most .01 by comparison with its midpoint. Use this replacement only for the ideal optical term. Its total retained probability before gains is at most 4/7+(2/7)·.278 by BIP3, so the resulting absolute probability error costs at most

    J=.01 [4/7+(2/7)·.278].

For the remaining full-line optical perturbations work first at each setting. Write z₀ for the ideal retention with gains w_e averaged over s, z for actual retention, C,B as in BIP3, e for the residual TV and label allowance of BIP2, and l for the gate loss. Using gains at most one on the optical perturbation gives

    |z−z₀| ≤ Δ = C·.021+e+l+J.

For the matrix numerator use baseline overlap f_s−.005 before the covariance replacement. The actual effective overlap lies within .016 of this baseline because state errors have either sign but contrast loss only lowers overlap. At baseline the optical pair weights are still nonnegative and their sum is bounded by the same expression used for J because the total increases with overlap. The gain replacement then costs at most BJ in scalar score. With fixed gains the constant shift vanishes under the dual. For the .016 deviation use the actual factors before averaging. Since |b_e g_e|=1−g_e/3, its scalar score cost at each s is at most .016(1+1/64)z₀: the average gain for each edge is at most w_e+.01≤(1+1/64)w_e. This step allows preparation errors to depend on both settings.

Use BIP2's z_min equal to its ideal lower bound minus the present Δ. For the first n=16000 retained labels average b_e D_s and add I/3 before density projection. On shortage report I/3. The centered dual bound, denominator correction and iid count argument of BIP2 give bias and squared risk upper bounds

    b = √12 [.016(1+1/64)(1+Δ/z_min)+B(2e+l+J)/z_min] + √(2/3) Δ/z_min,
    risk ≤ 96 B²/n + b² + 2 exp(−12).

The [receipt](experiments/crossed.txt) gives retention lower and risk upper in millionths. R=192 gives .124010 for a 399.75T gate. R=256 gives .116447. At R=128 the .140340 certificate is inconclusive. These are bounds under the factor assumption, not confidence statements from observed diagnostics. The pooled estimator can retain a small covariance bias even when the ideal population geometric inversion is exact.

## OPEN

Can an independent intervention bound precisely the component of joint gain that depends only on the control difference? Quantify its cost and test whether uncertainty in that intervention reproduces the same ambiguity.
