# A scale count obstruction for every strict low budget
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RT1870A–D](../phase-1870-residual-test/LAW.md), [ME1864N–O](../phase-1864-modular-escape/BANDS.md), [aggregate identity](../phase-1866-many-threshold/LAW.md).

## SB1871A · PROVED · A two-error comparison
Use RT1870 notation for fixed interior budgets and d≥2 with z<1. Write β=zs−(1+nr²)>0, q=(1−r)², g=β+q. Let P>0 have N occupied unit bins of natural log spectrum, with any common shift. Put S_P(X)=P^(−1/2) X P^(1/2), K(N)=12+2 ceil(log₂ N).

Suppose H is Hermitian, X arbitrary, ||H−X||₁≤a and S_P(X) within trace norm c of a positive matrix. Then

    Tr H₋ ≤ K(N)a+c.

Indeed for the negative projection h test with the Schur multiplier U(h) of ME1864O having symbol 2p_i/(p_i+p_j). Its Hermitian part is h, its norm at most K(N), and S_P(U(h)) is a positive contraction by the normalized Gram kernel 2√(p_i p_j)/(p_i+p_j) of decaying exponentials. Use invariance of Tr X U(h) under simultaneous similarity and take real parts.

Now take a projection partition e_j and Y≥0 of trace m. Put R_j=(zI−B_j)Y B_j. Assume X_j approximate R_j with summed trace errors a and S_P(X_j) approximate positive matrices with summed trace errors c. Write D₀ for pinching by e. Since Σ R_j=gY−qD₀(Y) is Hermitian, its negative trace mass is at most K(N)a+c. The inverse of g id−qD₀ is the positive map (id+(q/β)D₀)/g. Apply it to the negative part and add the result to Y. The repaired seed Y' has trace at least m and

    Y' ≥ α D₀(Y'),   α=q/g,    ||Y'−Y||₁≤(K(N)a+c)/β.

One may add an arbitrarily small positive scalar matrix before continuing, sending its trace to zero at fixed size. The new products R'_j have total approximation cost at most a'=a+d(K(N)a+c)/β in the limit, since both outside factors have norm at most one.

## SB1871B · PROVED · A bounded change of metric
Write ω=B_j Y' B_j, J=D₀(ω), D=z B_j⁻¹−I and H=√ω D √ω separately for each label. Thus R'_j=Dω. With l=min(1−z,z/r−1)>0 and h=max(1−z,z/r−1), one has

    αJ ≤ ω ≤ dJ,    l² α/d ω ≤ DωD ≤ h² d/α ω.

The upper pinching inequality follows by Schwarz on the d summands of √ω ξ. The second pair uses commutation of J and D. Sandwich by √ω and take operator square roots to obtain

    v ω ≤ |H| ≤ w ω,   v=l√(α/d),   w=h√(d/α).

Consequently T_j=|H|^(−1/2)√ω has singular values between 1/√w and 1/√v and conjugates R'_j to H. The negative trace of H is at least α(1−z) Tr e_j Y'. Indeed the positive contraction α ω^(−1/2) e_j J e_j ω^(−1/2) pairs with H to give the negative of this number. Summing gives at least α(1−z)m.

Set κ=√(w/v), N'=N(3+ceil(2 log κ)). For P'=T_j P T_j* the ordered eigenvalues are between the corresponding eigenvalues of P divided by w and by v, by the singular value minimax principle. Thus each original bin contributes to at most 3+ceil(2 log κ) bins. Conjugating X_j by T_j costs at most κ in ordinary trace norm. The new scaled product is unitarily conjugate to S_P(X_j) via P'^(−1/2) T_j P^(1/2). Applying A to each H gives

    α(1−z)m ≤ κ K(N') [a+d(K(N)a+c)/β] + c.                 (1)

No lower spectral bound for Y is used in this estimate.

## SB1871C · PROVED · Consequences for contraction improvement and Fisher loss
Write A_N=κ K(N')(1+d K(N)/β), C_N=1+κ K(N')d/β and f=α(1−z)m. For any candidate objective value Δ in RT1870B take X_j=R_j+J_j there. Then a≤Δ. The summed scaled trace norms are at most b+Δ and their excess over the summed real traces is at most Δ, since the traces change by at most a and the correction charge is 2a. Thus c≤√(2(b+Δ)Δ): for polar decomposition X=V|X| compare X to |X| by Hilbert–Schmidt Schwarz on (V−I)√|X| and √|X|. Therefore the contraction improvement of RT1870D at fixed P,e is at least

    min(b, f/(2A_N), f²/(16 b C_N²)).

For the actual record law put ε=√(F−kT) and take X_j=W_j A_j* in RT1870A. Dilation to projective classifiers may use copies of one existing eigenvalue on the extra common rows, so N does not increase. By the last square, c≤√U ε. For clarity define

    C₀=(√M+√(dT)/z)/k + s√T/(rz²).

With D the dual matrix, first use seed D/z². The middle square gives summed squared errors between A_j and B_j Z_j/z at most ε²/k². The dual trace is at most T. Replacing A_j by B_j Z_j/z in (Z_j−A_j)A_j* costs in summed trace norm at most (√M+√(dT)/z)ε/k by expanding the two factors successively. Replacing Z_j Z_j* by D costs at most s ε²/(rz²) by the first square. The same bounds apply to the score covariances A_j A_j*. Hence the provisional seed gives a≤C₀ ε and its trace differs from m by at most C₀ ε/(1+nr²) by summing the score traces. Rescale to trace m (choose any seed of that trace if D=0). This adds at most d C₀ ε/(1+nr²) to a. Substitution in (1) gives

    kH−C ≥ [ f / ( A_N C₀ (1+d/(1+nr²)) + C_N √U ) ]².

Here H is the harmonic budget of RT1870, not the individual Hermitian matrix of B. In particular at fixed budgets any approaching sequence requires unboundedly many occupied bins, even allowing arbitrary gaps. The bound decays as inverse fourth power of log N. It does not decide whether escape suffices for d≥3. The binary chain has no bounded bin count, and the estimate degenerates at z=1 as required. These spectral bins describe the reference density, not detector bandwidth.
