# CLOSED · A phase-invariant local information separation
## Record check
[Screen](bibliography/). Reopen [1624 A–B](../phase-1624-passive-coincidences/FINAL-MEMO.md). The carrier and neighborhood are post-design. Priority OPEN.

## IF1625A · PROVED · A physical nine-parameter experiment
Use N copies of the two-disk state of [1602 A](../phase-1602-pooled-loading/FINAL-MEMO.md). A single unknown z is drawn per train from a continuous ensemble. Slot j has z multiplied by exp(iα+ijβ) with independent uniform intercept and slope shared across the train, discarded. This is also implemented by private randomization over an arbitrary fixed affine drift. Compare Fisher information per train for
    M = E[(z⊗z)(z⊗z)*]
on the symmetric square of complex dimension two, using the real Frobenius metric on Hermitian 3 by 3 matrices. This is an ensemble experiment. For a single deterministic z the matrix has rank at most one and the nine directions would not be free.

For definiteness the center distribution is uniform on the two complex disks of radii 1/N². Vary M locally while keeping all higher balanced moments through degree N fixed. This is possible: list the independent real coordinates of each Hermitian moment E[z^⊗k (z^⊗k)*] for 2≤k≤floor(N/2), plus the constant, in normalized symmetric bases. Their integrands are linearly independent on the open set by the invertible complex linear substitution between real coordinates and z, conjugate z in the polynomial ring. Invert the finite positive Gram matrix under the center distribution to obtain bounded real dual polynomials. Add the nine duals for k=2 times parameter increments to the density relative to the center value one. Sufficiently small increments preserve positivity, mass and the required moments. The neighborhood may be extremely small. No statistical conditioning claim about this parameterization is made.

Each single-slot likelihood at the tracial source z=0 is affine, 1+Re(u* z_rot), where u is the complex Cartesian score of a conditional effect. For classical feedback multiply these factors along a fixed record. Phase averaging requires equal signed counts and equal signed sums of slot indices. Degree two is impossible with distinct slots. At degree four precisely i<j<k<l with i+l=j+k survive, with both sign choices. Higher terms have zero derivative by construction. Write Q for the number of these quartets. For direction D of unit Frobenius norm the derivative divided by the tracial record law is
    S_D = (1/8) Σ Re ⟨u_i ⊙ u_l, D (u_j ⊙ u_k)⟩,
where ⊙ is orthogonal symmetrization. The factor is 2/16. For arbitrary joint quantum readout the analogous tracial input derivative is the sum of oriented tensor matrix units with D coefficients and their adjoints. At the tracial input the squared normalized trace norm in the Hilbert-Schmidt metric is Q/128: each orientation has coefficient norm one by the isometric symmetric embedding, distinct supports and orientations are orthogonal, and each matrix unit contributes squared norm 1/4. By Cauchy on each effect this bounds classical directional Fisher information for any parameter-independent channel.

The true center density lies between (1−1/N) and 1/(1−1/N) times the tracial one, since the product eigenvalue ratios lie between (1−1/N²)^N and (1+1/N²)^N. These bounds persist under averaging and measurement. Therefore directional Fisher calculations with tracial denominators transfer by the same two factors. No Fisher information at a one-sided boundary is needed.

## IF1625B · PROVED · Adaptive passive ceiling
Start with equal known power t and vacuum noise. Use the passive class of 1624, arbitrary within-slot passive processing and classical feedback between slots in chronological order, no interslot quantum storage. Under the tracial law, conditional on history,
    E u=0,   tr E uu* ≤ 3t²/4,   E uu* ≤ (t²/2) I.
The trace is 1624 A. For the operator bound, on survival use its notation. The two score moduli are x/w,y/w. For any vector v, weighted Cauchy gives |u*v|²≤(x|v₁|²+y|v₂|²)/w because x+y≤w. Sum against w/4 and use Σ x,Σ y≤2 separately by completeness. Multiply by survival probability t². Losing the sector label cannot increase either bound by conditional Jensen.

