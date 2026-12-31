# CLOSED · Which logical information costs visibility?

## Record check

[688-1](../phase-688-delayed-tags/FINAL-MEMO.md) permits this extension. [Search](bibliography/README.md). Standard fidelity identities reconstructed here. No priority claim. Tolerances selected after deriving bounds.

## PLK1 · PROVED · Exact inaccessible record cost

After signed tagging independently append a fresh finite pointer at each station by sending logical |l> to |l> times a unit vector u_l on accessible A and inaccessible E including purifiers. No spectator, mask or history dependence. Allow calibrated logical-controlled unitaries on A before inputs and discard A without selection. Let rho_l be the E reduction and D half the trace norm of their difference. The optimal real coherence multiplier satisfies

    f = || sqrt(rho_0) sqrt(rho_1) ||_1,
    1 − D ≤ f ≤ sqrt(1 − D²).

Write vectors as matrices B_l with E rows and A columns. Then B_l B_l* = rho_l. The logical off-diagonal multiplier is tr(B_1* B_0 U) for arbitrary unitary U (transpose included). In singular bases the real diagonal entries of the rotated unitary are at most one. Aligning bases attains the singular sum, with equality precisely for perfect phase-zero alignment on positive singular directions. Polar decompositions of B_l add only partial isometries onto the supports, preserving the nonzero singular values of the stated product.

The difference of optimal pure projectors has eigenvalues ±sqrt(1−f²) on their span by trace zero and trace of square 2(1−f²), with zero difference for coincident rays. Partial trace contracts distance since every E effect lifts to AE and the positive spectral projection maximizes the signed difference. This proves the upper bound, attained by pure E records of overlap sqrt(1−D²).

For invertible states set H = rho_0^(-1/2) sqrt(sqrt(rho_0) rho_1 sqrt(rho_0)) rho_0^(-1/2). Then H rho_0 H = rho_1. In its eigenbasis the diagonal probabilities obey q_i = h_i² p_i. Thus f = tr(H rho_0) = sum sqrt(p_i q_i) ≥ sum min(p_i,q_i) ≥ 1−D by the effect bound. Mix both states with vanishing maximally mixed weight and use finite matrix continuity for singular states. Diagonal records (1−D,D,0) and (1−D,0,D) attain the lower bound. Orthogonal direct sums with common weights interpolate all intermediate values by block additivity given sufficient dimension.

## PLK2 · NO-GO · Partial pointer calibration

Append an unobserved copy of l to E. Every accessible pointer marginal conditioned on l is unchanged but f vanishes. A constant accessible pointer with identical hidden vectors instead permits f=1. Even identical E states cannot guarantee actual coherence without correction if A stores orthogonal labels and is simply discarded.

## PLK3 · CONDITIONAL · Sequential test

Under [DTC1–4](../phase-688-delayed-tags/FINAL-MEMO.md) apply PLK1 on candidates only. The corrected channel preserves the uniform logical state independently of spectators. The fresh endpoint on unlinked branches stays uniform after matching even with previous steering of the other endpoint. Discarded outcomes cannot signal to the source. On linked matches paired Z errors still cancel since corrections are diagonal in the logical control. ZZ stays one and XX becomes v0 f_A f_B for incoming real visibility v0. The four signed correlations average to (8+6 XX)/20, giving win probability 1/2+(4+3 XX)/20 before independent neutral losses. At f_A=0 this gives .70 below the local .75 benchmark for these settings.

With v0 at least .98 the sharp uniform criterion for XX at least .96 given only inaccessible distances is

    (1−D_A)(1−D_B) ≥ 48/49.

Equal distances allow 1−sqrt(48/49), rising to 1/7 for pure E records. Necessity follows by simultaneous endpoint examples at v0=.98. These thresholds concern the certificate only. Include correction duration in pre-choice timing and require stronger incoming visibility independently.

[Exact check](checks/leak.py) adapts 688 with [receipt](experiments/leak.txt). At D≤.01 each, XX≥.960498. Contrast stays in [.344,.35]. Unchanged transfer rows are separately affine in boxed parameters so positive-vector inequalities extend from checked vertices by interpolation. Under inherited source and efficiency assumptions, toggle .8000–.8001 and match floor .99, miss stays below 1/12 at false alarm at most .01 over 33333 rounds costing at most 99999 emissions.

## OPEN

Certify corrected coherence from accessible probes with calibration shots inside the emission budget. Physical control costs and general detector dynamics remain unresolved.

