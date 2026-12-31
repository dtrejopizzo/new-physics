# CLOSED · A rare two-survivor outcome changes the speed frontier

## Record check

[781](../phase-781-loss-during-control/FINAL-MEMO.md) LDC3 bounds a single hit. [755](../phase-755-collision-frontier/FINAL-MEMO.md) studies collision codes without this speed constraint. See also [779](../phase-779-local-pair-minimax/FINAL-MEMO.md) LPM1–4 and [780](../phase-780-before-attenuation/FINAL-MEMO.md) BAT2. [Search limits](bibliography/README.md), [exact check](checks/sectors.py), [receipt](experiments/sectors.txt). Slew dependence and the parity construction were added in analysis. No priority or hardware claim.

## SVF1 · PROVED · Minimax order

Use the LPM1 continuum of equal-weight exchange pairs and its unit Hölder class, exponent β, quotient squared chord loss, maximum pairing distance h and N fresh attempts. Keep the LDC1 independent exponential slot clocks, fixed exposure T, known γ and η=exp(−γT). Permit arbitrary single-slot rotations and two-slot Hamiltonians preserving one electron per occupied slot, acting only on occupied slots. Before loss ends no external memory coupling, herald or measurement is allowed. Programs may depend on previous classical records. After exposure allow arbitrary measurements and quantum memory. Fresh common offsets per pair are unrestricted.

In angular units let the sum of pair-term norms be bounded by Λ and the sum of their derivative norms by S almost everywhere, with absolutely continuous pair terms initially zero. For amplitude-only control omit the derivative restriction and its term below. Set

    r = min(1, Λ/γ, S/γ²)
    b = max(η⁴, η²r², ηr⁶).

Uniformly in these scales the minimax risk is within constant factors depending only on β of

    min(1, (Nb)^(−2β/(2β+1)) + 1/(Nb h²)).

The maximizing term is η⁴ for η≥r, η²r² for r⁴≤η≤r and ηr⁶ for η≤r⁴. These are crossovers of the rate terms, not exact optimizer thresholds. The speed model charges pair interactions, not arbitrary final measurement complexity, calibration or physical generation of a selected mode. The input is a continuum of source settings as in DQ4.

## SVF2 · PROVED · Converse with hidden loss times

Average the independent offsets uniformly for the lower bound. In order A₁,B₁,A₂,B₂ the state is a mixture of 0000 and 1111 with weights 1/4 each and the normalized superposition of u=0011 and v=1100 with weight 1/2 and relative phase Δ. For two lifts let d be the change of Δ. We construct purifications with overlap deficit at most C b d² for each classical query. C denotes absolute constants.

Condition first on the final survivor set. It is independent of Δ. For a nonempty lost set let L be the last removal time. The removal times are independent exponentials truncated at T. Treat dead slots as inert and trace them at the end, by LDC1. Up to L strip the local rotations. The integrated remaining norm A obeys

    A ≤ min(Λ L, S L²/2).

The second bound follows by integrating the original laboratory bounds before changing picture. For p=1,2,3, E A^p ≤ C_p r^p when r<1, since E L^j ≤ 4 j!/γ^j by domination by the sum of the j-th powers of untruncated clocks. Later operations on survivors alone cannot increase a purification distance. For r=1 use the unprocessed bound O(d²) from symmetric half phases directly.

**Two or three survivors.** For a fixed history denote the pre-L interaction-picture unitary by U. Integration gives ||U−I||≤A. On a lost slot choose a diagonal unitary D_x cancelling the phase exp(ix) of v and fixing u, for a state with superposition parameter x. This changes no survivor state. On the pure component ψ_x the derivative of D_x U ψ_x equals the derivative of D_x (U−I) ψ_x because D_x ψ_x is constant. Its norm is at most 2A. Thus the squared purification distance between the two choices is at most 4A²d². Purify the other components identically with orthogonal flags. Average over histories with identical flags. This proves deficit O(r² d²) even when outcomes of arbitrarily small probability are retained. Trace distance alone would give a weaker conclusion.

**One survivor.** Here one must first average the hidden histories. Without pair terms the output is I/2. The norm difference from it is at most 2 E A by the unitary perturbation bound, also after subsequent local rotations. For small enough absolute r the averaged density therefore has minimum eigenvalue at least 1/4. The backward commutator argument of LDC3 gives trace norm difference ≤C E[A³]|d|. Indeed the input difference is supported on the complementary off-diagonal with trace norm ≤|d|, and all terms through order two have zero pairing with it. The third remainder has norm at most (2A)³/6 for unit-norm tests. Later single-slot rotations only change the final test. For density matrices ρ,σ with these eigenvalue bounds, X=√ρ−√σ solves √ρ X+X√σ=ρ−σ. Taking matrix entries between the respective eigenbases shows ||X||₂≤||ρ−σ||₂ in Hilbert–Schmidt norm. Vectorized square roots give purifications with deficit O(r⁶ d²). For r above that absolute cutoff enlarge the constant in the direct O(d²) bound. The unobserved clock condition matters for this averaging step.

