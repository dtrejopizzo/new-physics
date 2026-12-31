# CLOSED · A linear occupation bound with arbitrary signal correlations

## Record check

[Design](DESIGN.md), [Gaussian precedent](bibliography/), [PS3–4](../phase-076-passive-storage/FINAL-MEMO.md). We compare two environments at identical signal attenuation. Replacing the measured modes by normalized positive projections instead would also change the signal channel. The rank-one argument below concerns the environment term alone.

## ES1 · PROVED · Uniform bound

Let W be a finite output one-particle space and (A,B) a column isometry W to H_signal direct sum H_env. Restrict the input CAR state along this isometry. The signal has any state with a retained ordinary reference R, which can be a von Neumann algebra commuting with the CAR. Use normal functionals on the finite output tensored with R. The environment is independent in the graded product sense, even gauge-invariant quasifree with one-particle covariance F, 0<=F<=1. No Wick assumption is made on signal or reference. Let rho_F denote the resulting joint state on output and reference. For a second such environment G,

    (1/2) ||rho_F - rho_G|| <= min(1, ||B* (F-G) B||_1).

The left norm is the functional norm and the right trace norm is on W. This controls every effect including an adaptive processing chain on the captured modes and reference. No access to discarded outputs is allowed. If the compressed difference has rank one there is equality with its trace norm for every signal and reference.

### Proof

Write D=B* F B. For fixed A and signal-reference state, every expectation of a normally ordered word times a reference element is a polynomial in D. Expand creators and annihilators into signal and environment parts. Moving the environmental factors together gives the fermionic permutation signs. Only equal numbers of environmental creators and annihilators survive. Their expectation is the determinant of the corresponding minor of D, using reverse annihilator order. The remaining signal word paired with the reference is unchanged. This expansion follows directly from independence and the environment Wick rule. It remains a formal polynomial even at nonphysical D. On the finite output the normally ordered words with each orbital appearing at most once among creators and at most once among annihilators span the matrix algebra by the CAR and the occupation matrix units. Their number equals its dimension. Thus polynomial identities on those words determine the functional.

Differentiate at a physical D in the formal direction |e><e| for a unit output mode e. Put e first in the order used to list creators and last among annihilators. A derivative can survive only for words containing both its creator and annihilator. Move them to the outer positions by choosing the ordered basis of words. The term containing the differentiated pairing of these outer factors has positive sign since the minor row and column are both first, equivalently an even environmental subword lies between them. A word a*(e) Y a(e) contributes exactly the expectation of Y on the remaining modes in the current state, with the same reference insertion. No additional pairing involving e can survive. To identify the derivative as a matrix functional, use the occupation tensor ordering with e last, independently of the order chosen to list the word. Other fields act on the first factor, and a(e)=P tensor |0><1| where P is the parity on the remaining modes. Write rho_rest for the current restriction to these modes and R. The derivative is exactly

    P rho_rest P tensor ( |1><1| - |0><0| ).

Indeed it vanishes on words without e and on a single off-diagonal e factor. For a*(e) Y a(e) the matrix is P Y P tensor |1><1| and the functional returns rho_rest(Y). Reference factors commute throughout. This proves the identity even without a signal parity hypothesis. The derivative has norm two, and the restriction rho_rest only uses the compression of D to the complement of e.

Along the physical segment from G to F the derivative is the sum of these directional derivatives weighted by the signed eigenvalues of B*(F-G)B. No physical intermediate state along an individual eigenvector step is required. The segment is a polynomial in the predual norm because the finite expansion uses finitely many fixed reference functionals. Integrate the triangle inequality. For one nonzero eigenvalue the remaining restriction stays fixed, proving equality. This includes distinct noncommuting F and G.

## ES2 · NO-GO · Dependence on independence

Take one signal and one environment mode. Compare the one-electron vectors (|10> ± |01>)/sqrt(2). Both marginals in both cases are the same half-filled state. The symmetric output mode is occupied with probability one or zero, respectively. Thus no estimate from the marginal change alone survives arbitrary initial correlations. This example conserves charge. It does not violate ES1.

## ES3 · PROVED · Improved finite-aperture certificate

For PS3 take A and B to be projections of the captured mode isometry onto the positive and negative halves, respectively. The filled and empty negative halves have covariances I and zero. Thus every dephased competitor is bounded by B_vac + delta, where B_vac denotes the vacuum ceiling of PS1 and delta caps total captured sea occupation. The vacuum comparison uses the very same time modes, with auxiliary vacuum ports. This replaces the square root. In particular the stability statement is meaningful even if the positive-band signal is non-Gaussian.

For the PS2 coherent trial use its gain g. Let J contain the first m=2n rails, n>=2, and let Q_T and G_T be the interval projector and polar-corrected isometry of BC3. Define

    R_T = J* (1-Q_T) J,
    z_T = Tr R_T <= sum_j ||spectral derivative of rail j||² / (pi T)².

The estimate follows from the squared time moment of each retained smooth rail (frequency in cycles per second). Assume z_T<1. Since G_T* J = sqrt(1-R_T), the total squared projection of the captured modes outside the retained rail space equals z_T. In particular their sea occupation is at most z_T.

For each BC1 preparation truncate to the retained code and renormalize. The excluded probability is epsilon=2^(-n). This changes any outcome probability by at most sqrt(epsilon) using a purification and its normalized projection, whose overlap is sqrt(1-epsilon). The injection into the sea is isometric. Apply this bound once on the full line and once on the window.

On the truncated state first empty the negative half in the window comparison at cost at most z_T by ES1. In vacuum the captured state of a pure code vector f has one-electron block |Kf><Kf| with K=sqrt(1-R_T) and the missing mass in the vacuum sector. Its probability on the ideal vector f is at least 1-z_T. A linear estimate follows directly by expanding the difference of rank-one operators. The trace norm of the one-electron difference is at most 2 ||1-K|| <= 2 z_T and the added vacuum probability is at most z_T. Thus half distance is at most 3 z_T/2. Convexity handles mixed preparations. Use the same decoder on the captured m modes, with arbitrary fixed handling of other charge sectors. Its ideal score on the truncated code equals that of PS2 there. Therefore

    trial success >= B_vac + g - 2 sqrt(epsilon) - (5/2) z_T.

Choose n with 2 sqrt(epsilon)<g/4 and T with z_T<g/8, and allow all competing spans with delta<=g/8 including this trial. The strict margin exceeds 5g/16. The old exponential matrix-unit factor is absent. The bound still depends on the chosen rail derivatives, which can grow rapidly with n. No detector slew, temperature or finite-shot conclusion follows.

## Next dependency

Test what replaces the environment two-point law under pairing and parity. ES1 uses determinant contractions and independent inputs. Neither the absence of pairing nor the absence of higher connected moments should be presumed for interacting or superconducting reservoirs.
