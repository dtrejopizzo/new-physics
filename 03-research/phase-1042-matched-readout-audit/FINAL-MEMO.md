# CLOSED · Matched simulation and a robust correlated count bound

## Record check

[1041](../phase-1041-finite-shared-readout/FINAL-MEMO.md) routes 1041-1 and 1041-2 reopen for errors and matched access. [721](../phase-721-local-signal-comparison/FINAL-MEMO.md) treated different orbitals. [Design](DESIGN.md), [search](bibliography/), [checks](checks/audit.py), [receipt](experiments/audit.txt). The constants and projection radius were chosen during analysis. Priority OPEN.

## MRA1042A · NO-GO · No separation by the nominal receiver

Use the actual joint state of the 1041 source including the shared thermal stream. Define the matched class to retain in each slot the source memory and its normalized emitted envelope g at the output of the source. It pays the same transmission, capture and detector channels, storage and control schedule. This plane is spanned by the source column at phases zero and π, since its memory and field coefficients are nonzero and only the memory rotates. It need not include the full covariance derivative range.

The reversed capture row of FSR1041A equals √κ times the transmitted g annihilator plus √(1−κ) times the initial receiver mode (up to a fixed phase). Its coefficient on the incoming receiver auxiliary is zero. This identity holds for every slot, so the entire tuple of accessible annihilators is a linear function of the retained plane tuple and the very same independent loss and receiver inputs. A matched receiver can implement this map with the identical causal controls. Pulling back any downstream effect gives the same probabilities, even with joint pilot correlations, arbitrary processing and arbitrary input states. This concerns all count strings, not just local Fisher information. No strict advantage over the best matched receiver follows from any risk achieved by this nominal protocol. A class required to tolerate deviations including zero cannot claim uniform strict separation from this simulation. Specific misaligned receivers may inadvertently sample other modes.

## MRA1042B · PROVED · Concentration without slot independence

Assume any joint gauge-invariant quasifree state on the detected modes after all fixed passive transformations. Include vacuum loss inputs before restricting. In one group of m slots let X be the total difference of the two occupation counts. Its matrix B on the 2m detected modes is diagonal with m entries +1 and m entries −1. With covariance C, the determinant expansion of products of occupations gives

    E exp(tX) = det(I−C+C exp(tB)).

For a strict contraction with C positive definite write R=C(I−C)⁻¹. Exponential tilting by t gives the same occupation law with odds matrix exp(tB/2) R exp(tB/2): factor out det(I−C), use determinant cyclicity and commute diagonal generating matrices. Thus every real tilt has some positive contraction covariance D. The log generating function has second derivative equal to the tilted variance

    Tr(D B²)−Tr(D B D B) ≤ m.

Indeed write D=I/2+Y. The expression is m/2−Tr(Y B Y B)≤m/2+||Y||²_HS≤m. Twice integrating at zero bounds the centered generating function by exp(mt²/2). Approximation by (1−2ε)C+εI extends the bound to singular C by finite determinant continuity. Optimizing the exponential Markov bound gives

    Pr(|X−E X|≥s) ≤ 2 exp(−s²/(2m)).

The variance bound also holds at zero tilt. No independence between groups is used. Arbitrarily varying fixed analyzer errors are allowed, but record-dependent changes and unrestricted mixtures of quasifree states need separate justification.

## MRA1042C · PROVED · Error envelope for the entire circle

Use m=25000 in each of the four groups from 1041. Within each arm let A≥0.30 be an unknown common amplitude. Suppose the mean vector of the two group averages differs from A times the unit direction by at most 0.038 A in Euclidean norm. The directions are θ+δ and δ for arbitrary stable offset δ. Divide by A only for analysis; normalize the observed vector to a unit direction with any unit fallback. Write x for the divided vector, u for its true unit direction. Then

    E ||x−u||² ≤ 2/(m A²)+0.038².

The event ||x−u||>0.30 implies a centered coordinate fluctuation above (0.30−0.038)/√2. By MRA1042B its probability is at most 4 exp(−m A²(0.30−0.038)²/4). On the complementary disk the angle φ to u is acute, |sin φ|≤||x−u|| by projection onto the ray, and cos φ≥√(1−0.30²). Thus the normalized squared chord error is bounded by 2||x−u||²/(1+cos φ)≤1.025||x−u||². Elsewhere it is at most four.

Multiply the signal direction by the conjugate pilot direction. The squared loss is bounded by twice the sum of the two normalized losses. The resulting worst-case expected squared chord error is at most

    4·1.025 (2/(m·0.30²)+0.038²) + 64 exp(−38) < 0.00957.

At the nominal 1041 point A=0.32 and zero bias the same argument gives <0.00321. These are tightened upper bounds, not observed improvements in the apparatus. The criterion allows systematic error; it does not infer an error bound from the records.

## MRA1042D · CONDITIONAL · From controls to the mean envelope

Keep the source transformation exact, thermal reflection as in 1041, and t=κ=d=0.8. Replace each initially occupied source memory by an independent diagonal mode of common occupation s in [0.97,1]. The ideal two-mode coherence becomes (s−1/2)/2. The difference amplitude is A=d√(tκ)(s−1/2)≥0.3008. Independent diagonal receiver memory fillings also give zero nominal contribution to the difference mean because the analyzer reads only the cross term. The instrument remains quasifree. This statement does not price the cost of supplying these modes.

For each detected output suppose the actual normalized input row differs from its ideal row by at most 0.004 in Hilbert norm, allowing arbitrary phases on individual rows. Use a common one-particle input space including losses. Each occupation mean changes by at most 0.004: subtract I/2 from the input covariance, whose centered norm is at most 1/2, then subtract the two quadratic forms. The difference count changes by at most 0.008 and the two-coordinate shift by at most √2·0.008<0.038·0.30.

One sufficient realization is an integrated receiver hopping error ≤0.004 in each slot with other readout controls ideal. In the single-particle dynamics the perturbation is the skew two-level coupling with norm equal to the absolute hopping error. Duhamel integration against the contractive terminal map and the internal amplitude of norm at most one bounds the terminal row difference by this integral. For each slot compare to the ideal control on that slot only, keeping the actual input auxiliary from previous slots. The ideal terminal row annihilates this auxiliary exactly, so there is no accumulated error in this comparison. Subsequent passive mixing and vacuum losses cannot increase that single changed row contribution. Additional analyzer row errors may share the same 0.004 allowance by triangle inequality. External phase drift, nonthermal inputs, source waveform errors and memory decay are not automatically covered.

## Decision

Retain 1041 as a robust implementation benchmark. Stop treating this two-mode readout as a candidate for strict matched advantage. The next dependency is a phase-sensitive record outside the emitted plane. Test a third orthogonal thermal mode against the optimal two-mode experiment, including joint temporal correlations and the cost of an additional counter. A local information increase alone will not prove a block advantage.
