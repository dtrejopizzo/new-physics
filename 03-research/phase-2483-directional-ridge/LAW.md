# Directional ridge and finite training
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [RV2482F](../phase-2482-recursive-variance/LAW.md) for one target. Use the block and Gaussian notation of [GC2480B](../phase-2480-gaussian-contraction/LAW.md). Population and empirical errors are separated.

## DR2483A · CONDITIONAL · Experiment
Keep RV2482A's unrestricted capped continuum experiment with the ordered shell, fixed informative flag, three batches, known visibility bounded below and unit efficiency. Write K=ceil(10 log log(100+N)) at s=1/4 and K=1 for fixed s>1/4. For fixed 1/4≤s<1/2 choose D comparable to
    min(N^(1/(2s+2)), (N/K)^(1/(4s+3/2))).
Thus m⁴/N≤Cε and K m³/N≤C ε² for ε=D^(−2s). We prove risk O(ε). At the endpoint the additional factor over the sequential lower bound is O(K^(1/5)). The earlier exact power for s<1/4 remains unchanged.

## DR2483B · PROVED · Directional inequality
In an occupation block let B=Σ g_i J_i with independent standard circular Gaussian entries as in GC2480B, including internal partner weights. Thus Σ J_i J_i*=I and Σ J_i* T J_i≤ρ I for ρ=3/d. Put A_i=√T J_i. The other marginal gives [tr A_i* A_j]≤ρ I by TM2481D. Set
    H=B*T B, M=H+δ I, z=B*x, v=M^(−1)z, V=v*M v,
    u=x−T Bv, R=T−T B M^(−1)B*T, δ≥ρ.
For fixed x, before any center rejection,
    E‖u‖² ≤ 6δ E V.
To prove this use F_i=J_i* u and complex divergence D F=Σ (conjugate(g_i) F_i−∂_{g_i}F_i). With density proportional to exp(−Σ|g_i|²), integration by parts makes this the adjoint of the vector of Wirtinger derivatives ∂_{bar g_i}. Commuting ∂_{bar g_i} through the divergence and integrating again yields
    E‖D F‖²=E Σ‖F_i‖²+E Σ_{i,j} ⟨∂_{bar g_j}F_i,∂_{bar g_i}F_j⟩.
All derivatives used have polynomial growth since δ>0. Differentiating Mv=z gives
    ∂_{g_j}u=−R J_j v,   ∂_{bar g_j}u=−T B M^(−1) F_j.
Thus D F=(δ I+Σ J_i* R J_i)v since B*u=δv. As 0≤R≤T its squared norm is at most 4δ V. For the crossed term put U_j=√T B M^(−1)F_j. Its absolute value is at most ρ Σ‖U_j‖² by the index regrouping of TM2481C (pair the map with the same block vector). Since ‖√T B M^(−1)‖≤1/(2√δ), this is at most Σ‖F_i‖²/4. Finally Σ‖F_i‖²=‖u‖², proving the inequality. It requires no uniform lower singular value.

## DR2483C · PROVED · A good center
Write h=x*(T+δ I)^(−1)x≤1 by xx*≤T. Then E V≤2h. Indeed x=√T f+e with ‖f‖²+‖e‖²/δ=h by taking f=√T y, e=δy, y=(T+δ I)^(−1)x. Apply squared triangle and E BB*=I. With fixed positive probability simultaneously
    c h≤V≤C h,   ‖u‖²≤Cδ h,   ‖z‖²≥c‖x‖².
For the lower bound test the quotient for V at B*y. The numerator before squaring has mean h and variance Σ_{i,j}|y*J_i J_j*x|². Instead of bounding this variance, use the real part W of y*BB*x. Its second moment is O(h²): write x=Ty+δy and use GC2480B to bound E|y*(BB*−I)Ty|² by ρ‖y‖² y*Ty≤h². The δ term has second moment ≤2δ²‖y‖⁴ by Gaussian fourth moments. Thus Pr(W≥h/2)≥c by Cauchy applied above h/2. The denominator has mean E‖√T BB*y‖²+δ‖y‖²≤2h by GC2480B. Markov and the scalar lower tail for ‖z‖² in GC2480C allow all failures to be smaller than c/10 by adjusting constants, including B's residual event. Take a sufficiently large fixed center norm cutoff instead of 64. The case h=0 costs zero.
Also require
    ‖T B M^(−1)‖² ≤ C(1+log(2m)/(dδ)).
To see this use RV2482D's high Gram and compressed tail events with cutoff τ=C₀ log(2m)/d and failure arbitrarily small. For any y', the high part of √T y' has norm bounded by a constant times ‖B*√T y'‖+√τ‖y'‖ by subtracting the contracted low part. Hence T≤C(√T BB*√T+τ I). Sandwich by √T B M^(−1). The two terms are bounded by one and τ/(4δ) up to constants. Also ‖T B M^(−1)‖_F²≤tr(T)/(4δ)≤1/(4δ) without an event.

