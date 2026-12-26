# How many passive modes beat an early classical report?

## Record check

13 December 2026. [Decision](../03-research/phase-039-training-cost/DESIGN.md#predicting-the-first-strict-memory-advantage), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-314](../05-meta-and-planning/ROUTES-INDEX.md), [context](../01-context/), [GMS1](SIGN-STORAGE.md), [GMW](MIXED-SIGNS.md) and [GMY](THREE-MODES.md). Change 039-311 by varying spectra, prior weights and nuisance modes. The known two-projection decomposition is recalled below. All results concern one incident particle and two binary decisions. No priority or device claim.

## GMZ1 · PROVED · General spectral test

The requested question is X or Y with positive probabilities $p,1-p$. Each sign is fair within its question. Write $A=pD_X$, $B=(1-p)D_Y$ for the prior-weighted density differences **before** common independent erasure of probability $1-\eta$, with $\eta>0$. Use score $S=(2P_{\rm succ}-1)/\eta$. An arbitrary early POVM can keep a pair of classical replies. Its optimum is
$$
 E=\max_{\sum M_{ij}=I,\ M_{ij}\ge0}\frac12\sum_{i,j=\pm1}\operatorname{tr}[(iA+jB)M_{ij}].
$$
Here i,j are real signs. A late reader has one fixed contraction to k empty passive modes, no other record, and a readable vacuum. By GMS1 choose signed matrices H and J from $\pm A,\pm B$ and projections P,Q for the non-vacuum decisions. Maximize $\operatorname{tr}(HP+JQ)$ subject to joint span dimension at most k.

In finite input dimension let $K_a(T)$ denote the sum of the a largest eigenvalues, $K_0=0$. For feasible ranks $r,s\le k$ put $l=\max(0,r+s-k)$. The rank-pair optimum for fixed signs is
$$
 \max_{\dim U=l}\left[
 \operatorname{tr}(\Pi_U(H+J))+
 K_{r-l}(H|_{U^\perp})+K_{s-l}(J|_{U^\perp})\right].
$$
The bars mean compression. The two ranges must contain some common U of dimension l. The remaining projections within its complement are independent since their combined additional dimension is at most $r+s-2l$. Each trace is maximized on top eigenvectors by filling the diagonal weights in an eigenbasis. Conversely those choices are feasible even if they share extra directions. Take the maximum over signs and ranks. The least k at which this exceeds E is the strict threshold. It is infinite if equality already holds for the unrestricted late optimum, as tested in GMW1.

**Two modes.** One mode can always be read early. For two modes, if either projection has rank zero or two, the two projections commute and their joint spectral measurement is an early strategy. Only two rank-one choices can beat E. Since their span fits, the exact test for a two-mode advantage is
$$
 \boxed{\|A\|_{\rm op}+\|B\|_{\rm op}>E.}
$$
This remains true on a separable space since the differences are compact. For three modes exclude ranks zero and three for the same reason. The remaining new cases are $(2,1),(1,2)$ with no intersection cost and $(2,2)$ with a single common line. This recovers the GMY decision without needing the exact three-mode value. For full generality, finite-rank truncations of trace-class inputs converge uniformly in score by the trace norm bound on expectations of contractions. Strict inequalities can be certified at finite error. An unresolved equality cannot be declared strict.

## GMZ2 · PROVED · Closed formula for a common auxiliary state

Assume $A=W\otimes A_0$, $B=W\otimes B_0$ for the same independent auxiliary density W with eigenvalues $w_1\ge w_2\ge\cdots$ and traceless Hermitian two-by-two contrasts. A common unitary change of input basis is free. Let
$$
 T=\|A_0\|+\|B_0\|,\qquad C=\max_{\pm}\|A_0\pm B_0\|.
$$
All norms here are operator norms. Then $T/2\le C\le T$. The early score is C. Indeed, each signed sum is bounded above by $C W\otimes I$, and measuring the sign of the maximizing qubit sum with the corresponding opposite answer pairs attains C. The full late score is T by separate positive projections.

**Rule.** Form the list containing, for every i,
$$
 Cw_i,\qquad (T-C)w_i .
$$
The optimal k-mode score is the sum of the k largest entries, padding with zeros. The first mode of a selected auxiliary eigenstate stores the positive ray of a common maximizing signed sum. The second allows storing the whole qubit and choosing the individual tests after disclosure. Use the same vacuum replies throughout. Since $C\ge T-C$, ties can always be ordered so that the first mode precedes the second. No measurement of the auxiliary label before storage is needed.

**Proof against arbitrary mixing of the modes.** Take any feasible P,Q. They split into h two-dimensional blocks with both ranks one and at most $k-2h$ active commuting lines. To see this, diagonalize PQP on the range of P. Each eigenvector u with eigenvalue $0<\lambda<1$ pairs with $(Qu-\lambda u)/\sqrt{\lambda(1-\lambda)}$. The pairs are orthonormal by $Q^2=Q$ and invariant under both projections. The remaining projections commute. Count only lines where at least one is active. This is Jordan's lemma for two projectors.

First replace W by the unnormalized projection onto its first n eigenvectors. Write $F_n$ for that projection tensored with qubit identity. For this head the same P,Q give score $S_n$. The signed matrices $H_n,J_n$ are traceless, so replace P,Q in the trace by $P-I/2,Q-I/2$. On every commuting line the centered coefficients are signs times $1/2$, hence its contribution is bounded by $C/2$ times its $F_n$ weight, including inactive lines. On each paired plane with projector V, each centered projection has norm $1/2$. Since
$-\|A_0\| F_n\le H_n\le\|A_0\| F_n$,
the trace norm of $V H_n V$ is bounded by $\|A_0\|\operatorname{tr}(VF_n)$, by summing absolute diagonal entries in its eigenbasis. Likewise for J. The paired contribution is at most $T/2$ times that weight. The total weight is $2n$, of which at most $2h$ belongs to paired planes. This gives $S_n\le Cn+(T-C)\min(h,n)$.

Independently, the uncentered trace on each paired plane is at most T by rank one of each decision. On each active line it is at most C by the bound on signed sums and individual norms. Thus $S_n\le Th+C(k-2h)$. Combining,
$$
 S_n\le T\min(n,h)+C\min((n-h)_+,k-2h).
$$
For **the same h** these bounds are attained on every head by taking the first h qubits in full, then one mode in each of the next $k-2h$ qubits, ignoring nonexistent labels. Summing the head bounds with nonnegative weights $w_n-w_{n+1}$ recovers the score for W by trace-norm convergence. Maximizing over h gives precisely the sorted list. This proves optimality even when the chosen memory modes coherently mix auxiliary eigenstates. No independent-block restriction was imposed.

## GMZ3 · PROVED · Arbitrary thresholds at fixed decision geometry

If $T=C$ there is no strict improvement. Otherwise let n be the finite rank of W. With uniform weights
$$
 S_k=\begin{cases} Ck/n & k\le n,\\
 C+(T-C)(k-n)/n & n\le k\le 2n,\\
 T & k\ge 2n .
 \end{cases}
$$
The first strict advantage costs $n+1$ modes and full recovery costs $2n$. With positive nonuniform weights the strict threshold is at most $n+1$, and is two exactly when $w_1 T>C$ by GMZ1. For infinite rank the partial sums tend to T, so a strict advantage still occurs at a finite k whenever $T>C$, although exact recovery needs infinitely many modes.

Identical qubit contrasts and identical early and late optima thus allow arbitrarily large passive thresholds. Even the GMW phase norm is unchanged under these orthogonal replicas since the twisted operator is a direct sum of identical blocks. If an arbitrary channel can first trace out W and re-encode the qubit, two quantum dimensions suffice. The physical distinction is that mapping different orthogonal input modes to the same occupied output while dumping a label into a separate environment is not the single-contraction channel of GMS1. A free classical flag identifying the input label before capture would also change the comparison.

## GMZ4 · PROVED · Two electron encodings and boundary checks

For equal priors and orthogonal Pauli directions, the density differences are two Pauli matrices tensored with W. Thus $T=1,C=1/\sqrt2$. The following are two input realizations.

* **Transverse motion.** With the line domains of [GMS2](SIGN-STORAGE.md), take $\phi_0(q)=\pi^{-1/4}e^{-q^2/2}$ and $\phi_1(q)=\sqrt2 q\phi_0(q)$. Prepare $(\phi_0\pm\phi_1)/\sqrt2$ or $(\phi_0\pm i\phi_1)/\sqrt2$. On these Schwartz functions the compressed position and momentum in dimensionless units are $\sigma_x/\sqrt2,\sigma_y/\sqrt2$ by integrating the Gaussian second moment $1/2$ and differentiating. The respective means are $\pm L/\sqrt2$ and $\pm\hbar/(\sqrt2 L)$. The task is to identify a preparation sign. No sharp simultaneous canonical values or finite-dimensional canonical commutator is assumed. This changes the shifted Gaussian source in GMY.
* **Temporal rails.** The [DT1](../03-research/phase-024-delayed-axis/TEMPORAL.md) two full-line positive-frequency rails with relative phases $1$ and $i$ realize the same pairs before finite-window capture. For the imaginary pair the sign labels the energy–time covariance. This prediction grants ideal access to the occupied excess modes, a common erasure and no captured background. A windowed filled-sea receiver is outside GMZ2. On the actual fixed C output [GMS3–4](SIGN-STORAGE.md) and [GMV1](VISIBILITY.md) independently give one retained mode at 60.764462 percent, early optimum 62.021216 percent and two at 65.770570 percent. The ordering agrees in that untagged example. The ideal percentages below do not apply to C.

W can be an incoherent mixture of orthogonal paths or two spin labels with identical orbital preparation. Every retained spin-orbital counts as one mode. No internal constituent is inferred. At $\eta=.8$ the exact list gives the following rounded percentages.

| Auxiliary probabilities | Early | One | Two | Three | Four |
|---|---:|---:|---:|---:|---:|
| 1/2, 1/2 | 78.2843 | 64.1421 | 78.2843 | 84.1421 | 90 |
| 4/5, 1/5 | 78.2843 | 72.6274 | 82 | 87.6569 | 90 |

For two labels and $w_1\ge1/2$ the exact two-mode success is $1/2+.4\max(1/\sqrt2,w_1)$. This has a change of slope at $w_1=1/\sqrt2$ while the orbital marginal and both unconstrained optima remain fixed.

## GMZ5 · CONDITIONAL · Two-mode electronic control

Use the transverse preparations at $L=100$ nm with independently randomized paths and fair hidden questions. Calibrate the common .8 transmission separately. At equal path probabilities encode the same bisector ray on each path. At .8 dominant probability store both orbital modes of that path and count every missing particle as a vacuum reply. Keep a full-access early bisector measurement for comparison. Randomize signs independently, disclose the intended question only after storage, and isolate every unused port. Check mode transfer, path populations, phase, lack of path announcements, blank response and readout independently. Supplying a tag-erasing channel would invalidate the passive bound.

Assume independent launches and total absolute success error at most .003 per arm, including calibration and storage errors. Freeze cut .801 for the balanced two-mode ceiling versus the skewed two-mode witness and the early ceiling. All specified margins exceed .015 after bias. With 26,000 launches per arm plus calibration, each wrong-side tail is bounded by $\exp[-52000(.015)^2]<.000009$. The three-arm union bound is .000027. A balanced excess challenges the resource or preparation assumptions. Failure at skewed weights tests the chosen implementation. These conditional predictions do not establish accessible laboratory tolerances.

## Reproduction

The GMZ block of [verify.py](../05-meta-and-planning/verify.py) uses exact rational root enclosures and checks the table, both threshold cases, finite lists against the head formula at additional spectra and the tail allowance. No device observations or numerical optimization enter the proof.
