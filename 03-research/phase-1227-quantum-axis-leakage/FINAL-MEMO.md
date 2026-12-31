# CLOSED · Quantum side information changes the meaning of a local null

## Record check

[Design](DESIGN.md), [screen](bibliography/), [classical frontier](../phase-1226-axis-privacy-frontier/FINAL-MEMO.md), [late encoding](../phase-1223-late-probe-encoding/FINAL-MEMO.md), [matched hull](../phase-1212-matched-slater-reduction/FINAL-MEMO.md). Use a fair X/Y axis and a fresh independent sign. Before the trial a fixed quantum channel receives an axis-dependent program state ρ_X or ρ_Y and supplies all ten modes. Its output is followed by the trusted private protocol, ideal packet model and affine report of AP1226A. The classical deletion kernel has no program access, is fixed given history and sees only the physical occupation subset. The program includes all preparation-side information. Results concern maximum positive mean, with perfect detection among admissible kernels. Write T=||ρ_X−ρ_Y||₁/2. Arbitrary trace-class program states are allowed.

## QL1227A · PROVED · Exact reduction to three effects

Two promises must be distinguished.

* Channel promise: every program density produces an active marginal in the convex Gaussian hull.
* Actual-input promise: only the two specified program densities must produce such marginals. This does not impose a promise after learning an internal branch of the preparation.

For either promise the exact optimum is

    1/10 + (1/5) sup [P_Y + M_Y − M_X],                         (1)

where P,M≥0, P+M≤I are program effects and P_j=Tr(ρ_j P), similarly for M. Under the first promise impose P,M≤I/2 separately. Under the second impose P_j,M_j≤1/2 separately on the two programs.

