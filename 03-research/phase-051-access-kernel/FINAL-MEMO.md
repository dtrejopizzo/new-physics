# CLOSED · A common positive partition for preparation and information

## Record check

[Design](DESIGN.md), [source comparison](bibliography/), [GNX1](../../02-foundations/SIGN-LAW.md), [CG1](../phase-042-conditional-gram/FINAL-MEMO.md), [PW1](../phase-045-positive-witness/FINAL-MEMO.md). The canonical calculation below uses the prepared vector itself. It is not an assertion that arbitrary position and momentum eigenstates can be read simultaneously.

## AK1 — PROVED · Positive partition principle

Fix a Hilbert space H, a unital represented C*-algebra N of accessible observables and a family of labelled vectors with dense linear span, including all preparations and fluctuation vectors used. Complete the family under the action of the commutant of N. Use the inner product linear on the right. Let G be its Gram kernel. For one classical record with finite decisions j, the attainable kernels in pointwise closure are precisely
$$
 K_j\succeq0,\qquad \sum_j K_j=G,\qquad
 K_j(Tx,y)=K_j(x,T^*y)\quad(T\in N').
 \tag{1}
$$
Positivity concerns every finite sublist. The j probability on a unit vector x is $K_j(x,x)$. All simultaneous marginal decisions use the same partition, with strings for j. Different physical settings do not get a common partition for free.

Indeed effects give $K_j(x,y)=\langle x,E_j y\rangle$. Conversely domination by G makes the sesquilinear extension well defined on linear combinations, since a zero vector has zero diagonal and therefore zero row. Cauchy–Schwarz bounds each form by the product of norms. The representing operators are positive contractions summing to identity. The last identity places them in the bicommutant. This gives exact implementation for von Neumann access. For C*-access approximate the column of square roots strongly by contraction columns in N using matrix Kaplansky density, then add the positive slack to one effect as in CG1. This gives simultaneous convergence on every fixed finite list, not uniform approximation on every input. Isometries transporting the span onto another dense span and intertwining access preserve (1). In particular changes of coordinates by unitaries preserve the result. Restricting N adds linear constraints. The theorem extends to mixed states by representing purifications with inaccessible ancillary operators included in the commutant.

## AK2 — PROVED · The actual preparation fixes a sharp decision boundary

Let A and B be self-adjoint on specified domains and let the prepared unit vector $\psi$ lie in their intersection, with nonzero finite standard deviations. Put
$$
 x=(A-\langle A\rangle)\psi/\Delta A,\qquad
 y=(B-\langle B\rangle)\psi/\Delta B,\qquad c=\langle x,y\rangle .
$$
The two-by-two fluctuation minor of (1) summed over outcomes gives $|c|\le1$. Multiplying out gives the Robertson–Schrödinger inequality with real covariance and imaginary weak commutator. Equality means linear dependence of x and y. Products AB and BA are needed only to replace the weak expression by an operator commutator. With zero variance the unnormalized Gram relation still holds but that sign task is undefined.

For task one prepare $(\psi\pm x)/\sqrt2$, and for task two replace x by y. Each sign is uniform. These are different binary ensembles, not the two eigenvalue distributions of A and B. The task is disclosed only after measurement. Coherent control of the relative phases is required. For nonnegative weights a,b the maximum of $a v_1+b v_2$, where $v_i=2P_i-1$, under full access is
$$
 \boxed{\sqrt{a^2+b^2+2ab\sqrt{1-(\Im c)^2}}}. \tag{2}
$$
This is also an upper bound with restricted access. No common ensemble average is needed in (1).

**Proof.** Factor the four kernels from (1) as inner products in four orthogonal outcome spaces. Their sum gives an isometry W on the preparation span. Let S,T multiply each summand by its respective decision sign. The two advantages are $\Re\langle SW\psi,Wx\rangle$ and $\Re\langle TW\psi,Wy\rangle$ by expansion. The two sign vectors are unit with real overlap z in $[-1,1]$. Conversely any z occurs with outcome masses $(1+stz)/4$ for signs s,t, giving both sign vectors orthogonal to $W\psi$. Enlarge each summand if needed. At fixed z the maximal weighted overlap of the two lists is the trace norm of the map
$a|S W\psi\rangle\langle x|+b|T W\psi\rangle\langle y|$
from the fluctuation span into the outcome space. Indeed singular vector expansion bounds each overlap by one and the polar isometry, extended on null directions into the spare dimensions orthogonal to $W\psi$, attains it. The upper bound also holds when the original sign vectors have nonzero means. Squaring the sum of singular values gives
$$
 a^2+b^2+2ab\left(z\Re c+\sqrt{(1-z^2)(1-|c|^2)}\right).
$$
The cross term uses the product of the two singular values, equal to the area factor of each pair times ab, including rank loss by continuity. Maximization by planar Cauchy–Schwarz gives (2). For positive weights equality requires an optimizing z and saturation on each positive singular direction. The construction realizes both. If $|\Im c|=1$, every z maximizes the scalar expression. With either weight zero the corresponding single test is enough.

For a fixed access algebra equality in closure additionally requires an optimal partition extending to (1) on the complete family. For instance scalar access forces each kernel proportional to G and both scores zero. If $\psi$ purifies a mixed input, coherent preparation and full access to the reference are separate resources. Formula (2) need not be sharp after tracing it out.

## AK3 — PROVED · Canonical prediction and a limiting case

Use multiplication by position on its maximal domain and momentum $-i\hbar\partial_q$ on $H^1(\mathbb R)$. For Schwartz preparations integration by parts gives $\Im c=\hbar/(2\Delta X\Delta P)$. Thus the same number constrained by preparation directly sets the best delayed sign score in (2). With equal task weights the success is
$$
 \tfrac12\left(1+\sqrt{(1+\sqrt{1-[\hbar/(2\Delta X\Delta P)]^2})/2}\right).
$$
For a chirped Gaussian proportional to $\exp[-(1-i k)q^2/(4s^2)]$, $s>0$, $k$ real, the position variance is $s^2$ and $P\psi=\hbar(k+i)X\psi/(2s^2)$. Hence $c=(k+i)/\sqrt{1+k^2}$. All these states saturate the full determinant relation, yet the delayed task varies with k. For k zero the positive quadrant is the unit disk, attained by the unbiased joint Pauli measurement in SG2. For $|k|=1$ the equal-weight success is $(1+\cos(\pi/8))/2$. The sign inputs occupy the same two spatial modes at each k. The chirp changes kinetic energy at fixed s, so no energy-matched gain is claimed. An experimental implementation must certify both input pairs, perform one fixed joint readout before disclosure and retain all outcomes. The formula gives an ideal ceiling, not a measured rate.

## AK4 — PROVED · Restriction and fermionic information

For [M1](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md) take the direct sum of the two cyclic representations of the attenuated CAR states, with their cyclic vectors as inputs. Use the diagonal image of the same observable in both representations, either from the signal algebra or from the whole field. Independent operations on the two summands would disclose the hidden label. This representation needs no global trace. Score the binary difference of the two diagonal kernel entries. By AK1 every partition in closure has the same score supremum as accessible effects. [PW1](../phase-045-positive-witness/FINAL-MEMO.md) is its supporting test at a given physical effect, proved by a perturbation preserving the partition. In particular zero residual on the complementary decision forces zero rows for both transfers. PW3 evaluates these as the two columns of the midpoint coupling times the nonzero spectral contrast and squared transmission. Conversely vanishing columns factor out the common spectator. Thus exact retention, strict two-counter gain, the [finite-aperture obstruction](../../04-papers/01-two-mode-discrimination/main.tex) in section 5 and the [pair-specific recovery certificate](../phase-040-publication-audit/RECOVERY.md) apply. [TVB1–3](../phase-049-transfer-bound/) quantify how the same Gram positivity controls the missing corner via the two residual preparations. This last step needs the CAR calculation to identify the physically accessible transfers. Equation (2) by itself does not determine fermionic recovery.

## Decision

Route 051-1 supplies a common invariant feasibility constraint with a direct operational role for the physical preparation and an access-sensitive specialization. Positive kernels and the two-sign geometry have close published and internal antecedents. No claim of a more fundamental physical law, independent discovery of the uncertainty relation, or priority for the synthesis follows.

## AK5 — PROVED · Energy-matched control added after independent review

The independent review of AK1–4 suggested varying the width to match every sign input's energy. Set $s=s_0\sqrt{1+k^2}$ and $p_0=\hbar/(2s_0)$. The Fourier amplitude of the normalized Gaussian is proportional to $\exp[-s^2p^2/(\hbar^2(1-ik))]$ by completing the square. Its intensity is the same centered Gaussian density g of variance $p_0^2$ for every k. From $x=q\psi/s$ one obtains
$$
 \widehat{x}=i\hbar\partial_p\widehat\psi/s
 =\frac{k-i}{\sqrt{1+k^2}}\frac{p}{p_0}\widehat\psi,
 \qquad \widehat y=\frac{p}{p_0}\widehat\psi .
$$
For every sign in either task the even part of its momentum density is therefore $(1+p^2/p_0^2)g(p)/2$. The odd part integrates to zero on the preimage of every Borel energy set for the free Hamiltonian $P^2/(2M)$, mass $M>0$, with domain $H^2(\mathbb R)$. Thus the entire kinetic-energy distribution agrees, with mean $p_0^2/M$. Energy-only readout cannot guess a sign above chance. Signed momentum distributions can differ. The unconditioned state at each k is the same half mixture of the two rails for either task, so it does not reveal the requested axis.

For $k=0,1$ write $y=e^{i\phi}x$. Measure once in the two-mode basis $(\psi\pm e^{i\phi/2}x)/\sqrt2$ and keep the sign for either task. Both advantages are $\cos(\phi/2)$ by direct overlap, achieving (2) at equal weights. For negative k relabel the second sign to make the real overlap nonnegative. There is no adaptive mode choice after disclosure. For the free-line model, changing k from zero to one changes the optimal success from $(1+1/\sqrt2)/2$ to $(1+\cos(\pi/8))/2$, while opposite chirps give a null control after relabeling. Grant every arm one electron, lossless access to two calibrated modes, the same width ceiling and phase control. The base RMS width increases from $s_0$ to $\sqrt2 s_0$ and the sign states have second position moment $2s^2$. Thus one needs a common RMS ceiling $2s_0$ about the origin, not identical spatial distributions or compact support. No claim of matched source engineering cost is implied.

A comparator chosen before disclosure may record either exact position or exact signed momentum, with independent random selection and optimal later decoding. The signed density differences are twice a unit normal density times its standardized coordinate times 1 or $k/\sqrt{1+k^2}$ in opposite order for the two readouts. Integration of the absolute value gives equal-weight success
$$
 \tfrac12+\tfrac14\sqrt{2/\pi}\left(1+|k|/\sqrt{1+k^2}\right).
$$
Randomization cannot improve it. This benchmark excludes other quadratures and coherent interference. Changing k changes the relative task angle. There is no increased ability to assign sharp X and P on an individual trial.

## AK6 — CONDITIONAL · Rejection test

Randomize signs and requests uniformly and independently. For each of k=0,1 use 100,000 independent trials of the prescribed reader, no postselection. Record before disclosing the request. Suppose the absolute systematic error in balanced success including state and reader errors is bounded by 0.005 per setting by independent calibration. Hoeffding and a union bound give probability at most $4\exp(-2\cdot100000\cdot0.005^2)<0.027$ that either empirical rate misses its true expectation by over 0.005. Thus a measured difference differing from $(\cos(\pi/8)-1/\sqrt2)/2$ by more than 0.020 rejects the calibrated prediction at that level. These counts exclude calibration. Extra arms require separate error allocations. An observed discrepancy could reflect unmodeled loss, mode mismatch or dependence between shots.
