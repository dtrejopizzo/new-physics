# CLOSED · A spectral commutator and the reading frontier
## Record check
[Screen](bibliography/). Reopen [1681 D](../phase-1681-tangent-contraction/FINAL-MEMO.md) for arbitrary spectral multiplicity. The invariant expression and shrinking-band control were chosen during analysis. Priority OPEN.

## SM1682A · PROVED · Reduction and invariant
Use a separable bath, unitary A, self-adjoint involution Z with ZAZ=A*, and gap W=diag(A,ZA) in the memory basis. Independently after every gap discard a projective bath Z measurement with probability δ. There is no other bath evolution or direct access. Keep the active calibrated experiment of 1681. Set
    g = ‖[Z,A*ZA]‖²/4,     h = δg
in operator norm. Use worst-case risk over all independent normal initial bath states. The controller knows an upper envelope for h within a constant factor, not the initial state or sector. Dynamics can vary with n but stay fixed within the run.

By the spectral theorem Z exchanges upper and lower open semicircle spectral spaces of A by conjugating the phase. Identify them via Z. On the upper space A is multiplication by exp(iθ), on its partner exp(−iθ), with Z exchanging partners. Passing to symmetric and antisymmetric combinations with a phase on the latter gives Z=diag(1,−1) and A a real plane rotation θ up to choice of sign. At A=±I split by Z, equivalently use invariant lines of the endpoint rotation model. Hence g is the essential supremum of sin²(2θ), zero on endpoint lines, by direct matrix multiplication.

Every transcript effect is decomposable in this representation and trivial on multiplicity. Indeed products, control branches, sums and bounded monotone limits preserve these properties. Expand any normal state into a countable convex mixture of vectors and integrate the fiber quadratic forms with their squared norms as weights, tracing out multiplicities. Thus the experiment is a mixture with sector fixed for a run, even for wave functions coherent across the spectrum. This does not assert the existence of normal point masses at continuous frequencies.

## SM1682B · PROVED · Echo without spectral calibration
Use the [1677](../phase-1677-coherent-echo/FINAL-MEMO.md) four-gap echo, independently conjugating each whole cycle by memory X with probability half and forgetting this coin. In each fiber the resulting reduced memory map, even on correlated inputs, preserves populations and multiplies coherences by
    η(θ)=1−δ(2−δ) sin²(2θ).
Indeed discarded monitoring equals applying bath Z with probability δ/2. For a fixed four-bit error path e, the two bath paths have factors Z^(b_j XOR e_j) A in chronological order with b=0011 or 1100. Move all reflections to the right. The angle in units of θ is the sum over j of (−1) to the parity of the suffix j through 4 of b XOR e. Both products have the same determinant. The even-length suffix contributions agree. The two odd-length contributions have opposite relative signs between paths and cancel within each path unless e₂ XOR e₃=1. The relative rotation thus has cosine one or cos(4θ), respectively. The X coin exchanges paths, averaging the relative matrix with its transpose to that cosine times identity. This proves the adjoint identity on memory observables before tracing any input. The exceptional parity probability is δ(2−δ)/2, giving the formula. [Controls](experiments/local.txt) enumerate all paths at rational rotations.

Conditional on a sector the reduced update iterates with the same η, even after adaptive memory histories. It need not iterate with the sector-averaged η. Since η≥1−2h, use [1674 B](../phase-1674-coherence-law/FINAL-MEMO.md) on every fourth slot with T=1/(2h) when h is small, the noiseless schedule at zero and individual readings otherwise. The bounded-factor envelope only changes constants. The same schedule works in every sector because that proof uses only a lower visibility bound. Integrating risk gives O(1/n) with O(log n+nh) binary readings including skipped slots in n and proportional gain pilots separately.

## SM1682C · PROVED · Uniform active converse
Work fiberwise on the silent line of 1681. Write c=cos(2θ), s=−sin(2θ), Q=A*ZA=cZ+sX, R=A*XA. At the common cut before W of slot two of a triple, the three partial monitoring maps have axes
    U₁=I⊗Z,  U₂=I⊗Q,  U₃=c I⊗Q+s Z_memory⊗R.
This follows by the pullbacks of [1679 A](../phase-1679-adaptive-bath/FINAL-MEMO.md), since CZ sends bath X to memory Z times bath X. Commutativity of the three averages is unnecessary. Write P_j for the orthogonal projection onto anticommuting components, so the maps are I−δP_j. Use normalized Hilbert–Schmidt norms. Let v be traceless at the cut and L its squared norm loss through the three maps. Each projected incoming norm is ≤b=√(L/δ) by telescoping. Each step moves its input by ≤δb, hence ‖P_j v‖≤3b. Equivalently half-commutator norms with U_j are ≤3b.

For s≠0 the half-commutator with bath X is ≤6b/|s| by subtraction. Thus v differs from H⊗I by at most 9b/|s|, where H is its normalized bath trace, since every nonidentity bath Pauli anticommutes with X or Z. Subtract cU₂ from U₃ to get half-commutator norm with memory Z times R ≤6b/|s|. Replacing v by H⊗I costs at most 9b/|s|. Therefore the transverse part of H has norm ≤15b/|s|. In particular
    dist(v, span{Z_memory⊗I}) ≤24b/|s|.
On the perpendicular subspace the squared contraction is at most 1−δs²/576. By the singular min-max principle and contracting prefix and suffix the second singular value of a complete triple is ≤1−δs²/1152.

Consequently [1680 A](../phase-1680-virtual-cuts/FINAL-MEMO.md) and 1681 A–D apply with effective loss δs²/1152: the analytic proof uses only this second singular bound and the unchanged local signal derivative inequalities. Dimension remains four in each fiber. The Fisher bound is C M/(δs²) with absolute C for arbitrary active adaptive controls. For g>0 take a normalized vector supported where s²≥g/2, a nonzero spectral projection by essential supremum. Revealing that sector for the bound and integrating the uniform conditional Fisher estimate gives ≤2CM/h for h>0, since the sector weights are independent of the signal. The 1674 prior bound and silent-line bit floor therefore match B:
    M = Θ(log n + nδ ‖[Z,A*ZA]‖²/4).
At h=0 use just the bit floor. This is a minimax order, not a constant-optimal protocol or a statement for every fixed initial bath law.

## SM1682D · NO-GO · Monitoring intensity alone
Compare Lebesgue rotation bands [π/8,π/4] and [0,1/√n] for large n. Both have purely continuous A and can use δ=1. The former costs linear readings, the latter logarithmic since g≤4/n. The band changes with n in the second family. No fixed nondegenerate band has been shown to evade linear cost at fixed positive δ.

The conserved spectral label is decisive for this proof. Next test exchange of spectral sectors during a run and whether the worst-sector norm must be replaced by a dynamical average. No local electronic implementation, general interacting reservoir or universal uncertainty principle is certified. All gates OPEN.
