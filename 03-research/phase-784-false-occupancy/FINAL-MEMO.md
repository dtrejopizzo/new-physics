# CLOSED · When an occupied flag need not mean survival

## Record check

[783](../phase-783-noisy-survivor-frontier/FINAL-MEMO.md) NSF1–4 assumes accurate flags. [782](../phase-782-survivor-frontier/FINAL-MEMO.md) SVF2–4 supplies the hidden-clock estimates and admissible pulses. [Search limits](bibliography/README.md), [check](checks/flags.py), [receipt](experiments/flags.txt). The two posterior cases and calibration split were selected during analysis. No priority or hardware claim.

## FOC1 · PROVED · Effective survival

Use the NSF1 experiment, including unknown stationary γ and rail reset probability ε≤1/2. After exposure and rail reset, each empty slot independently reports an occupied maximally mixed rail with unknown probability d≤1/2. This is an incoherent channel before downstream processing. There is no origin tag, no extra attenuation of true survivors and no coherent access to the environment. Empty input trials with the same electronics are allowed and charged one attempt each. The model does not cover arbitrary detector clicks after a freely chosen measurement.

Write η=exp(−γT), r=min(1,Λ/γ,S/γ²) as in NSF1, and define

    p=η+(1−η)d,     λ=η/p,     t=pλ²=η²/p,
    D=max(r², ε, 1−λ),     b=max(t⁴, t²r⁴/D, t r⁶).

Use zero for the middle term at r=0. Here p is reported occupancy and λ is the probability of true survival given occupancy. The optimal worst-case squared chord risk modulo one phase on the LPM1 unit Hölder class, exponent β and maximum pair separation h, has order

    min(1, (Nb)^(−2β/(2β+1)) + 1/(Nb h²)).

The lower bound allows known rates, adaptive classical queries and downstream quantum memory. One procedure unaware of γ, ε and d attains this order including pilots. Constants are uniform in the three rates. The two-hit term wins the scale comparison for r>0 when r²D≤t≤r²/√D. If λ≤1/2, D≥1/2 and b is within a factor two of max(t⁴,t r⁶), since t²r⁴ is the weighted geometric mean of t⁴ and t r⁶ with weights 1/3 and 2/3. Thus there is no distinct intermediate order in that regime. At d=0 the NSF1 law returns. For fixed d>0 and fixed positive r as η tends to zero the best scale falls from order η to order η². With r=0 it falls from η⁴ to η⁸.

## FOC2 · PROVED · Converse after mixing hidden patterns

Average independent offsets as in SVF2. Conditional on a reported set J of size j, each member independently belongs to the true set I with probability λ. Other positions in J carry I₂/2. The complement of J is certainly lost. Conditional on I the actual histories are those of SVF2 because false fills are independent of removal times. A specified J has probability p^j(1−p)^(4−j), independent of phase. Let x denote the change in the queried relative phase for two fields.

For k=|I|≥1 the trace norm change in the true output conditional on I is at most C r^(4−k)|x|. For r<1 and k<4 use the backward expansion of LDC3 up to the last loss as in NSF2. A test on k survivors requires at least 4−k pair commutators to reach every input slot. The remainder is bounded by (2A)^(4−k)/(4−k)! times the input trace norm change ≤|x|, where E A^(4−k)≤C r^(4−k) by SVF2. For k=4 or r=1 use contraction directly. Vacuum carries no change. Here and below C denotes absolute constants.

**λ≤1/2.** The all-false component gives a minimum eigenvalue ≥(1−λ)^j/2^j≥1/256 on the reported space. By the square-root purification argument of NSF2, overlap deficit is bounded by a constant times squared trace norm change. Sum the hidden contributions before squaring. By the finite sum inequality this costs at most

    C x² sum_{k=1}^j λ^(2k) r^(2(4−k)).

Average over J. For each k, probability of j≥k is at most 16p^k. This gives C x² times the sum of t^k r^(2(4−k)), bounded by 4C x² max(t⁴,t r⁶) by geometric interpolation.

**λ>1/2.** Now p and η are within constant factors of t. For j other than two reveal I to bound the deficit. Unconditional true counts k=1,3,4 cost at most C x² times ηr⁶, η³r², η⁴ respectively by SVF2. The third-count scale is bounded by the geometric mean of η⁴ and η²r⁴. True k=2 with j≥3 costs at most C x²p³r² by SVF2 and reported frequency. All are controlled by b.