**All sectors.** Vacuum has no dependence and four survivors cost O(d²). Purify the survivor flags jointly, aligning phases of each branch overlap to be real nonnegative. The resulting deficit is bounded by

    C d² (η⁴ + η³ r² + η² r² + η r⁶) ≤ 4 C b d².

The same construction at each program and query applies to the branch-overlap argument of LPM3, with classical choices and arbitrary retained quantum memory. In LPM4 a sinusoid of amplitude c min(1,1/(h√(Nb))) gives total variation ≤1/2 for sufficiently small absolute c since |d|≤2πh times amplitude. On M=ceil(max(1,Nb)^(1/(2β+1))) cells use the same tents of height c M^(−β). Averaging a flipped bit visits at most two cells per query, giving mean deficit ≤8 C' Nb c² M^(−2β−1) for the per-query constant C'. Choosing c sufficiently small gives average total variation ≤1/2. The LPM4 testing and quotient separation arguments yield both lower terms with constants independent of the hardware scales.

## SVF3 · PROVED · Two survivors and a dark parity outcome

Suppose γT≥3 and r>0. For pulses use triangular envelopes on intervals of length 1/γ, zero at endpoints, with peak γr/4 per pair term. Even two simultaneous terms respect the budgets, including the slope sum γ²r. A full pulse area is r/8.

In one interval exchange slots (1,3) and (2,4) separately by the BAT2 real rotation on 01,10, with an adjustable relative phase on one exchange. Require precisely slots 1,2 to survive at T. This occurs with probability η²(1−η)². Given this flag each rotation stops at the corresponding other slot's removal or pulse completion. Its angle X lies in [0,r/8], independently for the two rotations, and equals r/8 with probability at least exp(−1)−exp(−3).

Read whether slots 1 and 2 disagree. For fixed angles X,Y the two interfering odd words are 1001 and 0110. For the first the amplitudes from u and v have opposite signs and magnitudes sin X cos Y and cos X sin Y before the common input factor 1/2. For the second these magnitudes interchange. The two constant words are untouched. Independence gives conditional odd probability

    p(φ)=a−c cos(Δ+φ),
    a=E sin²X E cos²X,     c=(E sin X cos X)².

The sign of the programmed phase is chosen in this convention. Both a and c are of order r² by the full-pulse event and sin x≥2x/π on the relevant interval, with c≤a by Cauchy–Schwarz. They are known integrals under the truncated exponential law. For a function f of the stopped angle use the integral of f(F(t))γ exp(−γt) from zero to T divided by 1−η. No realized removal time is used.

Take φ uniform on 0,π/2,π,3π/2. Return −2 exp(−iφ) times the indicator of the survivor flag and odd outcome, divided by η²(1−η)² c. Its mean is exp(iΔ) and its second moment is 4a/[η²(1−η)² c²]=O(1/(η²r²)). A mean of order r² here carries order r² information because the baseline probability also vanishes. Squaring the contrast without its variance would miss this branch.

## SVF4 · PROVED · Other counts and continuum transfer

With four survivors use DQ3 on the unchanged state. The random quadrature estimate of LPM2, set to zero off the active event and divided by η⁴/2, has second moment 8/η⁴. This alone suffices for γT<3 since b/η⁴≤exp(9). It also covers r=0.

For γT≥3 use two triangular intervals in the LDC1 sequence. Condition on slot 1 alone surviving, probability η(1−η)³. Given this event the contrast in the vote mean is the product of the two stopped flip sine expectations and the stopped exchange double-angle sine expectation divided by two, with all other lifetimes independently truncated at T. Each factor is bounded below by a constant times r since each clock lasts through both intervals with probability ≥exp(−2)−exp(−3), and all sine contributions are nonnegative. Randomize cosine and sine settings fairly. Multiplying the signed vote by 2 or 2i and dividing by the event probability and conditional contrast gives an unbiased complex ratio estimate with second moment O(1/(ηr⁶)). The formulas use known rates and programmed areas. No source offset appears.

For completeness the three-survivor scale η³r² can also be attained for γT≥3. Decode only the first packet's B bit with one triangular pulse and require only that bit lost, all others surviving. In the remaining three bits the two complementary words 011 and 100 have off-diagonal magnitude E sin X/4 from tracing the stopped B rotation, with a known extra quarter turn. Project onto their balanced sums and differences after compensating that turn, returning zero outside the span. The signed mean is E sin X times the selected quadrature divided by two. As above the second moment after scaling is O(1/(η³r²)). This branch never improves the maximum order.

Choose the largest available rate term. Each edge now has a one-attempt complex estimate with exact mean and second moment ≤C/b. Independent n-shot averages have second moment ≤1+C/(nb). The LPM2 path product is unbiased at bin centers with second moment ≤exp(C sum_edges 1/(nb)). Use its chain and bin allocation with B=Nb and nearest-unit projection. The same bias and diameter bounds give the claimed upper rate. The lower bound allows more general measurements than this construction.

Next test robustness to false parity events and unknown loss rates. A fixed background in the rare outcome may change the speed exponent. General hardware, unrestricted packet families and priority remain open.
