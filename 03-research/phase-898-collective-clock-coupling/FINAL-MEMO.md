# CLOSED · Collective charge coupling with a lifetime budget

## Record check

[896](../phase-896-mixed-token-clock/FINAL-MEMO.md) MTCL2 gives the spin coefficients. [897](../phase-897-slew-limited-clock-gates/FINAL-MEMO.md) SLCG1–3 price an abstract flag gate but omit conversion. Use the same input and diffusion conventions. [Search](bibliography/), [check](checks/collective.py), [receipt](experiments/collective.txt). Counts and margins selected after design.

## CCLC1 · PROVED · One fixed loading operator

Represent spin j by two oscillator occupations A=j+m and B=j−m. Write a,b for the lowering operators and N=A+B. Work on the finite triangle N≤1800, with the ordinary square-root matrix elements up to the boundary. Use orthogonal input and output flags. From inputs N<1800 define

    V = [ a†   b† ]
        [ −b    a ] (N+1)^(−1/2).

Columns are incoming up and down. Rows are the upper and lower spin flags. Set V zero elsewhere. Each column before normalization has squared norm N+1 on a number vector. The cross term vanishes since a b†=b† a on the input sectors with room to create. Hence V is isometric there. For incoming total magnetic index m the two upper coefficients are √(j+m+1/2) and √(j−m+1/2) divided by √(2j+1); the lower coefficients are the negative second and positive first. Thus reading the flag gives exactly MTCL2 and updates j by ±1/2.

In step units choose memory charge A/4, token charges 1/4 and 0 and upper/lower flag charges 0 and 1/4. Every term conserves charge. The second oscillator is a degenerate register in this model. A common energy offset may be added to the whole memory. With orthogonal flags, i(V−V*) has norm one and the single scalar pulse of SLCG1 implements all rotations in time T. This removes independent magnetic-index pulses, at the cost of a fixed nonlinear total-occupation dependence. It does not establish a linear oscillator realization. Omitting the normalizer would give norm √1800 and different angular speeds for different N. The finite triangle has 1801·1802/2 states including all spin labels. Only one spin sector is active per classical history.

## CCLC2 · PROVED · Shorter startup and flagged conversion

Use 3000 startup trials for n=1800 successful tokens of MTCL1. The mean count exceeds 2157 and the exponential shortage bound with margin 350 is below 0.001. Uniform guesses on startup and shortage count toward the score. As in MTCL3, E[(2j+1)(1−c_1)]<2 and the chance of 2j+1<0.55n is at most exp(−n·0.11²/2)<0.00002. Thus the mean fourth coherence exceeds 1−16(2/990+0.00002).

Within each final spin history, map |A,B〉 to coarse label l=2200+floor(A/4) and a flag of charge (A mod 4)/4. Retain N in a neutral label to make this map isometric on the whole triangle. Give the coarse register charge l−2200 with the same common offset of at least 2200 on both memories. This conserves charge and admits the same flagged pulse of duration T. Tracing the flags retains the sum of fourth entries as the adjacent sum because B=N−A and N is fixed in each ideal branch. This uses a coherent quotient and remainder map, still a separate hardware assumption.

Use the stopped reader of MTCL4 on 0 through 4850 with guard [2,4848]. The initial interval [2200,2650] tolerates the same centered excursion 2197. With 97000 attempts the CCH3 failure bound remains below 0.001. Use the discrete Fourier readout of SLCG1. The noiseless mean lower bound is

    L = 0.97 · 0.999² · (1−16(2/990+0.00002)) · 0.8 · 0.899 · 0.75.

## CCLC3 · CONDITIONAL · One diffusion rate for gates and waits

Assume the memory-only diffusion of SLCG2 during every transfer and at most T idle time per trial (including source latency, flags and reset), plus one T idle interval for conversion. All waits use the same unit-gap lifetime T₂. There is no additional independent phase noise. Guard and label measurements are ideal. Use noiseless prefixes and noisy suffixes as in SLCG2.

In each ideal spin branch after k tokens the old index is k/2+m=A+(k−N)/2. Thus conditional centering may remove the known offset. More precisely use center N/8 in the input sector for A/4, giving m/4, and center (N+1)/8 for the conserved charge during token addition. The latter gives the combined magnetic index divided by four. These centers are fixed by the classical input history, not by a measurement of m. Averaged over spin histories the fourth moment is ≤3·1800²/4096 from the binomial law, also for conversion. The memory charge differs from conserved charge by at most 3/4 throughout each transfer. Hence the fourth-root bound of SLCG2 is below 8 even with this discrepancy. Apply it on the direct sum with history-specific scalar centers (no coherence between histories). Each loading gate, idle or conversion interval costs at most 256 T/T₂. There are at most 1800+3000+2 such intervals.

During reading use SLCG3. Gate i can affect only scores i through 97000, with cost ≤16 T/T₂ each. Idle diffusion has cost ≤T/T₂ on the signed unit difference by its exact exponential attenuation. Averaging over the full budget, both costs together are at most 17·97001 T/(2 T₂), conservatively dividing by the reading count alone. Therefore

    mean ≥ L − (4802·256 + 17·97001/2) T/T₂ > 0.48  when T₂≥10^8 T.

This is a sufficient ratio under a changed schedule. It is neither a necessary lifetime nor evidence of experimental feasibility. The count includes no hidden free coherent clock but still assumes synchronized source packets, known delays and noiseless ancillas.

## OPEN

Replace the nonlinear normalization and quotient map by primitives with a physically bounded interaction graph. The two-mode encoding increases available Hilbert space and the degenerate register must be protected. Thermal noise, locality, measured control times and priority remain open. No gate closes.
