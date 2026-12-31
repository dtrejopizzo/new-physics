# Bell optimality over the full advantage range

## Record check

[224-3](DUAL-LOCALITY.md) reopens with a cost on projector overlap from the polar residual. Use [JFD2](INTERIM.md) and [JFD3](BLOCK-OBSTRUCTION.md) for normalization and the nilpotent reduction. [Search](bibliography/). Priority OPEN.

## JFD8 · PROVED · Sharp dual bound for 0≤t≤0.31

For any four maximally entangled letters and the four equally spaced Fourier phases, write R=Σ z_j P_j (this R is the rescaled correlation matrix 8R/a of JFD2), T=|0〉〈1| tensor I. Then

    ‖R+tT‖₁ ≤ 2+2√(1+t²).

**Proof.** Pair with any dual unitary U using the real Hilbert-Schmidt pairing. At fixed U one may maximize the R term separately for each opposite pair. In the vectorized quaternion basis of JFD7, all maximally entangled projectors are real unit lines and conversely. Indeed every two-by-two unitary up to phase is a real unit combination of I,−iX,−iY,−iZ by its determinant-one form, and vectorization divided by √2 gives the maximally mixed marginal. Thus opposite projectors can be chosen orthogonal as real symmetric maximum and minimum eigenvectors, including degeneracy. It suffices to bound such choices. In particular ‖R‖₂²=4 by orthogonality of opposite letters and purely imaginary relative weights of adjacent letters. Here and below subscript 2 is Hilbert-Schmidt, unmarked norm is operator norm.

Write U=S+A as in JFD5 under the spin transpose τ. Thus A=L⊗I+I⊗H. Put

    z=‖L‖₂²+‖H‖₂²,    f=|tr(U* T)|/2=|L₀₁|,    E=z−f²≥‖H‖₂².

We have ‖A‖₂²=2z and ‖S‖₂²=4−2z. If z≥0.14, Hilbert-Schmidt Cauchy-Schwarz gives the upper bound

    4√(1−z/2)+2t√z ≤ 4+t²−(√z−t)² ≤ 2+2√(1+t²).

Indeed √z>0.37, t≤0.31, and 0.06²>0.31⁴/4, while √(1+u)≥1+u/2−u²/8 for u≥0 by Taylor's formula.

Suppose henceforth z<0.14. The singular values of A are x,x,y,y with x≥y≥0. To verify pairing, let J=Y⊗Y. Then AJ is complex skew-symmetric by τ(A)=−A. For a skew matrix B the antilinear map v↦B conjugate(v) squares to −BB*. It preserves each positive eigenspace of BB* and after dividing by the singular value is an antiunitary there (use B*B=conjugate(BB*)). Its square is −I, so each unit vector has an orthogonal partner and the orthogonal complement of the pair is invariant. Zero multiplicity is even by dimension. This proves the assertion. Now x²+y²=z, and f≤x by the normalized partial trace of A.

Let P=√(SS*)=√(I−AA*) have eigenvalues r,r,s,s with r=√(1−x²)>0.92 and s=√(1−y²)≥r. By concavity at fixed z, r+s≥1+√(1−z)>1.92. Write S=PV with V unitary. The trace has the following slack:

    tr P=2r+2s ≤ 2+2√(1−f²)−E,

by subtracting the square roots and bounding each denominator by two. The potentially useful part of P is constrained as well. Put Π=(id+τ)/2, the orthogonal projection onto scalar and two-Pauli terms. Since P has just two eigenvalues,

    P = scalar I − AA*/(r+s).

Consequently the nonscalar part of ΠP is −(L⊗H*+L*⊗H)/(r+s), of Hilbert-Schmidt norm at most 2√(zE)/(r+s).

