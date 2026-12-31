# CLOSED · A suffix-independent obstruction to repeated small memories

## Record check

[Design](DESIGN.md), [screen](bibliography/), [charge program](../phase-1251-charge-window-risk/FINAL-MEMO.md), [single probe](../phase-1252-single-qubit-cut/FINAL-MEMO.md). Use the ideal single-cut model, a positive sine reference already in the prefix, no external phase resource later, independent flagged probe survival p and squared chord risk. Count width w=max weight minus min weight in the retained register, allowing arbitrary neutral multiplicities and classical records. Weight gaps count toward width. This does not price dimension for arbitrary nonconsecutive representations.

## SI1253A · PROVED · Discrete location bound

At a cut after k launches let n be the surviving prefix count. With the notation of CW1251A put

    f_l(s)=Σ_j P_n(j) x_{s,j,l},    b_l=r_l r_{l−1},    c=Σ_{l=1}^{d−1} b_l.

Each f_l is a probability law of S=J+l−U, with J binomial(n,1/2) and 0≤U≤w possibly dependent on J,l. The variables are a mathematical coupling from the Kraus column norms, not a measurement of J. For any suffix size, Cauchy-Schwarz over total signal weight in CW1251A bounds the reward above by Σ_l b_l Σ_s √(f_l(s) f_{l−1}(s)). Indeed summing B over the total signal weight gives f_l independently of the number of future probes. Thus risk is at least 2−2c plus the weighted squared distance of neighboring square roots.

Let u_l=E_l U. The weighted sum of adjacent mean differences of S is

    Σ_l b_l(1−u_l+u_{l−1}) ≥ c−w max_l b_l.

This follows by summation by parts with zero boundary weights: b_l is unimodal by the sine product identity and its total downward variation is its maximum. Subtract the same center z_l=n/2+l−1/2−w/2 on both sides of each difference. Factor f_l−f_{l−1} into difference and sum of roots and apply weighted Cauchy-Schwarz. Its second factor squared is at most

    Σ_l 2b_l [E_l(S−z_l)²+E_{l−1}(S−z_l)²]
    ≤ c [n+2w√n+w²+1+2w].

Indeed the centered binomial part has variance n/4, the remainder w/2−U has modulus ≤w/2, and the constant ±1/2 contributes at most 1/4+w/2 beyond the square of their sum in L². The first factor squared is the risk excess lower bound above. Since c≤1 and max b_l≤2/(d+1), averaging over flags gives

    R ≥ 2−2c + (c−2w/(d+1))_+² / [(√(kp)+w)²+1+2w].

Use Jensen first for the reciprocal and then for the square root. The same argument applies to arbitrary repeated compression by cutting at any single time and granting unrestricted later covariant processing. No rare all-survival history is used.

For d=1391, p=4/5 and target 0.0000176 the [rational bounds](checks/suffix.py) exclude width one through launch 98952. At launches 50000 and 90000 widths at least 59 and 11 respectively are necessary. These mean capacities of at least 60 and 12 levels for contiguous ladders. They do not assert occupancy of all intervening values. In particular a single adjacent-weight qubit throughout fails regardless of classical storage. More generally for d/√N tending to a positive constant λ and k/N tending to β>0, width o(√N) forces liminf N R ≥ π²/λ²+1/(βp) by the cosine expansion. It cannot attain the full ideal leading coefficient at β<1 (SR1241B gives π²/λ²+1/p). This is a charge-width obstruction even with arbitrary neutral quantum memory.

## SI1253B · PROVED · A qubit update against a collective suffix

At k=99947 compress by QC1252A. Keep only the classical grid word and one adjacent-weight qubit at the cut. Now grant coherent access to all later survivors, count m, and use their symmetric weight basis h with real binomial amplitudes a_h(m). In each interior total sector h=1,…,m pair |1,h−1⟩ with |0,h⟩. Compensate the latter by exp(−iφ), measure Y and report φ±α in eigenvalue order, just as in QC1252B. In unpaired sectors report φ. Erasures cost launches. After removing exp(i(h−1)θ) the two amplitudes are precisely the former F,G scaled by a_{h−1}(m),a_h(m) with common factor 1/√(2M). Thus the signed interference term is multiplied relative to the single-probe case by 2A_1(m) where A_j(n) denotes binomial amplitude affinity at shift j. Summing diagonal weights over the interior leaves fraction 1−2^(−m) of the baseline cosine on each side, also valid for m=0. Hence the pointwise risk improvement over stopping is

    c [sin α A_1(m)(1−A_2(n)) − 2(1−cos α)(1−2^(−m)) A_1(n)].

By independence, SR1241B's bound A_1(m)≥1−1/(m+1), the binomial reciprocal identity and QC1252C, the average gain is at least 2v sin α−2(1−cos α) for

    v = c_lower [1−1/(54p)]/(kp+4).

Here c_lower is the Machin enclosure lower endpoint for the reference cosine. Set tan(α/2)=v/2, giving gain at least v²/(1+v²/4). Applying [LS1250B](../phase-1250-last-probe-span/FINAL-MEMO.md) at the updated k yields [risk below 0.000017599996](experiments/suffix.txt). The cut and constants were chosen after derivation. A neutral cut fails here by monotonicity. This is a single-cut protocol with an unrestricted suffix, not a one-qubit implementation across the following 53 launches.

## OPEN

The last excluded and first constructed single-qubit times are bounds. Neither locates an exact transition. A useful next comparison is a streaming upper bound on the width needed at all cuts rather than further refinement of the final launch index. Noise, actual control costs and priority remain open.
