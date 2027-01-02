# Capped transport, longitudinal footprint and a missed gate
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LR](../phase-2403-local-routing/LAW.md), [GG](../phase-2402-guide-geometry/LAW.md), [FC](../phase-2401-fixed-coupler/LAW.md). Ramp widths, timing and the comparison with a stationary short gate were chosen after design. This changes the physical aperture, not just the integration time.

## SR2404A · CONDITIONAL · Resources
Retain LR's 4092 intermediate guides, unit pitch, matched guide dynamics, K=700000, B=20 and GG's screened pair kernel. Cap the norm and temporal Lipschitz constant of each chain drive and each station pair pulse separately by π. These are not aggregate caps across parallel chains. Assume coherent evolution throughout, complete longitudinal collection at the endpoints, no hopping disorder, and switchable pair interactions. Time below is decoder time after SC's flight and transfer. No additional acceleration of the incident electrons.

## SR2404B · PROVED · Timing
The LR direct sum of the two mirror matrices has norm 256. Normalize by 256 and use scalar area 256π with linear unit-time ramps to and from π and 255 units at π. This gives duration 257. It is shortest for this prescribed area and zero endpoints: an envelope bounded by π min(t,1,T−t) has area at most π(T−1) for T≥2 and at most π otherwise, including absolute area for signed drives. Take two such pulses (the second inverted) and the original central area-π rotation in two units, yielding 516 per layer. For GG each pair profile has norm ≤1.10·1.0033. A three-unit area-π triangular scalar pulse has peak 2π/3 and slope magnitude 4π/9, so both physical caps hold. The three rotation layers and two pair layers take 1554 units rather than ten. This is an existence schedule, not a minimum for arbitrary local routing. The input flight and capture add six units. Time-integrated norm budgets stay as in LR and GG. The caps say nothing about hard frequency cutoffs.

## SR2404C · PROVED · Flight tube
Use X=x−(t−4) from LR, d=dist(X,[−3,7]), P the receiver-chain projection. Choose both mask plateaus [−1,1563] in lab coordinates, containing the image of the interval at every decoder time (t−4 ranges from 2 to 1556). Attach cubic ramps of width 4096 for routing and 1024 for pair gates. Longitudinal support lengths are 9756 and 3612 respectively. The pulse switches remain in time; pair range is no longer bounded by the former mask diameter.

The GG potential divided by its own center coefficient c_j has each longitudinal derivative bounded by
    v=1.004(1.5/1024+1/512+1/511)<.0054
by the global ratio and log derivative bounds there. Thus total longitudinal derivative cost during decoding is at most 3·513π·1.5/4096 + 2π·1.10 v < 2. The LR forward and reverse derivative bounds 70 and 78 still hold, since kinetic motion contributes no increase to rms momentum and the earlier controls are unchanged. Apply LR's kinetic-form current estimate with min(d,R) and let R increase by monotone convergence. It yields
    ||dPψ|| ≤ l=1556·70/K ≤ .156,
    ||dPψ_back|| ≤ r=l+1554·78/K < .329
where the backward vector starts at the final cold score divided by four acting on the state. The initial receiver is empty and SC's source is supported where d=0. The estimates also hold along the mask interpolation and for any physical prefix continued by uniform controls. Units here are lengths, not escape probabilities.

## SR2404D · PROVED · Score budget
First remove the compact routing defects as in LR. The signed score change is at most
    8·3·12·513π l r /4096²
since the defect is bounded by 3d²/4096² on each coordinate. This comparison is made before averaging the permutation coins. Next compare pair pulses as in FC. At each time clamp both X coordinates to [−3,7]. The clamped potential is on the plateau and the relative longitudinal separation is at most ten. Retain the transverse displacements: to avoid ignoring GG's finite-width error, the radial deviation from the center distance is at most 1/2+100/(2·511). Consequently the clamped relative discrepancy is at most
    b=z/(1−z),  z=(1/512+1/511)(1/2+100/(2·511)).
The unclamped relative discrepancy on a normalized state has norm at most b+2v l by C and the triangle inequality. Duhamel against a free continuation costs π c_j(b+2v l) on each branch. FC's exact variance argument and GG's mean square below .31 bound the four-pulse score error by 32π²·.31(b+2v l)². These estimates do not require the spatial packets to reset. Add 64·.000005 for the terminal thermal error.

## SR2404E · PROVED · Conditional result
The sum in D is below .0035, within SD's .0064 allowance. Thus at .85 transmission, under the same source, clock, calibration and isolation hypotheses, the disk risk remains below .026 and each respective local-test error below .00016 with 99600 injected electrons and the separate SC audit condition. The design trades a factor 155.4 in decoder duration and longer masks for capped local controls. Neither coherence over this time nor the thermal spectrum of a longer apparatus is derived here.

## SR2404F · NO-GO · Stretching time alone
Consider instead the same slow clock leaving the two pair pulses on LD's old support [−9,27]. In the first pair layer t−4≥518. Any electron in the interaction support has X≤−491, hence d≥488. The second layer is still farther away. Relative to omitting both pair pulses at one station, Duhamel on the no-pair trajectory gives vector error at most 2π·1.11 l/488 < .0023 since the trajectory obeys C and the interaction needs both electrons in the support. This statement uses the actual capture history, with arbitrary spectators. For a direct local duplication benchmark take a fully received complementary pair at time six with common spatial state supported where d=0, derivative bounds as in C and opposite equiprobable quadrature eigenlabels. Such packets exist, for example smooth translated sine-squared envelopes from CE. The same estimate applies starting at six. Without the pair interactions, the two chains evolve independently and either chain alone has identical reduced states for the two labels. The probability of guessing the label from one chain is then at most one half. The vector bound changes each outcome probability by at most .0023 by pure-state trace distance, hence success stays below .5023. This rules out this unshifted short-mask implementation, not shorter moving couplers.

## SR2404G · NUMERICAL · Scope
[Exact bounds](checks/control.py) include the transverse radius and the missed-pulse control. No device or priority certification.
