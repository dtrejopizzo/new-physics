# CLOSED · Blind scheduling of lossy Bell trials

## Record check

[681-1](../phase-681-renewal-witness/FINAL-MEMO.md) used controller heralds. Keep [679](../phase-679-renewal-source/FINAL-MEMO.md)'s one-label aligned source with maximally mixed individual registers. [Search limits](bibliography/README.md). The pilot size, thresholds, faster source and adjacent-pair converse were selected during analysis. [Exact checks](checks/clock.py), [receipt](experiments/clock.txt). No novelty assertion for symmetric extensions, CHSH or concentration.

## BBC1 · NO-GO · Unconditioned pairs and the previous operating point

For any fixed adjacent pair in stationarity, λ=sh²w/(s+h)≤1/2 as the start rate is at most half. Write its state as λτ+(1−λ)I/64 with τ the surviving link after waiting dephasing. Both marginals of τ equal μ=I/8. A symmetric extension to A,B₀,B₁ is

    λ τ_AB₀ ⊗ μ_B₁ + λ τ_AB₁ ⊗ μ_B₀ + (1−2λ) μ⊗μ⊗μ.

Measure both Bob settings on their respective extensions. The two results have a joint law independent of Alice's choice. Use them as the hidden variable, sample Alice from her conditional distribution and report Bob's requested result. Thus even an entangled unconditioned pair here admits a local model for any two Bob settings. This does not cover conditioning on previous observations.

For past-only scheduling of the next two untouched slots, with classical history and no quantum carry into the test, conditioning on an empty controller before them gives an isotropic pair with link weight shw before local dephasing. Otherwise the pending half may have been steered by the past but the two slots cannot be directly linked. Conditional on the controller transitions they give a product on these two sites. This argument requires no feedback to the controller or access to the new transition coins before scheduling. Local waiting noise and detector losses can be absorbed in local measurements.

Here is a dimension-independent CHSH bound for an isotropic pair of weight l≤1/√2. Maximize over Hermitian contractions. By linearity take Bob's two observables X,Y to be reflections (diagonalize and mix sign choices). Maximizing Alice's two linear terms gives the sum of normalized trace norms of

    l(X±Y)+(1−l) tr_norm(X±Y) I

by the transpose identity of the maximally entangled vector. Split into common one- and two-dimensional invariant spaces: X sends each XY eigenvector to the conjugate eigenvalue space, yielding paired orthonormal bases there, and on real eigenvalue spaces Y=±X. In one dimension the sum is ≤2 by triangle inequality and |x+y|+|x−y|≤2 for x,y in the unit interval or its reflection. In each nonreal pair X,Y are traceless and X±Y have opposite eigenvalues of magnitudes a,b with a²+b²=4. The block normalized trace norms are max(la,|bias₊|) and max(lb,|bias₋|). Choosing both signal terms gives ≤2√2 l, both biases gives ≤2(1−l), and one of each gives ≤2l+2(1−l). Thus the total is ≤2. At s=h=.8,w=.98 even the empty-controller weight is .6272. History-only scheduling of such adjacent CHSH trials cannot reproduce the heralded violation of 681.

## BBC2 · CONDITIONAL · Pilot protocol without controller messages

Change to s=h=.99995, w=.98, visibility v=.96 and independent, state- and setting-independent per-electron detection efficiency η=.98. These are assumed parameters, not measured. At every miss output an independent fair sign. Never discard a test for losses. Use 500 consecutive blocks of 200 arrivals. No source labels, transition records, reset indicators or link heralds are read.

* Slots 1 through 64 are 32 disjoint Z,Z pilot pairs on the first logical qubit. Choose odd starting alignment if at least 24 outcomes agree, otherwise even.
* Commit 67 consecutive disjoint test pairs starting at slot 65 for odd or 66 for even. Ignore the two unused slots of each block by the precommitted rule. All 100000 emitted electrons are charged.
* As in RWT3, choose independent fair inputs for Z or X on Alice and (Z±vX)/√(1+v²) on Bob. A win means product (−1)^(xy). Reject locality at win fraction at least .7675 across all 33500 tests.

The pilot choice must be communicated before current test settings. The test settings are private, fresh and causally isolated across stations until both outcomes are fixed. Allow arbitrary past communication. This demands delayed routing or spacing for the pilot decision and separate station timing. It is a count budget, not a demonstration of spacelike electronic hardware. The receiver visibility assumption includes the first site's delay. Pilot Z statistics are unaffected by rail dephasing.

Every local table wins with probability ≤3/4 given the past by the four-setting parity contradiction. Thus the RWT2 bounded-increment argument gives false rejection probability ≤exp(−2·33500·.0175²)<10^(−6). This bound allows arbitrary loss patterns under locality provided the assigned signs and timing obey the same causal rules.

## BBC3 · PROVED · Power under the stated source model

Call a block good if every controller step toggles and the pilot chooses the correct alignment. Conditional on any past, the chance of a nontoggle anywhere in the block is ≤200·.00005=.01. Given all toggles and an empty start, the odd pilot pairs are independent internal links and each agrees with probability (1+η²w)/2. Given a pending start the 32 agreement indicators are independent fair coins. To see the latter, the first pilot sign may be biased by the past, but each even slot starts a distinct fresh link with an independent fair measured sign. Conditional on earlier pilot outcomes and its odd partner's outcome within this pilot comparison, the even sign remains fair. Possible dependence of the next odd sign on the preceding even sign does not change this conditional agreement probability.

The two binomial tails give worst alignment error below .003501. Hence bad-block probability given the past is at most b<.014. With K bad blocks, iterating the conditional moment of 3 to the power of the bad indicator gives Pr(K≥25)≤(1+2b)^500/3^25<10^(−6), using the exact b in the receipt.

On a good block all 67 tests are fresh internal links distinct from pilot links, also in the even alignment where slot 65 is skipped. Conditional on controller transitions and pilot data, survival coins for those links remain independent. Single misses have zero product mean, so the conditional win probability is

    p=1/2+η² w √(1+v²)/4.

For a rigorous lower tail, expose each block's controller path and pilots just before its tests, leaving test survival and measurements unexposed. Count centered wins minus p only on good blocks and zero on bad blocks. These are martingale differences of conditional range length at most one. No conditioning on future good blocks is required. If K<25 and the run fails, the sum is at most −33500(.95p−.7675), since actual bad-block wins are nonnegative. The second tail is bounded by exp(−2·33500(.95p−.7675)²)<10^(−6). Total miss probability is below 2·10^(−6). The check uses √(1+v²)>1.38 and e>2.7.

## OPEN

The example exploits a nearly periodic source, not the previous .8 transition probabilities. Test how far scheduling works under faster alignment drift and uncertain readout. No local model is excluded by a calculation alone. Independent priority and physical implementation remain open.
