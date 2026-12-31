# CLOSED · The long threshold grating fails on a common filled sea

## Record check

[836](../phase-836-edge-grating/FINAL-MEMO.md) EDG2–3 treats the Fermi level as a hard one-body boundary. [076](../phase-076-passive-storage/FINAL-MEMO.md) controls weak sea contamination. Here a large forced transfer kills visibility. [Search limits](bibliography/). Independent priority OPEN.

## SGC1 · PROVED · Branch model and finite occupation test

Keep the EDG3 units, velocity, translated real multiplier m=χ(x)cos(x+φ), duration six and integrated angle 5/2. In the auxiliary full energy line write P for energies [−B,∞), B≥100 finite, and S for [−B,0). Free energy relative to the Fermi level is real multiplication on its maximal domain in P, self-adjoint and bounded below. The interaction-picture one-body operator M=P m P is bounded self-adjoint. Couple the same X pointer to the sum of this one-body observable over all particles. For each finite Slater preparation the generator on the n-particle sector is the bounded sum of n copies times the pulse envelope, so in pointer X branches every occupied orbital evolves by U±=exp(∓i(5/2)M). The relative unitary is U=exp(±5iM), with either sign sufficient. The pointer starts in +Z and the particle output is discarded.

Fill S at zero temperature and add one orbital f in [0,3]. The disk input is a mixture of these pure preparations by diagonalizing its three-mode density. For a finite occupied projector Q including f, the off-diagonal pointer element in the X basis is half the determinant of Q U Q on Q, by antisymmetrizing the orbital overlaps. Its normalized modulus is bounded by

    |det(Q U Q)| ≤ exp(−tr[Q U* (P−Q) U Q]/2).

Indeed the squared modulus is the determinant of identity minus the positive leakage contraction and 1−x≤exp(−x). It suffices to lower bound this trace on any finite orthonormal subfamily of occupied vectors.

For clarity the finite-depth continuum sea has a well-defined limit in this model. Exhaust S by finite-rank projections containing the probes below, increasing strongly to S. For Q increasing to Q∞=S+|f><f|, the compressions Q(U−I)Q converge in trace norm: Q∞ M Q∞ is trace class by factoring through |m|^(1/2) Q∞, Hilbert–Schmidt by the Fourier kernel on finite energy width and compact spatial support. Also M Q∞ is Hilbert–Schmidt by the same argument. All powers from the second onward are therefore trace class after compression with trace norm at most ||M Q∞||₂² ||M||^(n−2). Sum the exponential series, then use finite-rank approximation for strong compression. The finite determinants of I+Q(U−I)Q are Cauchy: telescoping a singular-value decomposition of a finite-rank difference H into rank-one updates costs at most ||H||₁ exp(||K||₁+||H||₁) around I+K. For each update rotate row and column bases separately to put the update in entry (1,1). Its cofactor is bounded by the product of the largest dimension-minus-one singular values of the previous matrix by exterior powers, each bounded by 1 plus the corresponding singular value of its perturbation from identity before rotation by the singular-value minimax principle. This proves the asserted estimate in the common finite span. The limit is exhaustion independent. A common normal-order phase cannot affect the modulus.

## SGC2 · PROVED · A finite-aperture lower bound on forced transfer

Use 2401 occupied vectors indexed by integers |j|≤1200,

    u_j(E)=indicator of [−3,0] at E times exp(−i E x_j)/sqrt(3),    x_j=2πj/3.

They are orthonormal by integration. In position the normalized sinc envelope has squared modulus at most 2/(3π|x−x_j|²). Since |x_j|≤800π, the norm outside |x|≤6000 is at most sqrt(4/[3π(6000−800π)])<0.012.

Compare U on each probe with the auxiliary full-line periodic multiplier exp(±5i cos(x+φ)). At intermediate angle 0≤s≤5 the latter preserves the position modulus. Its energy norm below −B is below 1/10000 because powers of cosine through order 97 shift the initial interval by at most 97 and the remaining norm is bounded by sum_{n≥98}5^n/n! < 2·5^98/98!. Project the auxiliary evolution onto P. The forcing from the cutoff has norm at most 0.012 (pointwise 0≤χ≤1), and that from the missing negative tail is below 1/10000. Integrating against the unitary compressed propagator gives error at most 5(0.012+0.0001)<0.061 on P.

A single width-three probe cannot isolate the third harmonic because neighboring shifts overlap. Instead group consecutive indices in triples. Write v_j=exp(3ix)u_j, supported in [0,3]. The periodic matrix element against v_j is the sum over harmonics k=1,...,5 of

    c_k (1−|3−k|/3) exp(i(k−3)x_j),

where c_k is the kth coefficient of the auxiliary multiplier. This follows directly by integrating the intersection of the two length-three intervals in energy. The absolutely convergent Fourier expansion follows by expanding the exponential. Averaging over any three consecutive j kills every term except k=3 by the cube roots of unity. Its modulus exceeds 0.364 by EDG2 (the odd harmonic comes only from the sine part, and the translation φ changes only its phase). Consequently the average actual matrix element in each triple has modulus above 0.303. By squared convexity the sum of squared projections into [0,3] for 800 disjoint triples exceeds 2400·0.30²=216.

For all finite fillings containing the probes, the only occupied vector in [0,3] is f. Blocking it subtracts at most one from the sum by Bessel applied to the orthonormal Uu_j. Thus the leakage trace exceeds 215. The normalized branch coherence is below exp(−215/2)<10^(−45), uniformly in φ and the injected orbital. Convexity transfers the same bound to the disk. These probes are proof vectors in the sea, not extra incident electrons. Leakage is for the relative unitary; it does not count the actual particles excited in either individual branch.

## SGC3 · NO-GO · Adaptive pointer readout at the stated shot budget

The two X populations remain one half, so pointer trace distance to the maximally mixed qubit is at most exp(−215/2)/2. For opposite disk endpoints the trace distance is at most exp(−215/2) by triangle inequality. Any pointer readout, including a phase-dependent choice based on a previous classical transcript, has at most that total variation separation conditional on the same history. Here the phase setting is controlled by the experimenter, never by the unknown input. With fresh seas, injections and pointers the transcript distance is at most N exp(−215/2) by telescoping conditional kernels. Common calibration trials add zero discrepancy. This does not cover a coherent memory retained between shots or observation of the outgoing sea.

For opposite unit targets the average squared loss under equal weights is at least the common mass of the two transcript laws: on that mass the average of the two pointwise squared errors is one plus the squared report norm. Hence for N≤100000 the worst disk risk is at least 1−10^(−40), while zero reporting gives one. The exponential comparison follows from exp(7)>1000 by the Taylor sum through order 11 and 15·7<215/2.

## OPEN

This kills the 836 pulse in the specified common-sea model. The 836 projected theorem remains valid for its different Hamiltonian. A detector coupled only to an extracted excitation, a shorter pulse region, a compensated sequence or a changed control algebra requires a separate analysis. Next test whether reducing the aperture can preserve nonzero link contrast without a prohibitive sea overlap cost. No experimental or novelty conclusion.
