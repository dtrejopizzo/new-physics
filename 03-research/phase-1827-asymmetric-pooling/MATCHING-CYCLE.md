# Matching edges corrected by directed leakage

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [DG](INCIDENCE.md) with simultaneous endpoint constraints. The correction was chosen after balanced Schur tests. An initial replay omitted the real-axis weight assignment and stopped before the final sign check. [Exact replay](checks/matching_cycle.py), [output](experiments/matching_cycle.txt). Priority OPEN.

## AP1827DH · PROVED · No premium on DG
Use the central two-axis mean and efficiency 4/5 of [BW](FRAME.md). On n active sites (4 divides n) take any perfect matching and permutation π with cycles of length at least three, each arrow joining different matched pairs. Use orthonormal local triples u,v,w and miss

    (√31 u_i + phase w_{π(i)})/√32,   (v_i + phase v_j)/√2

for each arrow and each matched edge respectively, with arbitrary unit phases. Omit n/4 additional copies completely. Then the active mean is strictly below 25/36 and the padded J strictly below 5/9. In particular this covers all orientations of DG. It does not optimize unrestricted passive compression.

### Base price
Use BW with leading frame u,v. The lifted derivatives have exterior squared lengths 1/31 and 1. There is no test along w and no reverse arrow, so [BM1826K](../phase-1826-balanced-compressions/FINAL-MEMO.md) charges the first derivative only its direct cost. Matching transfers initially use the full M₀ of [REGULAR](REGULAR.md). Thus add

    [α(c²+d²)+(199/150)v²]/31

to BW's balanced C before solving, where v here denotes the BW scalar and α=43/25. Add αc²/31 to the pure C price defining Δ, subtracting the revised C. Indeed the ordinary parts acquire s² and the first swapped part has no tilt. All other BW terms persist. With the same frozen subtraction the replay obtains base upper M+P p²+Q q²+L l² per site, with M the sum of C/(1+2C) over axes and P,Q,L the BW joint quadratic majorants.

### Reduction on a matched edge
Choose local flags a,c along the two branch projections of u (arbitrary completion at zero), with complementary partners. Fix one physical partner transfer at each end. Include all D,V and swapped C rows with this partner change. In C the coefficient uses the other partner component since the intact pair is from the opposite branch. Flag transfers have nonzero flag count change or a different partner change. Thus these six rows separate by occupation differences as in REGULAR. Relabel branches at each end to put the selected partner first. Write u proportional to (1+t)a+(1−t)c, |t|≤1, so p up to sign is t/(1+t²).

Use REGULAR's correction rows along this unnormalized flag vector. Lift it by the corresponding arrow. The squared penalty per test norm is 10(1+t²)/31 by [AQ](GRADED.md). There is no multiplicity factor. Each error changes occupations on exactly three sites, the two matched sites with specified partner changes and the arrow target with a single creation or deletion. The correcting endpoint also has a flag deficit in the row indices. A triple contains only one matched pair and injectivity identifies the correcting endpoint. Thus errors separate from one another for different transfers or endpoints and from all one- and two-site terms. Within an endpoint apply AQ to the combined test. Reverse coefficients are conjugated in a common transfer orientation as in REGULAR.

Freeze the correction labels at t=t'=0 by the REGULAR Gram inverse with price 10/31. For arbitrary endpoint parameters the corrected cost matrix G is the residual Gram plus the diagonal test penalties contracted with those labels, divided by 8/25. For any coefficient vector this is convex in the two parameters by affine dependence before squaring. The replay proves

    G ≤ diag(M₀,M₀) − g diag(0,0,1,0,0,1)
    g = 21/100 − (13/5)(p_i²+p_j²)

where positive, using the uncorrected bound elsewhere. On each dyadic square use the maximum g from the smallest absolute parameters, checking positive pivots at four corners whenever that maximum is positive. Convexity covers the interior. All 127 terminal squares pass. Real matrix order applies also to complex coefficients.

### Summing the savings
Put λ=21/100, A=13/5. The partner mass of v is 1−f with f=l²/(1/4−p²) by orthogonality. At a singular endpoint g≤0 and no division is needed. The tilted donor partner mass is at least max(0,1−h f), with h=4 on the real axis and 1 otherwise, since full tilted mass is 1+12q² on the real axis and each squared multiplier is at most four. Receiver mass is 1−f. Thus for each direction the saving in units of b²/(1+2C)² is at least

    λ−A(p_i²+p_j²)−4λ(h l_i²+l_j²).

Indeed positive g is bounded by λ(1−4p_k²) for either endpoint. For nonpositive g the displayed bound is already nonpositive. Independent rotations of the two axes preserve summed squared coefficients, so no alignment is assumed. Summing both directions and averaging over sites gives upper

    M−λS + mean[(P+2AS)p²+Qq²+(L+8λ(S+3R₂))l²],

where S sums the two units and R₂ is the real unit. This uses h also on the receiver for convenience. Exact rational signs finish the proof. The remaining obstacle is overlap when directed edges reverse or multiple routes share a correcting target.