Here is the overlap cost. Put D=Π(RR*)−I. In the quaternion basis τ is ordinary transpose: spin flip J followed by complex conjugation fixes the four basis vectors up to the same sign, by Y conjugate(U₀) Y=U₀ for any determinant-one qubit unitary U₀ (and Y transposes to −Y). Therefore Π(RR*) is the sum of the four projectors: opposite products vanish and adjacent products cancel under transpose averaging. In particular tr D=0. Since V is unitary,

    ‖D‖₂ ≤ ‖RR*−I‖₂ ≤ (‖R‖+1)‖R−V‖₂ ≤ 3‖R−V‖₂.

A tempting shortcut fails: tr(P RR*) need not equal tr(P Π(RR*)). Averaging with the right polar expression does not help since τ reverses products. Instead evaluate each unit letter vector v_j separately. Since V*PV=√(S*S)=τ(P), the expectations of V*PV and P on v_j agree. Expanding the P-weighted squared difference of Vv_j and z_j v_j gives

    Re tr(S* R) ≤ tr P + tr(P D) − (r/2) d²,    d=‖V−R‖₂.

Indeed the four unweighted squared differences sum to 8−2 Re tr(V*R)=d². In particular any strict improvement over 2+2√(1+t²) would require

    E + (r/2)d² < 2√(zE) ‖D‖₂/(r+s),

since √(1−f²)+tf≤√(1+t²). It also requires E<t⁴/4<0.0024 by the initial Hilbert-Schmidt estimate with 2tf in place of 2t√z, completing the square in f. Thus d>0 and the coarse bound ‖D‖₂≤3d forces

    d < 12√(0.14·0.0024)/(0.92·1.92) < 0.13.

Now ‖D‖₂≤(2+d)d<0.28. Write R up to overall phase as X+iY with X,Y differences of opposite orthogonal projectors. Then X²,Y² are rank-two projections and D=X²+Y²−I. Set h=tr(X²Y²)=‖D‖₂²/2. The Hermitian commutator term in RR*−I is orthogonal to D by transpose symmetry. Its squared norm is 2h−2 tr(XYXY). The last trace is ≤h²: writing X=J₁ diag(1,−1) J₁* and Y similarly with isometries J₁,J₂, it is the trace of the square of diag(1,−1) B diag(1,−1) B* with B=J₁* J₂. Its modulus is at most the squared Hilbert-Schmidt norm of that matrix, at most ‖B‖₂⁴=h². Hence

    (2−h)‖D‖₂² ≤ ‖RR*−I‖₂² ≤ (2+d)² d²,

so ‖D‖₂<1.53 d. Substitution and maximization of the resulting quadratic in d force

    E < [2·1.53²·0.14/(0.92·1.92²)] E < E

for E>0, impossible. For E=0 the strict improvement inequality is already impossible. This proves JFD8.

## JFD9 · PROVED · Exact operational switch

Allow the parties to choose in advance between using the four-letter family and bypassing the reference with the optimal unassisted binary scheme. In units of S0 the global optimum of this menu is

    max{1, p+(a+√(a²+4m²))/2}.

Indeed for b≤0.45 the general JFD2 enclosure excludes any advantage. For b≥0.45, t=2m/a decreases from below 0.31 to zero. JFD8 applies to the pass sector after the JFD2 convex fallback reduction. Multiplying by a/4 and adding p gives exactly the attainable Bell value. At b=1/2 the same bound uses t=0. Mixing strategies cannot improve the maximum.

The unique switch b* lies strictly between 0.450167416361 and 0.450167416362. It solves

    8b⁴(1−p)² = (3/4−p)²,      p=1/4+4b⁴.

Indeed gain is equivalent to a>(3/4−p)/(1−p) by squaring the positive sides in JFD2. The left side increases and the right decreases. See the [rational check](checks/crossing.py) and [output](experiments/crossing.txt).

## Boundary

This settles every possible advantage in this family. The optimal score if forced to use the pass encoder even when strictly inferior to bypass is still OPEN for t>0.31. The theorem does not cover unrestricted early channels on charge one, an unknown drift in the reference itself, or a larger bridge. It supplies no independent priority or device validation.
