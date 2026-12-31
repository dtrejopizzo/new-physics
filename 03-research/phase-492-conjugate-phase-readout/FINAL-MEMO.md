# CLOSED · Continuous inter-lobe phase with conjugate settings

## Record check

[491-1](../phase-491-shared-tag-witness/FINAL-MEMO.md) reopens without a binary sign restriction. [Search](bibliography/). Priority OPEN. Conjugate cycling, the phase correction 7.3, allocations and radius were selected after design. The observation model changes: auxiliary emission interferometry replaces the weak balanced score for thermal inference.

## CPR1 · PROVED · Identifiable phase fibre

Use the [STW1](../phase-491-shared-tag-witness/FINAL-MEMO.md) translated availability family with real nonnegative modulus a and block length L=.03. Impose the same cap A=1/√.0592, Lipschitz bound and .96 intensity floor. In the emitted field convention take g=a on block one and g=exp(iφ)a on block two, up to global phase. Require a zero at the join so all φ on the circle are admissible. The unknown φ is fixed. This models two phase-locked portions of a repeatable classical drive acting on a one-electron auxiliary, not a copy operation on an unknown quantum state. In the local equations the emission coefficient carries this phase and capture its conjugate. The common scalar phase cancels in products of stage couplings, so s, the real generator and the amplitude normalization depend only on a. Put R=a/√w(s) and θ(x) equal to the local phase. The emitted packet at physical time x is

    ψ_σ(x)=√(t/B) R(x) exp(iθ(x)) f_σ(ts(x)),

where σ=± selects the STW1 initial vector or its complex conjugate. Since the generator is real, f₊=f and f₋=conj(f). These are two known preparations. No conjugation of the unknown g is performed. Keep the same gain t in [r,1], r=(986/1014)², and the same envelope up to unclipped translations. Registered direct times are blind to φ.

Use a fixed actual delay d in [.03,.0301]. Every contributing ordered pair crosses the join except on null sets. Define C_σ=∫conj(ψ_σ(x−d))ψ_σ(x) dx. Then C₊=exp(iφ)Z and C₋=exp(iφ)conj(Z) with Z the positive-setting correlation at φ=0. In particular

    mean_σ exp(−iσ·7.3) C_σ = exp(iφ) Re(exp(−i7.3)Z).

The real factor has a known positive lower bound. Indeed R²≤M=A²/.9999. For contributing pairs the interval of length d omits at most L of the support, hence the action difference Δs lies in [1−LM,Md]. It follows that 6.9<15tΔs<7.7. Using the STW1 complex approximation error e=.00086, the rotated product has real part ≥1−.4²/2−2e−e². The two flat plateaus overlap under the delay for length ≥.0293, with R²≥.96 A²·.9999 on both. Multiplication by r/B with B<1.061 and mean efficiency ≥.8 gives detected contrast >.311029. Absolute arrival drops out.

In the [RDW2](../phase-490-random-delay-witness/FINAL-MEMO.md) balanced interferometer, a path phase γ gives difference mean η Re(exp(−iγ)C) plus detector imbalance. Cycle γ by an additional fair 0 or π and reverse the score in the latter case. This cancels the imbalance in expectation. For the two quadratures use commanded phases σ·7.3 plus 0 or π/2 and choose σ fairly on each attempt. Require equal mean efficiency across these choices, and a common additive phase offset δ at both delays after known phase compensation. The population complex score is U=p exp(i(φ−δ)) with p>.30. At zero delay omit the 7.3 correction. The population score is V=q exp(−iδ) with q≥.8·8/9>.71 since zero-delay overlap is release. Thus arg(U conj(V))=φ modulo 2π, even with unknown δ. Conversely equal φ does not specify the envelope. This identifies one coordinate of the statistical fibre.

## CPR2 · PROVED · Finite circular confidence and rate

Allocate 29800 fresh trials to each delayed quadrature and 9800 to each zero-delay quadrature. For independent bounded signed scores, RDW3 gives simultaneous coordinate errors ≤.020 and ≤.035 respectively except with probability at most

    4 exp(−29800·.020²/2) + 4 exp(−9800·.035²/2) < .020210.