Represent the complex tensor sum before taking its Hermitian part by Σ (u_i⊙u_l)(u_j⊙u_k)*. Its squared Frobenius norm divided by 64 bounds the sum of squared derivatives over a real orthonormal Hermitian basis. Conditional insertion of u into a symmetrized pair with an earlier vector v costs at most 5t²/8 in squared norm, since
    E||v⊙u||²=(||v||² E||u||² + E|v*u|²)/2.
This bound extends to any auxiliary tensor indices by summing in an orthonormal basis.

Group by l. Different l groups are orthogonal in expectation by the last centered score. For fixed l remove the insertion of u_l by the preceding bound applied to the entire coefficient tensor Σ u_i ⊗ conjugate(u_j⊙u_k). Now group by k. Different k are orthogonal by the same centering. Remove the conjugate u_k at the same cost. For fixed l,k the remaining sum has terms u_i ⊗ conjugate(u_j), with i determined by j. Distinct j give orthogonality and each squared norm has expectation ≤(3t²/4)² by conditioning. Thus the least Fisher eigenvalue with tracial denominators is at most
    Q (5t²/8)² (3t²/4)² / (64·9) = (25/32) F,    F=Q t⁸/2048.
This bound is not claimed sharp. Taking absolute values before grouping would lose the feedback control.

## IF1625C · PROVED · Joint attainment and occupied stream
For the complementary quadrature readout of 1623, score u is zero outside survival, otherwise a uniform choice of coordinate times a uniform quarter turn at the tracial input. Thus E uu*=t² I/2 and E uuᵀ=0. Different quartets are orthogonal by independent centering. Each symmetric pair has second moment t⁴ I/4 on the symmetric square by projection. The real part halves the second moment by circular second moments. Consequently every unit D gives E S_D²=F in vacuum.

Use [1612 A–C](../phase-1612-causal-standard/FINAL-MEMO.md) at carrier 1024/T instead of 256/T, same envelopes, thermal frequency ≤2/T and N=100000. This increases carrier requirements. The four-line incoming register has nonvacuum probability ε≤4N[(2/512)^8+exp(−256)]<10^−13 by the same fourth derivative tail and the split at 512/T. Gauge invariance separates vacuum and nonvacuum as a mixture. For passive readout reveal this mixture flag as an upper bound. On nonvacuum use the unrestricted source bound in A. Hence the least information is ≤F(25/32+16ε/t⁸)/(1−1/N), using the least vacuum direction.

For joint readout privately randomize each source rail by independent uniform phases and undo them at the corresponding output before measuring. This leaves each source contribution unchanged and dephases the incident noise register in its occupation basis, because the row for each rail contains only that incoming mode and independent vacuum ports besides the source. No phase standard for the unknown drift is used. Conditional on a noise word the tracial outputs are independent and diagonal. Use S_D with the same vacuum score labels as a statistic, including zero on other sectors. Each label has mean zero there by fair signs of the quadrature outcomes on diagonal states. Distinct quartets are orthogonal. Each term is bounded by 1/8, so the tracial second moment is at most F+εQ/64.

For each noise word the single-slot label mean at fixed z is exactly t² z_rot/4. Indeed the two-word matrix units require changing all four source occupations to see a coherence, leaving the product of four source amplitudes, and a diagonal source gives zero. Axis averaging gives the factor 1/4. Independence conditional on z, drift and noise word then gives E S_D=F tr(DM) by the quartet balance. Derivative along D equals F. Cauchy against the true score now gives least information ≥
    F (1−1/N)/(1+32ε/t⁸).
This uses moment identities rather than continuity of Fisher information in total variation.

## IF1625D · NUMERICAL · 100000 slots
[Exact arithmetic](experiments/local.txt) checks the symmetric basis Gram matrix, quartet counts and outward bounds. At t=.08 the joint least eigenvalue exceeds 68 and passive least eigenvalue is below 54. At t=.11 the corresponding bounds are 872 and 682. Using the unrounded certificates the guaranteed ratios exceed 1.275 and 1.279 respectively. These are separate bounds on a least-direction criterion, not domination along every direction.

This result concerns a local ensemble with one shared draw per train, not single-train estimation of that distribution with small relative error. It does not prove the same gap for deterministic X, unknown transmission, unbounded memory or a realized analyzer. Next compare the same invariant on physically separated finite alternatives without fixing all higher moments. All gates OPEN.
