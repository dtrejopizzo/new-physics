# CLOSED · No universal linear transfer, even for two smooth targets

## Record check

[824](../phase-824-bayes-restriction/FINAL-MEMO.md) defines quadratic Bayes scores, separate loss L and additional single classical record penalty J. [825](../phase-825-uniform-bayes-stability/FINAL-MEMO.md) rules out a finite jump. [826](../phase-826-expectation-transfer/FINAL-MEMO.md) gives linear transfer with a preserving expectation. Here the mean carries a remote copy of one score on its dominant vector. [Priority limits](bibliography/). Derivations independent of the metadata leads.

## ENR1 · PROVED · Faithful circle with commuting full estimates

Take M the two-qubit matrix algebra and N the first factor. Write P for the projection onto Φ=(|00>+|11>)/sqrt(2). For 0<ε<1/4 set

    W=(1−ε)P+ε I/4,    r=1−ε,    δ=sqrt(ε)/8.
    A=X tensor I,    B=I tensor Z,    Hθ=A cos θ+B sin θ,
    ρθ=W+δ(W Hθ+Hθ W).

Here X flips the computational basis and Z has diagonal (1,−1). The commuting reflections have zero W means. Thus the family has trace one and uniform circular mean W. Congruence by the inverse square root of W bounds the perturbation from identity in operator norm by
2δ sqrt(||W|| ||W inverse||) sqrt(2) ≤ 1/sqrt(2),
using the smallest eigenvalue ε/4. Every member is faithful. Uniform angle and targets cosine and sine give first moment densities δ{W,A}/2 and δ{W,B}/2. By BRS1 the full estimates are δA,δB. Joint spectral measurement is optimal for both and J(M)=0.

The first marginal is I/2+δ(X cos θ+r Z sin θ). Indeed tracing the second factor of P B gives Z/2 and the white component contributes zero to that term. This ellipse identifies θ modulo a full turn at the level of probability laws. The estimates in N are δX,δrZ. Therefore

    L = δ²(1−r²).

The two full observables act on different sites. On Φ the second acts exactly like Z on the first. White noise makes this replacement imperfect. There is no preserving conditional expectation: bimodularity sends B to a scalar because it commutes with N, necessarily zero by preservation, inconsistent with W expectation r for (Z tensor I)B.

## ENR2 · NO-GO · All classical records and all linear constants

For any first-qubit POVM take the outcome probability at I/2 as dominating measure. Its density is I+n·σ with |n|≤1 by positivity (entrywise Radon–Nikodym and a countable dense test set). Posterior means are δ(n_x,r n_z). Their squared length is at most δ², achieved throughout by projective X readout. Posterior reporting minimizes conditional squared error by completing the square. Hence the best full joint risk is 1−2δ² and best restricted joint risk is 1−δ², while restricted separate explained square sums to δ²(1+r²). It follows exactly that

    J(N)=δ² r²,    J(N)/L=r²/(1−r²),
    J(N)/sqrt(L)=r²/(8 sqrt(2−ε)).

The first ratio diverges and the second tends to 1/(8 sqrt(2)). Thus any universal o(sqrt(L)) upper modulus fails, including all power laws of exponent greater than one half. This does not prove a matching upper bound. A useful finite check is ε=1/8, giving J/L=49/15. Both costs vanish in the limit. The fraction of full joint explained square lost stays exactly one half, while separate relative loss (1−r²)/2 vanishes. This distinction matters because the whole signal shrinks.

## ENR3 · PROVED · Worst-case recovery on the signal scale

For any quantum channel R from the first site to both, let e be its supremum trace distance (half trace norm) from the desired states on the circle. Then for ε≤1/256,

    δ/4 ≤ e ≤ sqrt(2) δ    (upper bound for the optimum only).

For the upper bound always prepare W and use trace ideal submultiplicativity on the anticommutator. For the lower bound assume e<δ/4. Put τ=R(I/2). Averaging implies q=tr((I−P)τ)≤3ε/4+e by the projection test. Let ψ=AΦ, orthogonal to Φ. The states σ±=R((I±X)/2) average to τ. Positivity and scalar Cauchy–Schwarz give

    |<ψ|R(X)|Φ>| ≤ sum_± sqrt(<ψ|σ±|ψ><Φ|σ±|Φ>) ≤ 2 sqrt(q).

Half the difference at angles zero and π is δ{W,A} before restriction and δX after restriction. Its reconstruction residual is traceless Hermitian with half trace norm at most e, hence operator norm at most e by balancing positive and negative parts. Testing the ψ,Φ entry yields

    e ≥ δ(1−ε/2−2 sqrt(q)).

But q<3/1024+1/512<1/64, forcing e>δ/4. This proof uses only two members for the recovery obstruction. The optimization in ENR2 concerns the full continuous prior. Exact recovery of the mean alone by the constant channel says nothing about relative signal recovery.

## Scope and next dependency

Tensor the entire inclusion with a fixed sigma-finite type III factor in a faithful normal state, accessible on both sides. Every enlarged POVM slices to one with identical laws and every original POVM lifts. The product scores solve the same equations by slicing. The mean remains faithful by diagonalizing W and testing positive diagonal blocks. Any enlarged recovery induces a two-qubit recovery by adjoining the fixed state and discarding its output, which contracts trace distance by the effect characterization. Thus the obstruction persists, with all parameter variation confined to the pair. This is not a chiral device or many-body realization.

OPEN · Determine whether sqrt(L) is achievable uniformly from above or whether other nontracial geometries give still slower decay. Keep the quantitative recovery question separate from entropy drop. No priority or hardware conclusion.