The angle between a vector of length p and its perturbation of norm ≤h<p is ≤arcsin(h/p) by tangency. Using √2 times the coordinate errors gives respective angle bounds .10 and .08 radians. Report the circular arc of radius .18 around arg(Û conj(V̂)), declaring failure for zero vectors. The bound is uniform on the stated class.

For this phase-only encoding the fixed-confidence radius has optimal order N^(−1/2) with fixed fractions of settings. For the lower bound fix one envelope and all other parameters. A fresh single-electron output including unobserved residual modes has the form u+exp(iφ)v with orthogonal terms and ‖v‖²=p in [0,1]. This follows by partitioning the field at the join and including the phase-independent residual in u. Two phases separated by h≤π have squared overlap 1−4p(1−p)sin²(h/2)≥cos²(h/2). Even before losses, N independent copies have trace distance at most √N sin(h/2) by the two-dimensional pure-state formula and the product overlap. For classical choice of settings from history the same bound follows by multiplying conditional classical affinities ≥cos(h/2) via Cauchy–Schwarz on each effect. At h=1/√N this is ≤1/2, forcing equal-prior error ≥1/4. An estimator uniformly accurate with radius strictly below h/2 and error below 1/4 would contradict this by nearest-center testing. This converse assumes no direct drive logs and excludes coherent repeated phase queries.

## CPR3 · PROVED · One-sided thermal functional and budget

Estimate the [HTC2](../phase-466-hidden-thermal-cost/FINAL-MEMO.md) negative-frequency functional J₅(g)=∫₀^∞ |ĝ(−x)|²/(1+exp(x/5)) dx in the emitted convention, Fourier kernel exp(−2πixt). No positive/negative symmetry is invoked. This is an envelope functional, without extending the physical depletion asymptotic to a different Hamiltonian. Use the translated nominal positive trapezoids with estimated phase on the second block. Translation has no effect.

At the true phase the L¹ mismatch is ≤.06A−1/A+2A·.0003 by comparison to a flat profile, since ∫a≥1/A. Both L¹ norms sum to at most .49. The one-sided kernel is bounded in modulus by 5 log 2<3.5, giving cost error <.010079. A phase error ≤.18 affects only the two cross terms. Each nominal block has L¹ norm ≤√(L/2), giving additional cost ≤7(L/2)·.18=.0189.

For explicit evaluation let h=.0003, H=L−h. The squared transform of one nominal trapezoid is A²H² sinc²(πHx) sinc²(πhx), sinc(y)=sin(y)/y with value one at zero, by convolution of boxes. Multiply by 2+2cos(φ̂+2πLx) and the thermal weight. Use 60000 midpoint cells of width .001 on [0,60]. The integrand derivative is bounded by .06(.05+4π·.06/2) from the support and L¹ bound after shifting to [0,.06]. The integrated midpoint error is ≤60·.001 times this bound divided by four. The omitted tail is ≤exp(−12)/2 by Plancherel. Together these are below .000388. With even .001 additional arithmetic error the total is below .04. This certifies the mathematical rule, without an observed record.

Use the remaining 20400 attempts for CTS3 tags and 400 for STW2 short-delay testing. The latter still applies because same-block products lose their common phase and the adverse cross-block bound used absolute values. Require the original |δ|≤.2 for that extra witness only. It witnesses non-real emitted coherence relative to the calibrated reference, without attributing it uniquely to source or drive. The total is exactly 100000. Adding the CTS3 unsafe-selection, true-start rejection, timing and shortage ceilings, STW2 miss and CPR2 tail yields combined failure below .026398, including abstention, timing error above .000230, missed witness, phase error above .18 or thermal error above .04. The [check](checks/angle.py) and [receipt](experiments/angle.txt) give millionths rounded down for contrast, shape cost, phase cost, quadrature bound, phase risk and combined bound. This availability guarantee needs the stated shape promise. It does not inherit the earlier off-family safety claim.

## CPR4 · NO-GO · Reference drift

If the delayed setting has an unrestricted extra offset ξ, all its interference terms depend only on φ−ξ. Simultaneously shifting both by the same angle preserves both quadrature laws, the zero-delay record and direct tags. Thus those settings alone lose identification. This statement excludes the extra short-delay record. A known offset difference bounded by κ enlarges the CPR2 radius by κ. Can one eliminate an unknown delay-dependent phase using further internal controls while retaining phase information?
