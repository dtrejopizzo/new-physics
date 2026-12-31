# CLOSED · Source lifetime and the sign of the variance correction

## Record check

[678-1](../phase-678-correlated-pair/FINAL-MEMO.md) assumed a conditional signed budget. Here a causal source independent of the measurement schedule implies a bound in expectation. [Search limits](bibliography/README.md). The reset channel, pilot cut and sign examples were selected during analysis. [Rational checks](checks/renewal.py), [receipt](experiments/renewal.txt). No priority claim.

## RNS1 · PROVED · A source with two pending electron registers

Use CSP2's iid flags and two eight-mode densities ρ_i with Pauli vectors x_i of norm ≤r=.15. Retain a separate pending register for each label. The shared start probability s and closing probability h are fixed in the unit interval with h>0. On each occurrence of its label an empty controller starts a link with probability s, emitting half of

    Φ_i = Σ_j √λ_j |e_j⟩ |e_j⟩,       ρ_i = Σ_j λ_j |e_j⟩⟨e_j|,

and storing the other half. Otherwise emit a fresh ρ_i. A pending controller closes with probability h, emitting the stored half and returning to empty. Otherwise it emits a fresh ρ_i and stays pending. The source uses its own fixed eigenbasis, including any choice within degeneracies. Neither that basis nor the internal controller record is given to the estimator. All coins are independent of input states, labels and detector. Start each controller pending with probability s/(s+h), with an unpaired stored marginal ρ_i. This is stationary since the incoming and outgoing link rates agree. No simultaneous start and close occurs on one occurrence. End effects are handled by tracing unfinished links.

At every global interarrival gap let an occupied source register undergo the channel

    Λ_i(X)=w X+(1−w) Tr(X)ρ_i,     0≤w≤1.

This is replacement by a fresh source sample at a random reset, preserving the marginal. It can be realized by an independent swap with a source ancilla with probability 1−w. A Poisson reset rate γ over gap Δ gives w=exp(−γΔ). This is source memory, separate from the receiver carry. No universal bath coupling to an unknown state is assumed.

Conditional on the full flag string, pair j,k of equal label i has label-occurrence distance d≥1 and global gap ℓ=k−j≥d. The stationary start rate is b=sh/(s+h). With probability b h(1−h)^(d−1) the sites are the ends of one link. Otherwise their joint reduced state is the product since every distinct link has the same marginal at either end. Survival of the link contributes w^ℓ. Thus

    c_jk = (7−‖x_i‖²) b h (1−h)^(d−1) w^ℓ.

Indeed swap has mean one on Φ_i and (1+‖x_i‖²)/8 on the product. This derivation uses no receiver pairing information.

Use the smooth positive-band orbitals and ordered CAR embedding of CSP3, with separate banks for pending registers. In the one-electron-per-bank sector the preparation is a local amplitude preparation Σ√λ_j |j⟩ followed by controlled addition of j modulo eight on a blank bank and eigenbasis rotations on both. A controlled permutation decomposes into rail exchanges conditioned on occupation as in [673](../phase-673-compressed-pair/FINAL-MEMO.md). The construction preserves charge with occupied fresh ancillas and discarded outputs. It assumes programmable source banks and ideal mode transport. At s=h=w=1 and ρ_i=I/8 consecutive same-label occurrences have Bell fidelity 1/2+1/128, greater than 1/8, the product-vector maximum by Cauchy–Schwarz and hence the separable maximum. The source family contains genuinely entangled emitted states.

## RNS2 · PROVED · A uniform guarantee without a measured swap budget

Write D for the signed left side of CSP2's budget, P for receiver matches, and sum over all equal-label pairs. Algebraically

    D = 2 Σ_all c_jk −19 Σ_P c_jk −17 Σ_P ‖x_i‖².

Every start site has at most one future occurrence at each distance d. Consequently Σ_all c_jk≤7 N b w by the geometric series. Every greedy match is adjacent in global time, because on mismatch the older register is read and replaced. Hence each matched covariance is at least (7−r²)b h w. From [677](../phase-677-unknown-flags/FINAL-MEMO.md) the expected singleton fraction is at most 1/3+1/B for frame length B=2496. Thus E|P|/N≥m=1/3−1/(2B). Setting C=19(7−r²)m gives

    E D/N ≤ b w (14−C h).

For h≥1/3 this is nonpositive. Uniformly it is at most one: when the bracket is positive use b≤h/(1+h) and 13h−C h²≤1 by 13²<4C. The latter case also covers arbitrarily slow closing by taking the limit. This is an expectation over labels. The proof does not assert the conditional budget on every string. CSP2 uses the budget linearly in the variance after conditioning and the conditional mean is unchanged, so this expectation suffices.

The fair product subfamily s=0 still supplies the separate lower bound. For the same full-density loss and 99840 slots the exact constants in the receipt give a minimax ratio below .9933 uniformly, and .9914 for the restricted family h≥1/3. These are small finite worst-case margins, not pointwise gains for every source. The result uses ideal receiver memory and does not combine the noisy result of 677 with CSP2.

## RNS3 · PROVED · Reversal at fixed nearest-neighbor geometry

Take a single label, x=0, s,h,w positive. All N live sites are paired since B is even. Set q=(1−h)w. The exact correction is

    D/(7 N b h w)=2 Σ_{d=1}^{N−1} (1−d/N) q^(d−1) −19/2.

Compared with the product source this is the actual change in the summed variance trace in units of 7 N b h w: the group means vanish and all remaining terms are equal. The sum equals 1/(1−q)−(1−q^N)/(N(1−q)²) by finite summation. It is strictly increasing for N≥3. At N=97344 the expression has exactly one zero between zero and one by the endpoint signs. For fixed q<1 the limiting zero is 15/19, with finite correction bounded by 2/(N(1−q)²) in the displayed expression. Monotonicity and opposite signs at any fixed points bracketing 15/19 prove convergence.

At h=.1, w=1 gives a positive correction, while w=.5 gives a negative one. This compares the same ideal unprojected linear report against product emission at identical marginal density. It does not imply that intentionally decohering arbitrary sources improves estimation or that projection preserves the sign.

## RNS4 · CONDITIONAL · Separate check of the closing controller

The unconditional guarantee needs no pilot. If independent forced-pending test slots are available with the same h, use the remaining 160 slots out of 100000, one controller bit per slot, and accept the faster-closing regime at 80 or more successes. For h≤1/3 the false acceptance probability is below 10/10^6 by the exact binomial tail at 1/3 and monotonicity by shared uniform coins. At h≥.6 the miss probability is below 4158/10^6. Run after data collection without altering the estimator. This checks only the controller coin under the stated stationarity and forcing assumptions. The restricted-family risk bound is not a posterior guarantee following acceptance. The pilots do not test reset physics, link fidelity or conditional independence. The minimax comparison above uses 99840 slots on both sides without pilots.

## OPEN

Quantify receiver decoherence when the waiting electron is already correlated with a future arrival. Determine whether the sign change is observable with output-only calibration and a charged run length. No external validation or novelty verdict follows.
