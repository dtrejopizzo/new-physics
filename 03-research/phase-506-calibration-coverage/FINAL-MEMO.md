# CLOSED · A coverage law and the cost of blind calibration

## Record check

[505-1](../phase-505-endpoint-gauge/FINAL-MEMO.md) reopens with trusted probes. [Search](bibliography/). Priority OPEN. The coverage constraint, saturation family and collective protocol are post-design. Assume access to the same endpoint unitary on a trusted input and unrestricted measurements of its output, including any retained ancilla. This is stronger than time-resolved port counts. No energy filter follows the mask.

## COV1 · PROVED · Exact modulus on a continuum of states

Use [EPG2](../phase-505-endpoint-gauge/FINAL-MEMO.md) and let two explanations have identical masked state and input energy density. Write D for input trace distance, p for common time density, δ for relative mask phase. For a known pure calibration input (possibly with coherent tags) write r for its time density, summed over tags. Require r≥λp almost everywhere, 0<λ≤1. The masked probe overlap modulus satisfies

    F = |∫ r exp(iδ)| ≤ 1−λ + λ√(1−D²) = fλ(D).

Indeed subtract λp, apply the triangle inequality, and use the source purification in EPG2. Thus a probe output trace distance at most e implies

    D ≤ √(1−max(0,1−(1−√(1−e²))/λ)²).

This bounds the diameter of every compatible family, without any cardinality promise. With exact probe data, even r>0 almost everywhere suffices: equality in the unit-circle average forces a constant relative multiplier. Every nonzero compact-band pure probe has this property by analyticity. Uniform stability is a separate question.

The overlap bound is sharp as a supremum for every D in [0,1] at any fixed positive band of nonzero width, allowing masks up to π/2. Use EPG3 with v=D/(1+√(1−D²)) and c=va/b so the overlap is real nonnegative and exactly √(1−D²). In the coherent probe put amplitude √λ on the first source packet with tag zero and √(1−λ) on a normalized fixed band packet translated to √s with orthogonal tag one. Use the same probe for both candidates. The first component contributes the source overlap (conjugation has no effect). At √s the two masks agree and their slopes tend uniformly to zero. Dominated convergence in translated coordinates gives spectator overlap tending to one. Both input energy measures remain identical between source alternatives. The probe design establishing sharpness is allowed to depend on the candidate pair. Tracing out its tag is not part of the model.

For m independent probes and a specified pair with equal priors, optimum error is (1−√(1−F^(2m)))/2: diagonalize the difference of the pure product projectors on their span and select its positive part. Substituting fλ gives the sharp worst such pairwise error. This does not give a simultaneous estimator for an unknown family.

## COV2 · PROVED · Uniform correction with one fixed probe design

Use DLY units, envelope frequencies [−π,π], a positive carrier and a centered interval of length T≥1 containing source probability ≥1−ε. Assume a real L-Lipschitz endpoint phase there. Start with any estimate of the masked density operator of expected trace error R. This is a separate resource. Masking can broaden the spectrum, so DLY3 on the original band cannot simply be assumed to supply this estimate.

For each calibration attempt send the known normalized envelope sinc(t/T)/√T, sinc(u)=sin(πu)/(πu), with carrier removed at readout. Its support in frequency fits by Fourier transformation of a rectangle. Apply the success filter zero outside the interval and (2/π)/sinc(t/T) inside. This contraction (concavity of sine on the first quadrant) succeeds with probability 4/π², producing the unknown phase times a flat normalized amplitude. Project onto the d≥2 normalized indicators of equal cells. Write u_j for the cell average of exp(iθ), a=LT/d<1. At any point in the cell the phasor differs from u_j by at most a. Hence s²=Σ|u_j|²/d≥1−a² by averaging squared deviations. Total retention probability is ≥p₀=4(1−a²)/π². Successful outputs are identical pure vectors v_j=u_j/(√d s).

