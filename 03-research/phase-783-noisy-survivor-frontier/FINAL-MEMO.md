# CLOSED · Learning the rare parity background

## Record check

[782](../phase-782-survivor-frontier/FINAL-MEMO.md) assumes known attenuation and noiseless survivor rails. Here change both assumptions. [Search limits](bibliography/README.md), [exact checks](checks/background.py), [receipt](experiments/background.txt). The two-qubit spectral argument and selective pilot rule were developed during analysis. No priority claim.

## NSF1 · PROVED · Order with unknown stationary rates

Use SVF1's unit Hölder continuum, cost and control budgets. Exposure T is known. The clock rate γ>0 and rail reset probability ε in [0,1/2] are unknown but constant. Immediately after exposure, before any downstream access, independently on each surviving dual rail apply

    D(ρ)=(1−ε)ρ+ε I Tr(ρ)/2.

There are no false occupancy flags or additional noiseless systems coupled to the sample before this channel. Programs may use previous observations. Put η=exp(−γT), r=min(1,Λ/γ,S/γ²) as before, and

    D₀=max(r²,ε),    b=max(η⁴, η² r⁴/D₀, η r⁶).

Interpret the middle term as zero at r=0. A single procedure ignorant of both nuisance rates has worst expected quotient squared chord error over fields and offset histories at most a constant times

    min(1, (Nb)^(−2β/(2β+1)) + 1/(Nb h²)).

Even knowing both rates cannot improve the order at any fixed rates. Constants are independent of the rates. For r>0 the two-hit scale dominates between η=r²D₀ and η=r²/√D₀. Thus when ε exceeds r² its information order falls from η²r² to η²r⁴/ε. This is an order statement for local rail depolarization, not a conclusion about every false-count channel.

## NSF2 · PROVED · Two-slot spectral floor

For the converse take the independent offset average as in SVF2. Its bounds persist under downstream channels by retaining purifying environments. The three-hit term η³r² is at most the geometric mean of η⁴ and η²r⁴/D₀ since D₀≤1. Only the two-hit bound needs tightening.

Fix a surviving pair. Consider first small r. Up to the last removal time L, the SVF2 interaction-picture norm integral A satisfies E A=O(r), E A²=O(r²). Later pair controls may be arbitrarily large in integrated norm. Absorb them into the final two-slot test at each fixed lifetime history. Its norm stays at most one. In the backward expansion through first order before L, every term touches at most three input bits. Hence it has zero pairing with the change in the two complementary coherences, which has trace norm ≤|d| for phase difference change d. The second-order integral remainder is bounded by 2A². Averaging shows trace norm change O(r²|d|) of the surviving density.

With all pair terms removed before L the reduced input to subsequent evolution has maximum eigenvalue at most 1/2. Indeed each two-bit marginal is either uniform on 00,11 or uniform on all four strings. Local rotations preserve its spectrum. Restoring the interactions up to L changes trace norm by at most 2A, and subsequent pair unitaries preserve this bound. Convexity gives maximum eigenvalue ≤1/2+2 E A≤3/4 for sufficiently small absolute r.

For any such two-qubit state ρ and unit test vector v put P=|v⟩⟨v|. The contribution from exactly one reset to the expectation in v is

    ε(1−ε) Tr[ρ (P_A ⊗ I + I ⊗ P_B)]/2,

where subscripts denote marginals. If v has smaller squared Schmidt coefficient q, the operator in parentheses has eigenvalues 2q,1,1,2−2q. At most 3/4 of ρ lies on the lowest eigenvector. The trace is therefore at least 1/4, even if late controls have entangled the two survivors. The output minimum eigenvalue is at least ε/16. For ε>0 the square-root purification calculation in SVF2 now bounds overlap deficit by O(r⁴ d²/ε). Combine with O(r² d²) from SVF2. For r above the fixed small cutoff that earlier bound alone suffices up to a universal factor. This proves the per-query deficit O(b d²), so the SVF2 adaptive transfer gives the lower bound.

## NSF3 · PROVED · Gain-free records

For a complex ratio z=exp(iΔ) we need an observation with mean g z, g positive and independent of endpoints, and relative second moment E|Y|²/g² bounded by a constant divided by the selected branch scale. The gains need never be computed.

