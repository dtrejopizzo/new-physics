# CLOSED · Rotating the measured correlators
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1477-4. Post-design extensions are a full local Pauli-axis optimum and a sharper passive bound. Use exactly the 1477 known sign law and trusted disk on four modes, one gate per copy, no gate-label disclosure. Denote Pauli products by juxtaposition. Local qubits mean one electron per rail pair. Passive within-pair rotations implement their axis changes and preserve the pair counts. Other sectors stay blind.

## RC1478A · PROVED · A different readout for the losing law
Use the usual Pauli convention, C=P+Q, κ=(P−Q)/C=25/199 and H=.04 at the worst bath. In the unnormalized logical block the trace is 2C, ZZ expectation 2κC, XX expectation 2H times the real disk coordinate, YY its negative, and XY and YX both give minus 2H times the imaginary coordinate. All single-axis expectations vanish. These follow directly from the sole 00,11 coherence.

Measure X on both outputs. Before the controlled sign the three commuting labels are XZ, ZX and YY, with noise multipliers x,y,z respectively. Choose passive input rotations whose pullback on the first pair maps (X,Z,Y) to (X,Y,−Z), and on the second maps (Z,X,Y) to (X,−Y,−Z). Both preserve orientation. Thus the three labels become XX, −YY and ZZ. For the imaginary coordinate rotate one input around Z by a signed quarter turn. The two signed outcomes i,j in {−1,1} have probabilities

    C(1+ij κz)/2 + H(ix+jy)t/2

for selected coordinate t. Grouping by ij gives central Fisher trace relative to the passive 4/199 of

    F(x,y,z) = [(x+y)²/(1+κz)+(x−y)²/(1−κz)]/2.

Here F's first two arguments are the signal multipliers. For the formerly losing law (.75,.125,.125,0), x=y=.75, z=.5. F=199/188. Randomize the coordinate uniformly and use the 1477 B signed inverse-variance estimator with these permuted arguments. The sum of each opposite pair's probabilities is independent of t and maximal at bath charge three. Thus worst risk is at most 188/n without bath knowledge. The original winning law keeps its previous strategy. This is a constructive change of measurement, using no change to the source or gate.

## RC1478B · PROVED · A tighter passive floor
At the worst isotropic bath grant the passive receiver full nuisance knowledge. For each weighted normalized wedge outcome use 1471 C's notation. Its gradient is Hl u for a unit real direction u, and its central probability is at least Cl because both informative and cross masses dominate l. Completeness implies Σ weight·l u=0 and Σ weight·l≤2. At disk vector θ, outcomes with l=0 are blind and the trace is at most

    (H²/C) Σ weight·l/(1+κ u·θ) ≤ (4/199)/(1−κ²||θ||²).

Multiply each reciprocal by its conjugate linear numerator to see why the linear contribution cancels. This applies at every classical history, so the n-shot trace adds. Take the product cosine-squared prior of 1473 C with half-width b=.7. Its squared radius is ≤2b²<1 and has expectation 2b²(1/3−2/π²). Bound the expected reciprocal by one plus κ² times that expectation divided by 1−2κ²b². Adding prior trace below 20/b² and applying the two-coordinate integration by parts bound of 1471 C gives worst risk above .00194 at n=100000 by [exact arithmetic](experiments/local.txt). Both channels in 1477 D therefore admit a strict finite advantage after allowing rotations. The earlier comparison remains true for its stated decoder.

## RC1478C · PROVED · Exact Pauli-axis optimum
Restrict to local input rotations permuting signed Pauli axes and any local Pauli measurement on each output, with classical adaptation between copies. If either measured axis is Z, among the three pulled-back labels only one has two-body support. If both are transverse, all three have two-body support and use distinct axes on each qubit. This follows by conjugating X on either endpoint to X times the opposite Z and preserving Z. Local input permutations preserve these incidences. With three two-body labels either just one is transverse on both rails and ZZ is absent, or two are transverse and their product is signed ZZ. The [enumeration](checks/local.py) checks all 324 unsigned choices. Signs merely relabel axes or outcomes.

A sole transverse correlation yields at most the passive trace since its multiplier has magnitude ≤1 and the logical center is uniform over the four clicks. Zero transverse correlations give zero trace. With two transverse correlations, multiplication to ZZ fixes their relative sign after relabelling so they encode the same coordinate with equal ideal slopes: the informative pair lies in the +1 ZZ eigenspace. The trace ratio is F with the multipliers permuted. Every permutation is attainable by assigning the three distinct pre-gate local axes to the desired labels, correcting orientation with signs. The passive value is attained by rotating XX to ZZ and measuring occupations. Therefore the optimal ratio is

    M = max(1,F(x,y,z),F(x,z,y),F(y,z,x)).

The exact leading minimax risk constant is 199/M: the estimators above attain it, and the shrinking prior proof of 1477 B applies since every central trace is bounded and slopes relative to probabilities are uniformly bounded at the worst bath. This is not a bound on general continuous orbital mixing.

## RC1478D · PROVED · Threshold for a guaranteed improvement
At positive passive distance D, recenter the largest sign probability at 00 by local corrections. Then x+y+z=1+4D. The maximum over permutations of F is symmetric and convex by quadratic over positive linear forms. Averaging permutations shows its minimum occurs at x=y=z=s=(1+4D)/3, attained by spreading the residual mass equally. The minimum before taking the passive fallback is 2s²/(1+κs). Hence strict improvement for every law occurs exactly above D=(3s₀−1)/4 with s₀=(κ+√(κ²+8))/4, between .304408 and .304409. At D=.25 the symmetric law gives 1592/1941 before fallback, while A exceeds one. Equal channel distances still need not yield equal optimized Pauli risks. Open next: can continuous rotations lift the symmetric law above the passive limit?
