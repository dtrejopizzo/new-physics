# CLOSED · Approaching the assisted exponent at polynomial peak

## Record check

[219-1](../phase-219-sea-assisted-phase/FINAL-MEMO.md) reopens with errors corrected across blocks. The sea pairs are not assumed independent, even after local capture. [Search](bibliography/). Priority OPEN.

## CNS1 · PROVED · A correlated symbol error bound

Use the sharp sea, access and ideal local operations of SAP1. Start with a reference experiment in which the mirror register alone is loaded from the unexcited sea with equal intensity η_s into initially empty levels. Use l blocks of b mirrored pairs each with the logarithmic waveforms of [211](../phase-211-logarithmic-apertures/FINAL-MEMO.md), of fixed log length L. In the balanced plus and minus orbitals defined by the matched covariance, the probability of a wrong occupation in either direction is at most

    q = 8π/L² + (1−η_s).

Let P_i project onto the exact target occupation word of block i (all plus occupied, minus empty), Q_i=I−P_i. For any set of s blocks,

    expectation of ∏ Q_i ≤ (2b q^(1/2))^s.

Indeed the commuting occupation events require at least one wrong orbital in each block. Choose one per block in at most (2b)^s ways. At least half the chosen errors have the same type. For occupancies their joint probability is the determinant of the compressed covariance by Wick, for holes the determinant of its complement by expanding the product of vacancies. Each is bounded by the product of its diagonal entries by Gram orthogonalization. Discard the other type. This argument permits arbitrary correlations of the selected quasifree modes.

In each block send one of four symbols by the two-level procedure of SAP2: measure local number, pair the complementary subsets within each number sector in matching order, and use a full pair as a logical Bell pair. The sender sends exactly one dual-rail qubit with fixed particle number, using a local supply also on singleton failures. The receiver maps unmatched local cases to a fixed answer. There is no comparison of sector flags. On the ideal block word at most b+1 of 2^b subsets are unmatched. Thus the symbol error effect E_i for each fixed symbol satisfies

    0≤E_i≤I,   P_i E_i P_i ≤ p P_i,    p=(b+1) 2^(−b).

The effects pertain to disjoint blocks, with no dependence on other outcomes. They are even on each block: local number is measured first, communication uses fixed charge, and all operations within a local sector are number preserving with fixed-charge ancillas. Grouping modes by block therefore makes joint errors products of ordinary effects, with no Jordan-Wigner strings on other blocks. Within each block the known complementary-subset signs are corrected as in SAP2.

Even when E_i and P_i fail to commute, for a purification vector ψ expand ∏√E_i ψ by inserting P_i+Q_i on its right for every chosen block. The term with t bad projectors has norm at most p^((s−t)/2) (2b q^(1/2))^(t/2) by the preceding two estimates and contraction on the bad blocks. Summing norms then squaring proves

    Pr(all s specified symbol errors) ≤ (√p + √(2b) q^(1/4))^(2s).

No actual global projection onto the ideal word is used.

## CNS2 · PROVED · Polynomial resource family

Fix 0<ζ<2. For d≥2 put l=floor(log₂ d). Work with fixed constants independent of d,N,M. Choose 0<ρ<1/4 so that

    2ρ log₂(1/ρ) + log₂(1+3ρ) ≤ ζ/2.

Such ρ exist by the zero limit. Take K=ceil(5/ρ)+1, choose integer b with p≤2^(−2K), set q₀=(2^(−K)/√(2b))^4, η_s=1−q₀/2, L=√(16π/q₀). Then q≤q₀. Use l qubits of the bridge (dimension 2^l≤d). Greedily select quaternary words of length l, deleting the ball of radius 2 floor(ρl) at each choice. The deleted volume is at most

    Σ_{j≤2ρl} binom(l,j) 3^j ≤ ρ^(−2ρl) (1+3ρ)^l.

Thus there are D≥2^((2−ζ/2)l) words with disjoint decoding balls of radius floor(ρl). A deterministic nearest-word decoder fails with probability at most

    2^l (2^(1−K))^(2ρl) ≤ 2^(−9l)

by CNS1 and a union over subsets, uniformly in the message. The codebook can be fixed lexicographically by both parties. No initial shared randomness, syndrome link or decision to discard a trial is required.

**Common-stream transfer.** In SAP1 use n=bl, m=2n+r with r=2(N+M), ε=1/(100d⁴), κ=ε²/(100m√r), and the same compact-band signal and pilot construction. Load the r time rows with η_c=1−ε²/(10m), and the mirrors with η_s. The comparison state is the product of perfect signal and pilot codes with the actual lossy unexcited mirror marginal of CNS1. To check this approximation, let J be the isometry of mirror rows, F the r time rows, G the band-corrected isometry and H the logical occupation projection as in SAP1. Before attenuation the compression of the incident covariance to [F,J] differs from H direct sum J*P0 J by at most

    4√r κ + rκ² + 2√r κ

in operator norm. The first term replaces G by F. The other two bound the time-row diagonal and cross blocks of the filled projection P0 using ‖P0 F‖≤√r κ. Attenuation contracts this difference and costs another 1−η_c on the code block only. By [ES1](../phase-078-environment-stability/FINAL-MEMO.md) with all modes treated as bath, half trace distance is bounded by m times the resulting norm, less than ε. Both states are gauge-invariant quasifree. This decoupling is important because the chosen message can depend on the measured signal.

Use [CPF2](../phase-218-calibrated-phase/FINAL-MEMO.md) with D bins and the above word transmission. The worst-case loss is at most

    3[(1−A_N)+(1−A_M)+π²/(2D²)] + 2·2^(−9l) + 2ε
      = O(1/(N+1)+1/(M+1)+d^(−4+ζ)).

Indeed in the comparison experiment a wrong word costs at most two extra units and all message-conditional estimates apply. The true law changes the risk by at most 2ε. The lower bound of SAP2 still holds by CPF2 applied to the comparison product. Dephasing the early time-row mirror occupations makes its resource separable, giving the same lower bound 1−sinc(π/d)−2ε as in SAP2 for that control. Hence for N,M≥d⁴ there is a strict order advantage over that control.

**Prices.** The nearest distance is a=R exp(−blL)≥R d^(−bL/ln 2). By the passive inverse the mirror peak is at most 2η_s/[(1−η_s)La], and the time-row peak at most 2η_c/[(1−η_c)τ_min]. These and the carrier W=2π/(κ τ_min) are polynomial in d,N,M at fixed R,ζ. The coupling envelope also has finite polynomial essential slew: for a normalized row f its inverse is √η f divided by the square root of one minus the remaining loaded norm squared, up to conjugation. Its derivative magnitude is at most ‖f'‖∞/(1−η)^(1/2)+‖f‖∞³/[2(1−η)^(3/2)]. Mirror derivatives are bounded by √(2/L)(1/2+π/L)a^(−3/2), and time-row derivatives by √(2/τ_min)(π/τ_min+W). Rows vanish at endpoints. These are slew bounds, not strict Fourier cutoffs.

## Scope and next dependency

The polynomial degree bL/ln 2 is enormous and depends on ζ. No fixed polynomial achieving exactly exponent four has been established. The block protocol still needs coherent local processing, near-unit capture, a sharp sea and an ideal link. It does not demonstrate macroscopic gain within a realistic budget. OPEN: is growth of the mirror peak with d necessary for any fixed exponent above two, independently of the signal carrier cost?
