# CLOSED · The centre of the questions need not be a safe first measurement

## Record check

[Design](DESIGN.md), [two-projection precedent](bibliography/), [HM3](../phase-072-hybrid-memory/FINAL-MEMO.md) and [LC1](../phase-073-label-cost/FINAL-MEMO.md). We change the accessible algebra while keeping the decoder budget and all restricted preparations fixed.

## CA1 · PROVED · A bounded-aperture even CAR family

Take the CAR over L² of a bounded nonempty time interval, in its tracial representation. Work in the even von Neumann algebra M with normalized faithful trace tau. Choose a countable orthonormal basis. Each consecutive pair of modes supplies four Majoranas g_j with anticommutators 2 delta_jk, using a+a* and i(a*−a) per mode. Within each pair take Z=i g_1 g_2, X=i g_2 g_3. These self-adjoint unitaries anticommute. Distinct pairs commute by evenness. The generated qubit factors have product trace since every finite tensor product is a full matrix algebra with unique normalized trace. These statements also construct the required trace by consistent normalized traces on increasing finite CAR blocks and their tracial weak closure.

Reserve pair zero for the signal, writing Z,X without subscripts there. On other pairs set

    b_j=(1-Z_j)/2,    t=w sum_{j>=1} 2^(-j) b_j,    F=X_1,    0<w<=pi/2.

The series converges in norm and finite binary cylinders have masses 2^(-n), hence t is uniform on [0,w]. F conjugates t to t' obtained by swapping the two half intervals by translation w/2, modulo null endpoints. Set S(v)=Z cos v + X sin v. The two sharp signs are S_1=Z and S_2=S(2t). Their algebra N contains cos(2t) by the anticommutator, hence t by functional calculus. It contains X by subtracting Z cos(2t) and dividing by sin(2t) on sets where this is at least 1/n, then taking the bounded strong limit. Thus N is exactly the matrix field over t of LC1. Its centre is not central in M.

Fix 0<c<1 and 0<r<1/(1+c). For equal questions and signs use densities relative to tau

    1 ± r A_i,    A_1=Z(1+cF),    A_2=S(2t).

They are normalized by the signal trace and strictly positive by the norm bound. The signs of A_i are precisely S_i with no kernel. Their absolute values have trace one. Thus the unique separately optimal effects are the positive sign projections and advance success is (1+r)/2. Indeed any deviation costs the sum of positive and negative support errors weighted by the strictly positive absolute contrast. Conjugation by Z_1 fixes N and negates F. Consequently all four restrictions to N coincide with their c=0 versions, including all conditional preparation statistics of the sharp axes. Dephasing the first bit by averaging this conjugation with identity erases c exactly.

For c=0 the full optimum equals the N optimum. The trace-preserving expectation onto N exists directly here. For 0<=x<=1 the functional tau(x ·) restricted to N is between zero and tau, hence has matrix density between zero and identity by scalar Radon–Nikodym on its four entries and testing a countable dense set of vectors. This defines E(x), extending linearly. Testing the same construction with normalized matrix trace on every amplification gives complete positivity by entrywise uniqueness. Normality follows by faithfulness and trace preservation on increasing positive nets. Composing encoder branches with E preserves their normalization and all scores for densities in N. The opposite inclusion is automatic. This proves the control even against arbitrary ambient instruments.

## CA2 · PROVED · Strict gain simultaneously for every finite label budget

Write L>=1 for the number of classical labels carried with one qubit, h=w/(2L), and sinc(x)=sin(x)/x. Denote by V_M(c,L) and V_N(c,L) the best average sign successes. Then

    V_N(c,L) = V_M(0,L) = 1/2 + (r/2) sinc(h),
    V_M(c,L) >= V_N(c,L) + r c² [1-sinc(h)] / [16(2+c)].

The ensemble is independent of L. The encoding rotation may depend on L and the calibrated c.

Proof. The first line follows from CA1 and LC1. Let s(t) be the midpoint of the equal cell containing t, u=t-s(t). The matching LC1 strategy has effective signed answers E_1=S(u), E_2=S(2t-u), since it rotates by -t before reading axes ±s. For an even self-adjoint H precompose by an inner automorphism so the answers become exp(i a H) E_i exp(-i a H). This retains exactly the same label and qubit budgets. Write

    B(a) = sum_i tau(A_i exp(i a H) E_i exp(-i a H)).

The success equals 1/2 + r B(a)/4 by averaging the two signs. Put H=i sum_i [E_i,A_i]. Then B'(0)=tau(H²) by cyclicity. The contributions for c=0 cancel since the two signed angular mismatches are u and -u. Therefore H=i c [S(u),ZF].

To check strictness write u'=u(t'). Right multiplication of the commutator by F gives

    S(u) Z - Z S(u') = (cos u - cos u') I - ZX (sin u + sin u').

As ZX is skew-adjoint and unitary, the squared modulus is 2[1-cos(u+u')]. For even L the shift is an integer number of cells, so u'=u and the mean cosine is sinc(2h). For odd L it shifts by half a cell modulo cell width. On [-h,0) the sum is 2u+h and on [0,h) it is 2u-h, giving mean sinc(h). Both means are strictly below one. Thus

    tau(H²) = 2 c² [1-sinc(2h)] for even L,
    tau(H²) = 2 c² [1-sinc(h)] for odd L.

For the uniform bound use the smaller expression for odd L. In the even case sinc(2h)=sinc(h) cos h <= sinc(h). Moreover 1-sinc(2h) <= 4[1-sinc(h)] by averaging 1-cos(2x) <= 4(1-cos x). 

For all a the second derivative is bounded in absolute value by 4(2+c) tau(H²). Indeed each double commutator has two terms with H² bounded in trace pairing by ||A_i|| tau(H²) each and a middle term bounded twice as much by trace Cauchy–Schwarz. Taylor's inequality at a=1/[4(2+c)] gives a success increase at least r tau(H²)/[32(2+c)]. In particular the parity-specific guarantee is

    r c² [1-sinc(k h)] / [16(2+c)],   k=2 for even L and k=1 for odd L.

The uniform version uses k=1. The separate success bounds the gain above by r[1-sinc(h)]/2. Hence the gain has order L^(-2) at fixed positive parameters by LC1. This is an achievable lower bound, without an optimality assertion for the pre-rotation.

## Controls and limits

The rotation is in M and respects parity. It may require pairing and nonlocal control over time. For fixed L it is approximable by finite blocks. Replace t in the encoder and H by the first n binary digits with a half-bin offset. Roundoff is bounded by w 2^(-n-1). Away from the L-1 cell boundaries the residual converges uniformly, and the exceptional set has measure at most (L-1)2^(-n). Boundedness gives convergence in trace two-norm. Multiplication on bounded sets and exponentiation of self-adjoints preserve this convergence by telescoping and the integrated exponential difference formula. The resulting scores converge by trace Cauchy–Schwarz, so some finite cutoff preserves strictness for each fixed L. No uniform cutoff in L is claimed.

The tracial background has half occupation in every mode. This is a bounded-time algebraic example, not a finite-energy channel above a sharp Fermi sea. The four states are generally not quasifree. No speed, temperature or shot budget is certified. Next test a spectral occupation profile and whether a physically available number-preserving encoder can access the coherence.
