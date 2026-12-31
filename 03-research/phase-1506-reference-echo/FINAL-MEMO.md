# CLOSED · Reference memory under bounded coupling and irreversible pinching
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1505-4 for the four protected modes d with exactly two electrons on the ideal branch. Test storage only, after private preparation masks and before readout. Preserve the continuum, comparator and trusted resources of [1505](../phase-1505-coherent-budget/FINAL-MEMO.md). All extra noise is independent of the current keys and line bath conditional on prior history. The finite group, thresholds and exchange converse are post-design. Distinguish bounded Hamiltonian storage from the separate Markov model below.

## RE1506A · PROVED · Which errors matter to the mean
Let Λ be a trace-preserving channel confined to the two-electron reference sector, independent of collection. Put F_ij=d_i†d_j for distinct i,j, and let W be their complex span in Hilbert–Schmidt operator space. They are orthogonal with squared norm two (each has two nonzero word transitions). Write P_W for orthogonal projection. With exchange T of 1499 A and ideal source, the unnormalized readout coefficient is

    E[T/4]=t tr(P_W Λ* P_W)/12,

where Λ* acts on operators and the trace is a superoperator trace. To see this, the input is the normalized equal pair-order sum or, in signal-first order, the maximally entangled complementary word sum with the reordering signs. The transpose of c_i†c_j through this pairing is −F_ji: replacing j by i has the opposite signed matrix element to the reverse hop on the complementary word after the reordering signs (all cases checked in the script). The corresponding term of T is −b_i†b_j F_ji. On pulling back b_i†b_j the signal term is t c_i†c_j. Mixed terms vanish by gauge invariance. The bath-only term drops out after the independent 1471 frame average kills off-diagonal bath coherences. Thus each term contributes t tr(F_ij Λ*(F_ji))/6 before division by four. The formula follows.

For static phases φ_j the multiplier is (|Σ exp(iφ_j)|²−4)/12. A common phase disappears. Equal populations at phases 0 and π yield −1/3. The exchange mean alone cannot separate t from an unknown differential phase, since the multiplier varies continuously from 1 to −1/3. This is not a full-record collision.

## RE1506B · PROVED · Smooth passive averaging of an interacting register
In the bath interaction picture let the residual angular Hamiltonian on the six-dimensional reference sector tensor a possibly infinite memory be bounded self-adjoint H(s), norm ≤A and norm Lipschitz constant B over duration Δ. The unknown may include two-body terms and system-bath coupling. The bath-only free propagator has been removed. No assumption of commuting H(s). A single four-cycle as in 193 need not average general errors: a traceless Hermitian matrix diagonal in the pulse generator eigenbasis commutes with that entire path and may have nonscalar second quantization.

Use signed permutations of four modes modulo global minus. The two generators act on positive labels as

    A₁=(2,3,1,−4),   A₂=(2,4,3,1).

Here the tuples give signed images, not cycle notation. The [enumeration](checks/) closes their 96 projective elements and verifies on all 36 matrix units that the exterior-square average is X ↦ tr(X) I/6. Global minus acts trivially on this sector. The same identity holds entrywise on operator-valued matrices. Follow the [generated tour](experiments/) using each left generator edge once from each vertex, ending at identity modulo sign. Each generator uses the same pulse at every occurrence: for a Hermitian logarithm G with exp(−iG)=A_j and norm ≤π, apply 2G sin²(πs/w)/w in local pulse time. Retrace all 192 pulses in reverse order with opposite sign. This returns exactly to identity, including the one-body phase. In R cycles set ℓ=Δ/R, w=ℓ/384. The required one-body peak and slew are bounded by 2π/w and 2π²/w². This is a sufficient construction, not a minimal pulse count.

Freeze H at the cycle midpoint. In the toggling frame the partial pulse from vertex V has propagator U_j(s)V in the two-electron representation. Averaging the conjugated frozen Hamiltonian over starting vertices at each generator and each pulse time yields the bath-only operator H_b=tr_ref(H)/6. Thus the first ordered integral is ℓ I⊗H_b even with noise during the pulses. The toggling path is symmetric on reversal. Reversing and reflecting the two times makes the second ordered integral half the square of the first. Compare to the constant bath-only evolution. Each third-order integral remainder has norm ≤(Aℓ)^3/6 by iterating the evolution equation with a unitary final factor. Restoring time dependence costs at most Bℓ²/4 by integrating distance from the midpoint. Telescoping gives a joint operator norm distance from identity times a bath unitary of at most

    e=(AΔ)^3/(3R²)+BΔ²/(4R).

The factor 1/3 includes both remainders, unlike a trace-centered scalar echo. For a purely reference Hamiltonian centered to zero trace the bath-only remainder vanishes and 1/6 suffices.

## RE1506C · CONDITIONAL · A finite comparison
Storage commutes with the independent signal channel. On the intended input component of 1505 A it can be deferred to just before spectral readout. Purify the extra memory and compare with the bath-only propagator. Conditional on each ideal score eigenspace the error amplitude outside the correct score is ≤e+r by telescoping with readout error r. The pre-mask preparation failure p² remains an arbitrary branch. Thus the entire 1505 risk argument holds with

    δ=p²+(r+e)².

The independence premise matters: this argument does not assume every correlated memory can be deferred. At AΔ≤.1, BΔ²≤.001, R=1 the joint bound gives e≤7/12000. Taking p,r≤.0025 gives δ<.004². This suffices for the 90000 versus 100000 comparison if the echo fits inside the already priced delay, with required peak and slew, and the total time condition of 1505 D holds. Otherwise the extra time must be added. Uncontrolled pulse errors beyond H must be separately bounded. Idle time, rise, feedback and readout are not free. No lab feasibility is inferred.

## RE1506D · PROVED · An irreversible obstruction and sharp mean retention
In a separate model let the register undergo independent Poisson events at rate γ(s) that completely pinch the six occupation words. This is the generator γ(s)(pinch−identity), as follows by conditioning on zero or one event in a short interval. Permit passive one-body controls, with known net unitary undone. Events are unobserved. Write Γ=∫γ. On the 15-dimensional traceless one-body operator subspace of the two-electron sector, conjugating by a passive rotation rotates that space unitarily. Pinching is an orthogonal projection of rank three there: the off-diagonal hops vanish and the four occupations have one scalar sum. In the control frame each event is a conjugate projection. With no event the channel is identity, with any positive number it is a product of contractions of rank at most three on this subspace. By A its exchange multiplier on the latter trajectories is at most 3/12, since the compressed product has at most three nonzero singular values each ≤1. Consequently

    E[T/4]/t ≤ 1/4 + (3/4) exp(−Γ).

Equality holds with a fixed four-port Fourier encoder before the noisy interval and its inverse after. Its rotated diagonal traceless one-body subspace lies entirely inside W because all matrix entries have modulus 1/2 and the diagonal averages to zero. Every nonempty event sequence then gives the same rank-three projector in W. This attainment assumes noiseless boundary rotations. Without encoding, one event removes W entirely and retention is exp(−Γ). No arbitrarily rapid passive switching restores the clean mean for Γ>0. This is a statement about one exchange statistic, not a universal bound on information. The Markov generator is not covered by B's bounded smooth Hamiltonian premise.

## Decision
A noncommuting bounded memory can be isolated within the specified timing window. Irreversible pinching has an exact passive-control ceiling for the raw mean. The natural next test is whether the full spectral record recovers information that this mean loses, with Γ unknown and calibration included. No priority or global closure claim.
