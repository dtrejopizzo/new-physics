# CLOSED · Occupied auxiliary inputs and a local Gaussian null

## Record check

[Design](DESIGN.md), [screen](bibliography/), [charge lift](../phase-1221-fluctuating-pentagon/FINAL-MEMO.md), [cyclic spectrum](../phase-1220-pentagon-loss-audit/FINAL-MEMO.md), [geometry](../phase-1219-pentagon-phase-transfer/FINAL-MEMO.md). Keep the independent one-electron quadrature probe, fixed cyclic report R per launch and private output routing. Complete the ten-port network with active A and auxiliary B columns (V,V)/√2 and (V,−V)/√2 respectively. Both banks have four modes. An arbitrary completion of the remaining four columns differs by an input unitary on B; choose the stated realization. The eight-mode state may be correlated and have charge coherences. Only its A marginal is required to be convex Gaussian under the null, conditionally on past history. This includes every convex Gaussian state on all eight modes because restricting the Wick identities preserves Gaussianity.

Before mixing, apply independent fair signs on the four B inputs and a uniform permutation of these inputs, freshly and privately after preparation. This is one of 384 passive signed permutations, one setting per trial. Output routing uses independent randomness. The physical deletion channel may depend on the occupied physical subset and history, without current setting information or other side information. This independence, including from the input randomizer, is essential to the following averaging argument.

## OP1222A · PROVED · Pair operator after randomization

On exactly two background electrons define the ideal Hermitian raw reward operator W by averaging over probe phases with perfect counts. Use the decomposition

    ∧² A  ⊕  (A ⊗ B)  ⊕  ∧² B.

After averaging the signed permutations the operator is exactly

    H  ⊕  0  ⊕  (−h I),      h = Tr H / 6 = (3+√2)/30,

where H is the positive operator of PL1220A.

Proof. The first block is H by construction. Multiplying all right output rows by −1 exchanges active and auxiliary columns, while reversing the sign of the second signal column. Outcome probabilities are invariant under row phases. The relative signal shift by π reverses the first harmonic, so the last block before averaging is −H in the corresponding basis. The same transformation interchanges the two labels on A ⊗ B with a common fermionic minus sign. Thus the middle block M obeys Swap M Swap = −M and has trace zero.

To show that its partial trace over B also vanishes, act simultaneously on the two sets of five output rows by any translation modulo five or multiplication by two. The uniform signal vectors are fixed. The report is unchanged by this action, since cyclic differences are translation invariant and c_{2n}=i c_n cancels between the two amplitudes. Reordering a detected pair changes both amplitudes by the same sign. Hence M commutes with the tensor square of the induced action on the complement of the constant vector. Its partial trace commutes with that action on A. In the Fourier basis translations have four distinct nontrivial eigenvalues and multiplication by two permutes the four frequencies transitively. The partial trace must be scalar and its trace is zero.

Finally independent signs remove all matrix entries between distinct B occupation subsets. The permutation averages the surviving singleton blocks to Tr_B(M)/4 tensored with identity and the pair entries to −Tr(H)/6. This also removes every off-block term. The averaging uses no assumption of incoherence between the banks.

## OP1222B · PROVED · Uniform reduction for arbitrary occupation

Let p_kl be the probability of k active and l auxiliary particles before mixing. Denote by Γ_kl the two-body matrix of the unnormalized active marginal in that joint block, of trace p_kl binomial(k,2). Write q_n for the probability of exactly three retained clicks given n+1 incident electrons under private output routing, n=k+l. Put d_n=q_n/binomial(n+1,3) for n≥2 and zero otherwise. Then the ideal conditional score is

    E R = Σ_{k,l} d_{k+l} [Tr(H Γ_kl) − h binomial(l,2) p_kl].

Indeed FP1221A's normally ordered expansion works with eight background inputs. For each fixed total charge the surviving triple, when present, is uniform among the occupied subtriples. Its pair operator is W, and the independent randomizer replaces it by OP1222A before contraction with the pair density. Number coherences between banks then make no contribution. Correlated deletion need not factor by port.

Since H≥0, discard the negative term and use d_{k+l}≤1/binomial(k+1,3) for k≥2. The remaining sum over l is exactly the ideal active-only pair bound of FP1221B with all survival coefficients replaced by one. In particular one uses the **unconditioned** active marginal for the Gaussian fidelity inequality; conditioning it on the auxiliary record would be invalid. Consequently

    E R ≤ g = (12+5√2)/80

for every state satisfying the local null. Equality remains attainable with empty B, the optimal active Gaussian mixture and perfect transmission. The ceiling applies even if B itself is non-Gaussian. It is a statement about the privately averaged receiver, not an arbitrary fixed setting revealed to the source.

## OP1222C · PROVED · Finite validation and contamination cost

Let f be the joint weight on the coherent active target Φ and the B vacuum, i.e. the expectation of the corresponding rank-one projector before the randomizer. Since Φ is a top eigenvector of H, its positive contribution is at least a q₂ f, where a=(2+√2)/10. The entire negative contribution has magnitude at most h(1−f): for n≥2, binomial(l,2)/binomial(n+1,3)≤3/(n+1)≤1 and only l≥2 contributes. Thus

    E R ≥ a q₂ f − h(1−f).

This bound prices arbitrary coherent contamination without a branch label. It gives no uniform power under wholly unrestricted occupation. For example with perfect detection and any definite nonzero auxiliary charge in addition to the target, every launch has more than three counts and the report is zero.

Use the ten-channel gate of FP1221C with ΩT₀=200π and identical residuals independent of the packet state. The extra signed permutation commutes with the identical capture channel by invariance of those residuals. The mean error remains at most 1/2000. Keep 100000 launches and threshold 0.2474. The conditional null mean is below 0.2395. For the alternative suppose f≥24/25 and q₂≥4/5 conditionally at each launch. Since h<0.148 and a>0.341, the conditional target mean exceeds

    0.341 (4/5)(24/25) − 0.148/25 − 0.0005 = 0.255468.

Both margins exceed 0.0078. The bounded-increment argument of PL1220B gives error at most exp(−100000·0.0078²/2)<1/20 on each side. The survival and fidelity floors are power assumptions only. The score requires neither an auxiliary vacuum certificate nor a measured transmission parameter for soundness. The randomizers require hardware and privacy, but no separate validation shots were counted for them.

## OPEN

All ten inputs can now be occupied subject to the independent single-particle probe. Leakage into further unresolved output modes, a compromised probe, hidden setting-dependent detector behavior, finite control hardware and competing optimized receivers remain outside this result. No priority or device-independent claim.