Proof of necessity. Use the dephased signal basis of LP1223A. At p=0 (Y axis), AP1226A has active pair operator (2/5)(Π−Π'), zero trace scalar and zero three- and four-charge lifts. Here Π and Π' denote the cyclic and conjugate cyclic rays. Positive Y reward is supported only on the plus probe with Π and the minus probe with Π', with active charge two. Define two output effects on these respective subspaces equal to d_{2+l} times the corresponding projector in each auxiliary charge l, with d_n as in LP1223A. Pull them back through the preparation channel to P,M. They sum to at most I. GW1 bounds each ray fidelity by 1/2 on every promised marginal, giving precisely the necessary caps. The Y mean is at most (2/5)(P_Y+M_Y).

On the X axis, p=1 gives pair operator I/5 and auxiliary scalar 1/5. The absolute reward is bounded by 1/5 on all sectors. On the minus probe with Π' its value is d_{2+l}(binomial(l,2)−1)/5, at most (1−2d_{2+l})/5 because 1+binomial(l,2)≤binomial(l+3,3). This block commutes with the reward operator. Thus the X mean is at most (1−2M_X)/5. Averaging yields (1).

Proof of sufficiency. Measure the three effects P,M,I−P−M. Output respectively the plus probe and Φ, the minus probe and conjugate Φ, or the plus probe and the normalized projector E/4 onto the remaining four pair directions. Use vacuum auxiliaries and perfect counting. On either promised input the active pair density is real under MR1212B conjugation and all its eigenvalues are at most 1/2. It lies in the convex Gaussian hull: its eigenvalue vector is a convex combination of vectors with two entries 1/2 and the rest zero. Indeed two interior entries admit opposite perturbations and one interior entry alone is impossible by the unit sum. Each extremal real half projector is an equal complementary Slater mixture by MR1212B. The same proof holds on all inputs for the channel caps. The ideal rewards attain both upper bounds. This reduction permits arbitrary quantum processing and shows a measurement followed by preparation suffices. In infinite dimension the feasible effect set is ultraweakly compact with normal objective and constraints, so the supremum is attained.

## QL1227B · PROVED · Two sharp frontiers

Under the channel promise the exact maximum is

    1/5 + T/10.

Indeed P=I/2 is feasible with every allowed M. The maximum of Tr[(ρ_Y−ρ_X)M] is T/2 by taking half the positive spectral projection, using zero trace. Thus the classical law survives with trace distance. No knowledge of a preferred common eigenbasis is needed.

Under the actual-input promise the best bound depending on T alone is

    min(3/10, 1/5 + T/5).

Use P_Y≤1/2 and M_Y−M_X≤T in (1), and P_Y+M_Y≤1. To attain for all T use three classical outcomes in the order P,M,remainder with distributions (1/2,0,1/2) on X and (1/2,T,1/2−T) on Y for T≤1/2. For T≥1/2 split the common P symbol into two symbols, leaving mass 1−T shared and assigning the rest of its mass to distinct exclusive symbols. Use M_Y=1/2, M_X=0, with remainder 1/2 only on X. Coarse grain the two exclusive P symbols and their common part into P. The variation is T. These examples show that the difference is due to the promise itself and can occur even with classical side information. AP1226 conditioned the null on each leaked label.

## QL1227C · PROVED · Nonorthogonal programs and full simulation

For pure program vectors with absolute overlap r, (1) becomes a three-outcome classical optimization with the same caps on actual inputs and the single additional constraint

    √(P_X P_Y)+√(M_X M_Y)+√((1−P_X−M_X)(1−P_Y−M_Y)) ≥ r.

Necessity follows by Cauchy–Schwarz after applying each square root effect. Conversely let the left side be f. Embed the two vectors into three orthogonal outcome spaces with component norms given by the square roots of the respective probabilities. Choose the normalized directions in each space with inner product r/f (zero if f=0), after fixing the program phases. Their Gram matrix matches that of the two programs. Pull the outcome projections back through the resulting isometry on the span and assign the orthogonal complement to the remainder. This proves sufficiency.

Full ideal score 3/10 requires M_X=0 and P_Y=M_Y=1/2. Thus r≤1/2 is necessary, and P_X=1/2 suffices for all r≤1/2. For **full record simulation** the preceding remainder preparation on X needs a modification: use plus probe with conjugate Φ on the remainder. Both active marginals are then (Π+Π')/2. The signal flag on the conjugate component is plus for X and minus for Y. AP1226C gives the identical joint law of the complete detector strings and trusted settings, conditional on either sign and axis. The program register and the internal outcome are not detector outputs. This also survives identical downstream noise. Conversely full ideal record equality implies the ideal score and hence the same necessary condition.

For example take pure programs |0⟩ and (|0⟩+√3 |1⟩)/2. They have overlap 1/2 and trace distance √3/2 by diagonalizing their difference. They cannot be discriminated perfectly (orthogonal outcome supports would force zero overlap), yet suffice for the full replica under the actual-input promise. At T=1/2 commuting programs can attain full score, while pure programs of the same distance have overlap √3/2 and cannot. Thus trace distance alone loses operational information under this weaker promise.

## QL1227D · PROVED · Transfer to general accessible algebras

If the source can use only a von Neumann algebra N of program observables, with normal program states ω_X,ω_Y, replace the channel by a normal unital completely positive Heisenberg map into N. The same proof of (1) uses only positive effects and state evaluation. Conversely finite measurement followed by preparation defines such a normal map (each term is a state functional times a positive effect). Normal states separate order, and the ultraweak compactness argument is unchanged. For the channel promise, T is half the norm of the difference of the restricted normal functionals: for a self-adjoint zero-mass difference the supremum over effects is half the norm by the substitution H=2M−I for self-adjoint contractions, taking real parts after a scalar phase. Thus the exact score loss on restricting a larger program algebra to N is one tenth the drop in this binary distinguishability. For the actual-input promise the three-effect program, rather than this scalar, controls the score. No trace, spectral gap or type restriction is required for this transfer.

## OPEN

Only classical output deletion independent of the program was included. A detector with a quantum memory shared with the preparation, imperfect controls, physical resource pricing and the cross-network comparison remain open. No claim of priority or of a universal uncertainty relation.
