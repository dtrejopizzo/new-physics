# CLOSED · One recovery map for every bounded record

## Record check

[Design](DESIGN.md), [GS sources](bibliography/), [compact games](../phase-070-compact-estimation/FINAL-MEMO.md). The scope is a comparison of experiments with identical disclosure timing. All logs are natural.

## RR1 · PROVED · One-way control

Let N be a unital von Neumann subalgebra of M with faithful normal reference s on M. Both are sigma-finite by faithfulness. For a family of normal states r_t with finite Araki relative entropy to s put

    d_t = D(r_t || s) - D(r_t restricted to N || s restricted to N).
    b(d) = sqrt(1 - exp(-d)).

Use compact statistical games of CE1 or finite games of NE1 with rewards in [0,1]. For any prior average assume measurable d_t. Let V be optimal reward for a classical record, same actions and information timing on both algebras. Let e_t(R) be half the predual distance between r_t and r_t restricted to N followed by recovery, i.e. between r_t and (r_t restricted to N) composed with a normal unital completely positive map R from M to N.

    0 <= V_M - V_N <= inf_R aggregate_t e_t(R)
                    <= aggregate_t b(d_t) <= b(aggregate_t d_t).

Here aggregate means prior expectation for Bayes values and supremum for minimax values. For continuous parameters use normal continuous state families as in CE1. For an infinite aggregate set b(infinity)=1.

Proof. The inclusion admits every N record in M. For any M decision map L use R composed with L on N. For each parameter the reward operator L(u_t) is an effect. The signed state difference has mass zero, hence both Jordan masses equal e_t(R). This bounds the absolute reward error, uniformly in the record. Integrate or take worst case before optimizing. This proves the first comparison even with no optimal recovery.

For the second choose the single averaged rotated Petz map in [II, Theorem 2](bibliography/), with channel the inclusion. It depends only on inclusion and reference. In [I, faithful case](bibliography/) the unrotated map is compression by the reference isometry between two modular conjugations. Equivalently it is compression by the linear isometry J_M V J_N, so it is normal unital completely positive. Modular rotations preserve these properties. Integration against the stated probability density preserves matrix positivity and normalization. Normality also follows because the map preserves the faithful reference (the isometry takes the reference vector to the reference vector and modular automorphisms fix its state). For an increasing bounded positive net the supremum of the images lies below the image of the supremum with equal faithful expectation. II bounds the root fidelity squared below by exp(-d_t). I, Lemma 3(3) gives e_t <= b(d_t). Finally b is increasing concave by composition, giving the last comparison. No finite trace, gap or dimension enters.

For finite delayed questions with normalized rewards, subtract and add full shared success. The total deficit from full early disclosure equals the full sharing deficit plus the restriction loss of the shared game. Only the latter is bounded above here. At identity inclusion all d_t vanish, yet [NE3](../phase-069-normal-envelope/FINAL-MEMO.md) has strictly positive sharing loss. Thus a zero entropy drop cannot certify compatibility.

## RR2 · NO-GO · Even a fixed faithful reference admits no uniform reverse modulus

Fix M the bounded sequences on nonnegative integers, N the constants. Set s_n=exp(-n³) for n>=1 and s_0 the remainder, positive since the sum is bounded by 1/(e-1). For each integer n>=2 consider the whole continuous segment

    r_t = (1-t/n) s + (t/n) point_mass_n,    0 <= t <= 1.

Each state is faithful, predual norm continuous in t, and has finite relative entropy since the likelihood ratio takes only two finite positive values. Restriction forgets everything. Preparing s for every input recovers every state to half-distance at most 1/n. Thus even the supremum over normalized bounded games of their restriction losses tends to zero. The minimax recovery error is exactly (1-s_n)/(2n) by the triangle inequality on the endpoints and the constant midpoint preparation.

For p=r_t(n), the entropy drop equals the binary divergence of p from s_n because the conditional distribution off n is unchanged. Expanding gives

    d_t = p n³ - H_binary(p) - (1-p) log(1-s_n) >= t n² - log 2.

Hence even under the fixed uniform prior the average grows at least as n²/2 minus log 2. The worst case also diverges. The small game loss is genuinely nonzero for the equal endpoint prior and binary guessing, where the gain is (1-s_n)/(2n) by the positive part formula. This family concerns uniform stability, not the exact sufficiency theorem. It refutes reversal with no likelihood or tail restrictions. No electron embedding is asserted.

## Next dependency

Determine whether allowing a bounded quantum memory changes the sharing term while preserving the same restriction comparison. Price memory explicitly and separate classical labels from coherent dimension.