## DR2483D · PROVED · Training without a logarithmic amplification of isotropic noise
Keep GC2480D's t=d/m, w=t^(1/4), b=εw, repetitions j and order Nw/j² trials per arm. Set a=j b and δ=C₁(1/d+a) for sufficiently large C₁. Collect independent pilot fits Hhat and a positive rank-one product fit as there with errors ≤C a (indeed ≤C a/√K). Also collect K fresh independent neutral row averages H_l and one exchange average X, each with order Nw/(j² K) trials. All settings are independent of outcomes within batch two. Use Hermitian parts. For any fixed vectors f,g the centered scalar errors f*(H_l−H)g and f*(X−zz*)g have second moments ≤C a²‖f‖²‖g‖²/m by RR2465C and RF2473B with polarization, since K m²d/(Nw)≤C b². In particular applying either error to an independent vector costs at most C a² times its squared norm in mean square.
If the fitted product norm is below a sufficiently large constant times a, skip the group (on C's event this costs O(a) target mass). Otherwise the fitted unit top vector p satisfies |z*p|²≥c‖z‖²≥c'a by Rayleigh comparison. Use Xp as the right hand side. Divide by z*p only in analysis, since all updates are linear and only the output line matters. This gives z+ξ with covariance ≤C a I/m and zero mean error. Put P=Hhat+δ I. Initialize v₀=P^(−1)(z+ξ), then for l=1,...,K use
    v_l=v_{l−1}+P^(−1)[z+ξ−(H_l+δ I)v_{l−1}].
All expectations below condition on the good center and pilots. Let G=I−M P^(−1), so ‖G‖≤1/4 by enlarging C₁. Put r_l=M(v_l−v). Then
    r₀=−G z+(I−G)ξ,   r_l=G r_{l−1}+(I−G)[ξ−(H_l−H)v_{l−1}].
The deterministic part of r₀ has norm ≤C a‖v‖≤C a/√δ since V≤1 by the vacuum minor. Uniformly E‖r_l‖²≤C a. Indeed in root mean square the recursion costs at most one quarter the previous bound plus C√a+C a(1/√δ+previous bound/δ), so C₁ makes the total multiplier ≤1/2. Consequently E‖v_l‖²≤C/δ, and the bracketed innovations have uncentered second moment matrices ≤C a I/m by independence of H_l from the past. Reuse of ξ requires no independence across updates.
It follows that E‖M^(1/2)(v_K−v)‖²≤C a/δ. Moreover
    E‖T B(v_K−v)‖²≤C a.
Indeed expand the recurrence. For each stochastic term use C's Frobenius bound on T B M^(−1) followed on the right by G^k(I−G). The root mean square costs ≤C 4^(−k)√(a/(mδ)), summable since mδ≥1. The initial deterministic term costs squared ≤C(1+log(2m))16^(−K) a²/δ≤C a by the operator bound. At s=1/4 this follows by the choice of K. For s>1/4 already a/δ≤j m ε≤C log²(2D) m^(1−4s), which absorbs the logarithm with K=1. This last estimate is the only use of the uniform logarithmic cutoff.

## DR2483E · PROVED · Actual measurement risk
By Markov, D's two final errors obey their bounds up to constants with conditional probability ≥1/2. Write v'=v_K with the analytical scaling. Its M energy is O(h+a/δ) by C. When h≤C₂ a/δ the neutral column mean T Bv' misses x by squared O(a) by B–D. Otherwise |z*v'|≥V−√V O(√(a/δ))≥V/2 by choosing C₂ sufficiently large. The measured reference uses the computed vector without the analytical scaling, normalizing the wedge as in GC2480E. Multiplication by the unknown common scalar changes neither fitted line. Conditional variances in analytical scale are bounded by C j² R (h+a/δ) for both columns, R=(dm)²/(Nw). Here R≤C b and R/d≤C b² by A. Thus the small case costs O(j² b) including noise since a/δ≤1. In the large case the divided variance is ≤C j² R/h≤C j² Rδ/a≤C' j² b. A zero computed vector permits the zero estimate in the small case.
The good groups have uniformly positive probability independently conditional on the successful first fit. Skipped groups cost O(a) on the same event. Summing by first success, validating the union and joining the concurrent star estimator as in GC2480E proves A. The K averages split a fixed allocation and require no further electronic batches. Fixed small N can use the zero estimate. For s>1/4 the rate recovers the earlier two-batch star power on the combined class using three batches. This does not establish sequential optimality there or at the endpoint.

## DR2483F · NO-GO · The crossed term is signed
For two independent complex standard Gaussian coordinates put scalar fields F₁=conjugate(g₂), F₂=−conjugate(g₁). The divergence vanishes identically while EΣ|F_i|²=2. The crossed derivative sum equals −2. Thus a general nonnegative correction argument fails. B uses the specific resolvent derivative and the trace Gram bound.

## DR2483G · NUMERICAL · Controls
[Exact controls](checks/control.py) check the signed identity, a scalar resolvent recurrence and the endpoint exponent. The Gaussian estimates are analytic. Independent priority open.