From n independent attempts retain the first m successes, m<np₀. On shortage return an arbitrary correction, charging probability ≤exp(−2n(p₀−m/n)²) by Hoeffding. Otherwise use the symmetric-space POVM with density

    binom(m+d−1,m) (|w><w|)^{⊗m}

against uniform complex unit vectors w. To verify normalization, average in the occupation basis. Independent coordinate phases kill off-diagonals. The squared moduli are uniform on the simplex by normalizing independent unit exponential variables (squared complex Gaussians). Integrating a monomial of degrees n_j gives (d−1)! ∏ n_j!/(m+d−1)! by successive beta integrals. Multiplication by the occupation multinomial gives the reciprocal dimension. Complete arbitrarily off the symmetric space.

Align the irrelevant global phase of w to v in the analysis. By the same integral E|<v,w>|²=(m+1)/(m+d). Conditional on overlap modulus t, the perpendicular direction is uniform. Thus

    E |w_j−v_j|²
      = E(1−t)² |v_j|² + E(1−t²)(1−|v_j|²)/(d−1).

Using (1−t)²≤1−t² gives d s² times this expression at most 2d/(m+d), since d s² |v_j|²≤1. Estimate each cell phasor by the phase of w_j. Scaling by √d s does not affect this operation. Nearest unit phase increases distance to a true unit phasor by at most factor two by the triangle inequality.

Undo these phases on the masked estimate, using any unit multiplier outside. For the true state, trace distance under wrong correction is at most the purification vector difference, namely the L²(p) error of the aligned multiplier. Combining the pointwise bound, Minkowski and the exterior mass gives expected trace error at most

    R + 2a + 2√(2d/(m+d)) + 2√ε + exp(−2n(p₀−m/n)²).

This is uniform in unknown p. Global phase alignment can be made on the whole line for the proof because a density matrix is invariant under it. No unknown normalization enters the implemented correction.

The [rational check](checks/probe.py) and [output](experiments/probe.txt) give an added error below .18 for LT≤1, ε≤.0001, d=64, m=32000 and n=100000. These attempts are for calibration alone. The filter, coherent memory, collective measurement and source readout are not hardware-certified.

## COV3 · PROVED · Linear aperture cost for preassigned independent probes

For fixed L>0 and fixed target above the exterior term, COV2 needs only O(T) calibration attempts: choose d proportional to T and m,n sufficiently large constant multiples of d. To test necessity, fix an orthogonal EPG3 pair with both slopes ≤L and fixed peak allowance above π/4. Translate both packets and masks together by y uniform in the middle half of the aperture. For sufficiently large T every translate meets any fixed positive leakage allowance. All source-only data of EPG2 are identical within each pair.

Let w be the relative unit multiplier rotated so its common limit at both infinities is one. Then J=∫(1−Re w) is finite: B/A differs from one by O(t^(−2)) in EPG3, so the rotated phase difference decays at that rate. For any independent preassigned probe densities r_i the expected sum over probes of 1−Re ∫r_i(t)w(t−y)dt is ≤2nJ/T by integration in y. The same bound holds over randomized designs independent of source records. For the product overlap F the inequality 1−F²≤Σ_i(1−F_i²) and 1−F_i²≤2(1−Re overlap_i) imply average trace distance ≤√(4nJ/T) by Jensen. Purification allows mixed inputs. Even revealing y after probe preparation and permitting collective readout cannot improve the average distance bound. Thus worst expected source trace loss is at least (1−√(4nJ/T))/2 by integrating the triangle inequality over the common part of the two outcome laws. A fixed improvement below half requires Ω(T) such probes.

This matches the aperture order for the calibration contribution given ideal masked-state data and fixed target in (2√ε,1/2). It excludes source-adaptive probe placement and entanglement across probe inputs. It does not bound the total cost of learning an arbitrary masked state.

## OPEN

Can the calibration and masked source readout be combined using the same finite-delay ports without assuming a collective measurement or that masking preserves bandwidth?