* Four hits. Use no interactions. Measure the real or imaginary quadrature of |0011⟩⟨1100| on the full-survival event, choosing signs to recover z. Each Hermitian sum with its adjoint has norm one and is zero outside the two words. Every factor of the off-diagonal is traceless, so the mean is attenuated by (1−ε)⁴. A fair quadrature with the corresponding complex weight has gain proportional to η⁴(1−ε)⁴ and second moment at most η⁴. The observable preserves total logical excitation and rejects offset-dependent coherences.
* Two hits. Use SVF3 and denote the probability of an odd result before noise by a−c cos(Δ+φ). A reset is a bit flip of probability ε/2 in the counting basis. Thus the new probability is p+(1−ε)²(a−c cos(Δ+φ)), with p=ε(1−ε/2). Use minus the odd flag times exp(−iφ) on the specified survivor set, zero otherwise, with the four uniform phases. Gain is η²(1−η)²(1−ε)² c/2 and second moment is η²(1−η)²[p+(1−ε)² a]. When a,c are comparable to r² and η≤1/4 this gives the required order.
* One hit. Use SVF4 with just slot one alive. Reset multiplies the signed mean by 1−ε. Random quadratures with unit complex weights give gain comparable to η r³ and second moment at most η whenever the stopped pulses attain the SVF4 bounds.

These formulas are independent of common offset. For a chain of measured edges divide each edge average conceptually by its gain. The final projection of the path product onto the circle is unchanged because the omitted divisors are positive, including with a fixed zero tie convention. Thus SVF4's second moment proof works without gain estimates.

## NSF4 · PROVED · Paid choice of branch and schedule

For bounded small N use a constant estimate. Otherwise reserve n=floor(N/3) attempts with controls off. Estimate η by the survival fraction of slot one. On the same pilots let U be the fraction with both first-packet slots surviving and disagreeing, irrespective of the others. These are Bernoulli observations of mean η²p since the two input bits agree. Dependence between the two estimates is harmless. Denote estimates by hats, writing Ũ for the latter.

The event |η̂−η|≤η/2 fails with probability ≤4/(nη) by variance. Since b≤η this costs O(1/(Nb)). On failure of any computational prerequisite such as zero estimated survival, use a fixed output. On the good event:

1. If η̂>1/64 use four hits with design scale η̂⁴. Since η≥1/96, this is within universal factors of b and the four-hit rate suffices.
2. Otherwise η≤1/32. Put γ̂=−log(η̂)/T and compute r̂ by substitution. Then γ̂/γ lies between 1/2 and 2, so r̂ and r are within factors four. Use the SVF triangular pulses with duration 1/γ̂ and peak γ̂ r̂/4. They meet the actual amplitude and slew budgets by definition and two intervals fit since γ̂T≥log 64. A lost slot lasts through both intervals with conditional probability at least exp(−2γ/γ̂)−η. To bound this uniformly use γ/γ̂=1+log(η̂/η)/log(1/η̂)≤1+log(3/2)/log 64<5/4. Hence the probability exceeds exp(−5/2)−1/32>0. All required stopped moments in NSF3 retain their orders.
3. Form plug-in values for the outer scales η⁴,η r⁶ and the ideal middle ceiling η²r². If the estimated ceiling does not exceed the larger estimated outer scale, ignore the middle branch. The selected outer branch then attains b within constants. Otherwise η²r² is at least a universal constant times b. Estimate D₀ by max(r̂²,Ũ/η̂²). Indeed the pilot event

       |Ũ−η²p| ≤ η² max(r²,p)/2

   fails with probability at most 4/(nη² max(r²,p)) by Bernoulli variance. In the regime where needed this is O(1/(Nb)). This argument uses an unconditional deviation bound intersected with the selection event, without assuming independent estimates. On success either p≤r² and the r̂ floor suffices or p>r² and the background is estimated within constants. Since 3ε/4≤p≤ε, the estimated D₀ is comparable to the true one. Choose the largest of the three plug-in scales.

Use the remaining attempts with the LPM2 chain, replacing its effective budget by remaining sample size times the selected estimated scale. On the good events this is within constant factors of Nb and the corresponding branch has relative second moment O(1/b). The SVF4 bounds apply conditionally on pilots. If the estimated target is large or allocations vanish use the diameter bound as in LPM2. The bad events cost at most four times their probability, absorbed by the clipped risk since h≤1/2. This proves NSF1. Numerical checks concern identities and regime ordering only.

Next test survival-flag contamination. A reset within an occupied rail preserves the very branch label used in both calibration and the rare-event analysis.