For j=2 the conditional trace norm change is at most C r²|x| by the preceding support bound. At small absolute r a true pair has post-reset minimum eigenvalue ≥ε/16 by NSF2. A true singleton has minimum eigenvalue ≥1/4 before reset by SVF2 and a false partner has density I₂/2. Thus the mixture has minimum eigenvalue at least λ²ε/16+2λ(1−λ)/8. When ε or 1−λ is positive, square-root purification gives deficit ≤C x² r⁴/max(ε,1−λ). Independently revealing I gives ≤C x²r². Take the better bound, using only the latter at a zero noise floor. For r bounded away from zero the latter suffices up to constants. Multiplying by reported frequency gives the middle scale.

Purify each reported flag with common weights and align branch overlap phases. This proves the query deficit ≤C b x². Empty trials have zero deficit. The branch-overlap proof of LPM3 and the two alternatives in SVF2 now give the claimed adaptive lower rate.

## FOC3 · PROVED · Contrasts with unknown origins

Use NSF3 random quadratures, with reported sets replacing true sets. All gains below are positive and independent of endpoint labels. For small η the pulses are those described in FOC4.

* Four reported hits. The observable joining 0011 and 1100 is traceless on every individual slot, so any false fill kills its expectation. The gain is proportional to η⁴(1−ε)⁴ and the second moment ≤p⁴. The relative second moment is O(1/t⁴).
* Exactly the first two reported. If either is false the odd probability is 1/2. Otherwise the NSF3 parity formula applies. Given the report the probability is P₀+λ²(1−ε)²(a−c cos(Δ+φ)) with P₀=[1−λ²(1−ε)²]/2 and a,c of order r². Random phase demodulation cancels P₀ and a. The unsigned event frequency is at most C p²D and the complex gain is comparable to p²λ²r² since 1−p is bounded below in the small η regime. Relative second moment is O(D/(t²r⁴)).
* Only slot one reported. A false singleton has zero signed mean. The gain is comparable to pλr³ and the second moment ≤p, giving relative second moment O(1/(t r⁶)).

Use branches with positive scale only. These statements hold for arbitrary fresh offsets since the readouts depend only on relative phase. Reported erasures never require observing the lost paths.

## FOC4 · PROVED · Paid calibration

Use n=floor(N/4) empty trials and n idle source trials. In each group take the slot-one occupancy fraction, giving d̂ and p̂ respectively. In idle source trials also take the fraction Ũ where the first two slots both report and disagree, ignoring the other flags. Its mean is p²P₀ since the pair within one packet originally agrees. This measures the combined floor directly. Use a constant output for bounded small N or undefined estimates. Clip d̂ to [0,1/2] and η̂=(p̂−d̂)/(1−d̂) to [0,1].

With probability at least 1−C/(Nt), both occupancy errors are ≤η/16, by variance ≤p/n for each sample mean and t=η²/p. On this event p̂ is within relative error 1/16 and |η̂−η|≤η/4 by subtraction. Thus t̂=η̂²/p̂ is comparable to t. If η̂>1/64 use four hits with scale t̂⁴. Then η and t are bounded below by absolute constants so this is within constant factors of optimal. Otherwise η≤1/32 and 1−p≥(1−η)/2. With γ̂=−log(η̂)/T the pulse choice in NSF4 respects both true hardware bounds, fits the exposure and has r̂ comparable to r. The conditional full-pulse probabilities are bounded below there independently of origin errors.

Compute plug-in outer scales t⁴ and t r⁶ and ceiling t²r². When the ceiling estimate is below the larger estimated outer term use that outer branch. Otherwise t²r²≥c b for an absolute c>0. Estimate D by max(r̂²,Ũ/p̂²). Indeed

    max(ε,1−λ)/2 ≤ P₀ ≤ 2 max(ε,1−λ).

The unconditional deviation probability for |Ũ−p²P₀|>p² max(P₀,r²)/2 is at most 4/(n p² max(P₀,r²)) by Bernoulli variance. When the ceiling comparison can require this estimate on the good occupancy event, this probability is O(1/(Nb)) since p≥t. This uses no independence between the pilot estimates. Outside that deviation the estimated D is comparable to D, by the r̂² floor for P₀≤r² and relative accuracy otherwise. Select the largest plug-in term.

The remaining N−2n trials suffice for the NSF3 path product allocation using the selected estimated scale. Conditional on good pilots this scale is comparable to b and each mean-normalized edge observation has second moment ≤C/b. Actual normalization is unnecessary because of nearest-unit projection. The SVF4 allocation yields the asserted rate. Bad pilot events cost at most the diameter squared times O(1/(Nb)), absorbed by the clipped rate. The exact check covers algebraic comparisons only.

Next test correlated false fills. A common electronics burst can raise multi-slot background probabilities above powers of p and invalidate both posterior factorization and the contrast variance bound.
