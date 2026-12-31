# CLOSED · An entangled interval with exactly zero phase advantage

## Record check

[226-2](../phase-226-channel-polar/FINAL-MEMO.md) reopens beyond separability. We retain its unrestricted charge-preserving channels and all trials, including both mismatches. Use [CPF1](../phase-218-calibrated-phase/FINAL-MEMO.md) for the pilot factor. [Search](bibliography/). Priority OPEN.

## EZE1 · PROVED · A weakest-direction bound

Condition on early charge one. For a fixed arbitrary early channel let F(r) be its transmitted qubit first moment (weight exp(−ix) with uniform signal phase x) on supplying the early reference qubit with Bloch vector r. It is affine and traceless. Write

    F(r)=(v(r)+i w(r))·σ/4

with real affine three-vectors. For every |r|≤1 the real matrix [v(r),w(r)] has operator norm ≤1. Indeed the trace norm of F is half that operator norm by rotating its real and imaginary parts to orthogonal axes and taking the singular values as in JFD2. CPF1 and FPT1 give ‖F(r)‖₁≤1/2 for every fixed reference input, which has no information about x.

Choose a common phase convention and message basis so v(0)=f e₁ and w(0)=g e₂ with 1≥f≥g≥0 by real singular decomposition. A common phase multiplies the decoder by the same phase. Let U be the late-pass unitary pairing with the moment, U₀=Tr_R U/2 and U_n=Tr_R[(I tensor σ_n^T)U]/2 for a real unit vector n, where R is the late reference qubit in the standard maximally entangled convention. Put

    s=2 Re tr(U₀* F(0)),   δ=1−s,   ε=1−f,
    c(n)=2 Re tr(U_n* [F(n)−F(0)]).

Here s≤f, δ≤2. For every n, s+c(n)≤1: the left side is the average of the two product scores pairing F(±n) with U₀±U_n, both contractions by compression. Also Σ c(n) over any real orthonormal triad is invariant by bilinearity.

**Claim.** If ε≤δ/49, some unit n satisfies c(n)≤0.9δ.

**Proof.** Write v'=v(n)−v(0), w'=w(n)−w(0). Averaging the squared column and row bounds at ±n gives

    |v'|²≤2ε,    |w'₁|²≤2ε,    |w'₂|≤1−g.

The last inequality uses both signs separately. Write a and d for the real part of the X coefficient and imaginary part of the Y coefficient of U₀ respectively, so s=fa+gd. In message blocks U=[D B; C E], we have a+d=Re tr(B)/2 and a−d=Re tr(C)/2. Thus |a|+|d|≤1. In particular

    δ ≥ ε+(f−g)(1−a),      δ ≥ g(1−a−d).

For the second inequality subtract the right side to get 1−g−(f−g)a≥0.

If g≤3/4 choose n annihilating both linear functionals w'₂,w'₃. The Frobenius norm of the two-column variation is at most 2√ε. The sum of squared moduli of all Pauli coefficients of U is one by normalized Hilbert-Schmidt orthogonality. Those entering c(n) have sum of squares at most 1−a², since they are orthogonal to X tensor I. Therefore

    |c(n)| ≤ 2√ε √(2δ/(f−g)) ≤ 0.9δ,

using f≥1−2/49. This includes δ=0.

If g>3/4, let h=1−a−d≤δ/g. Extend the polar factor of C to a unitary J. Choose n killing w'₃ and the coefficient tr(σ_n^T J)/2. The latter costs at most one real constraint: a two-by-two unitary up to phase is a real scalar plus i times a real Pauli vector. Now

    ‖C−J‖₁=2−‖C‖₁=2−‖B‖₁≤2h.

Indeed B B* and C* C equal identity minus D D* and D* D respectively. Hence the n coefficient C_n has modulus ≤h. The n coefficient B_n has real part bounded in modulus by h because I−Re B is positive with trace 2h (Re here means Hermitian part). Also |B_n|≤√(2h) by ‖B−I‖₂²≤4h in Hilbert-Schmidt norm. In the contraction for c(n) the variation on the message diagonal vanishes only for w'₃, not necessarily for v'₃. Keep the entire v' contribution: the sum of squares of all nonlocal Pauli coefficients is at most 1−a²−d², which need not be small. Instead subtract the full controlled blocks as follows. The normalized squared Hilbert-Schmidt weight of U_n is

    ‖U_n‖₂²/2 ≤ [‖D‖₂²+‖E‖₂²+‖B−I‖₂²+‖C−J‖₂²]/4 ≤ 2h.

For the last step the first three terms sum to 2−‖B‖₂²+4h, and the fourth is at most 2−‖C‖₂² since singular values lie in [0,1]. More directly the sum is 4h+4−2‖C‖₁≤8h by expanding against the two unitary blocks. Thus the v' and w'₁ terms together cost at most 2√ε √(2h). The coefficient multiplying w'₂ is Im of the Y coefficient of U_n, namely Re(B_n−C_n)/2, of magnitude ≤h. This proves

    |c(n)| ≤ 2√(2εδ/g)+(1−g)δ/g ≤ 0.9δ.

These cases exhaust all channel responses, including singular values with multiplicity. See [arithmetic](checks/).

## EZE2 · PROVED · Entanglement is insufficient

Use the ACP1 parameters k=2b², p=1/4+k², m=1/2−p. On double pass the unnormalized reference is p I/4 plus k/4 times the sum of σ_n tensor σ_n^T over any orthonormal triad. By linearity the normalized score contribution is p s + k Σ c(n), in units of S0=1/(2√2). Early pass and late failure contribute at most m f since the reference there is maximally mixed at the sender. Early failure contributes at most 1/2 in total by the unassisted bound even if late charge and the failed sector are revealed. CPF1 permits optimizing the entire late-pass pilot decision through a unitary U. These estimates even relax the common decoder constraint on early failures.

Consequently the excess above one is at most

    (3k−p)δ − m ε − k Σ [δ−c(n)].

Each summand is nonnegative. For ε≥δ/49 the mismatch costs at least mδ/49. Otherwise EZE1 costs at least kδ/10 by including the weak direction in the triad. So the exact optimum is one whenever

    3k−p ≤ min(m/49,k/10),

since bypass is always available. For k≥(3−√8)/2 the minimum is m/49 (already k>0.08 and m≤1/4). For smaller k use ACP3. The function 3k−p−m/49 is strictly increasing on [0,1/2] by differentiation. Its unique zero as a function of b lies in (0.209208120644,0.209208120645) by the [rational receipt](experiments/exclusion.txt).

The double-pass partial transpose is (p−k)I/4 plus k/2 times swap, with antisymmetric eigenvalue (p−3k)/4. This is negative for b>(√2−1)/2. Every separable state has positive partial transpose by transposing positive product factors. Local charge filtering preserves separability, so the full locally dephased reference is itself entangled throughout this open interval up to the sufficient endpoint. In particular b=0.209 gives an entangled resource and exactly zero advantage. No postselection enters the score.

## Boundary and next dependency

This is an all-channel statement in ACP1, not a claim that those states are useless under other tasks or additional copies. The endpoint is sufficient and not claimed sharp. The achievable switch of ACP2 remains higher. Next optimize the loss over the full triad and retain the common late decoder for both failed and passing early branches.
