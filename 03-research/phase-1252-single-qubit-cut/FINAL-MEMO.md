# CLOSED · One charged qubit suffices at the boundary cut

## Record check

[Design](DESIGN.md), [screen](bibliography/), [flat window](../phase-1251-charge-window-risk/FINAL-MEMO.md), [neutral obstruction](../phase-1250-last-probe-span/FINAL-MEMO.md). Keep the same one-cut problem. Throughout, weights refer to relative rail occupation. A charged qubit can be a single electron on two rails with weights zero and one at fixed total electric charge. The cut is after m=99948 launches, before one more independent attempt with survival p=4/5. Ignore the remaining 51. Permit ideal covariant processing before the cut and no further asymmetric resource. The d=1391 sine reference is consumed in the prefix instrument. Loss is squared chord, including every flag.

## QC1252A · PROVED · Finite grid erasure of internal labels

Condition on n prefix survivors. Use the normalized symmetric signal basis j and reference basis l, with real positive amplitudes a_j=√P_n(j), r_l as in CW1251A and signal phase exp(ijθ). Extend amplitudes by zero. Set M=d+1, let φ range over 2πk/M for k=0,…,M−1, and use Kraus operators

    K_{s,φ}|j,l⟩ = exp(−ijφ) |j+l−s⟩ / √(2M)

when j+l−s is zero or one, and zero otherwise. Keep φ and the qubit only. The shift s ranges from −1 through n+d−1. Each operator has definite weight shift −s. Its environment can receive the offset charge using one initial sharp unit to accommodate s=−1. The neutral outcome is invariant. Each basis vector occurs for two shifts. Off-diagonal terms in completeness require equal input total and vanish on summing the grid since then |j−j'|≤d−1. The isometry on the promised span therefore extends by an invariant complement channel. No survivor count, shift, reference, preparation label or other quantum register crosses the cut. M=1392 outcomes fit an 11-bit word.

The later rule uses the same phase grid for every n. Report φ if the next electron is erased. Otherwise measure total weight of qubit and incoming electron. Report φ on weights zero and two. On weight one use the ordered basis |1,0⟩, |0,1⟩ and after the phase compensation below measure Pauli Y with upper right entry −i. For eigenvalue y report φ+yα. This is an invariant interference measurement within one total sector. Only a fixed angle α is needed. No absolute phase measurement is assumed.

## QC1252B · PROVED · Exact risk update

Write δ=θ−φ, c=Σ r_l r_{l−1}=cos(π/(d+1)), and A_k=Σ a_j a_{j+k}. Reporting φ alone gives mean cosine c A_1: for either qubit value the grid selects adjacent j and summing shifts supplies c. For a surviving last probe, the middle sector has half the baseline cosine contribution, since for each qubit value the complementary incoming bit has probability one half. In that sector at fixed s,φ the amplitudes, up to the common factor 1/(2√M), are

    F=Σ_j a_j r_{s+1−j} exp(ijδ),
    G=Σ_j a_{j−1} r_{s+1−j} exp(ijδ).

The additional global factor exp(iφ) in the second amplitude is removed by a known diagonal phase exp(−iφ) on |0,1⟩ before measuring Y. This feed-forward is part of the middle-sector measurement and uses only the stored word. In particular a fixed laboratory Y measurement without this compensation would not implement the stated rule.

The signed contribution is sin α times the average of sin δ times the unnormalized Y expectation. The latter is 2 Im(conjugate(F)G)/(4M). The grid selects the difference of the +1 and −1 Fourier coefficients with factor 1/2. No higher terms alias because the reference support restricts frequency differences to d−1 before multiplication, so the total degree is at most d. Summing over shifts, the positive coefficient gives c Σ a_j² and the negative one c Σ a_j a_{j−2}. Hence the mean cosine including the last flag is

    c A_1 + p c [(cos α−1) A_1/2 + sin α (1−A_2)/4].

This holds pointwise in θ. All sums are over the zero extensions. The discarded environment plays no role in decoding.

## QC1252C · PROVED · Minimum quantum dimension two

For the binomial signal, 1−A_2≥2/(n+4). Indeed the absolute first moment of the signed difference a_j²−a_{j−2}² about n/2+1 is two in the sense |Σ(j−n/2−1)(a_j²−a_{j−2}²)|=2. Factoring the difference and applying Cauchy-Schwarz gives 4≤2(1−A_2)(n+4), since (a_j+a_{j−2})²≤2(a_j²+a_{j−2}²) and each shifted distribution has variance n/4. This includes n=0.

Take tan(α/2)=1/[2(mp+4)]. Averaging over n, Jensen for 1/(n+4), A_1≤1 and c>0.9999 give a reduction in chord risk from stopping at m of at least

    p [0.9999 sin α/(mp+4) − (1−cos α)].

The [rational check](checks/qubit.py) uses the [prefix bounds](../phase-1250-last-probe-span/experiments/span.txt) and gives [risk below 0.00001759995741](experiments/qubit.txt), strictly below 0.0000176. A one-dimensional quantum register with neutral classical records cannot improve on the prefix by LS1250B, even using all remaining launches. Thus two quantum dimensions suffice and are necessary at this cut. The claimed minimum does not optimize classical alphabet size. The margin is small and the estimate assumes noiseless storage and exact rotations. This is an upper bound for the qubit scheme, not proof that its risk equals the flat-window optimum.

## OPEN

Determine the loss under repeated cuts or a noisy qubit. The prefix still uses unrestricted collective processing and a prepared finite reference. The construction gives no bound on peak acquisition memory, detector bandwidth or experimental significance. Priority pending.
