# CLOSED · Finite transfer time and memory-only diffusion

## Record check

[896](../phase-896-mixed-token-clock/FINAL-MEMO.md) MTCL1–4 give the source, counters and memory between updates. [893](../phase-893-causal-clock-harvest/FINAL-MEMO.md) CCH3 supplies the stopped readout. Here allow noncommuting noise within the transfers. [Sources](bibliography/), [checks](checks/gates.py), [receipt](experiments/gates.txt). Numerical margins selected after design.

## SLCG1 · PROVED · Flagged transfer speed

In the free interaction picture allow independent simultaneous control of every charge block, with global angular generator norm ≤G and norm slew ≤S, both positive, starting and ending at zero. For an isometry V from the live input into an orthogonal output flag of equal total charge, use generator i(V−V*)u(t), zero on the unused complement, with V extended by zero off the input. Its norm is |u|. The exponential rotates each input into V at area π/2. The fastest exact noiseless flagged transfer has duration

    T = √(2π/S) if G²≥πS/2, otherwise π/(2G)+G/S.

Indeed the real unit sphere distance between orthogonal vectors is π/2: differentiating the arccosine of the real overlap with the initial vector bounds its speed by the path speed by tangent projection. Integrate the norm envelope min(G,St,S(T−t)) and solve for area π/2. The envelope attains equality for Lipschitz slew. This optimum is specific to orthogonal flags and the parallel norm model.

For loading, take V to be the two-column spin rotations of MTCL2 into the next memory index and a neutral spin-label flag. Total index is old index plus the incoming bit, so the label costs no energy. Read the label after transfer. For reading, guard first and use

    |l,j〉 ↦ |l+j−d〉 |d〉 (sum_{b=0}^3 exp(−ijπb/2)|b〉/2).

The sink holds charge d=1 or 2 and b is neutral. This preserves inner products by Fourier orthogonality and conserves charge. Report πb/2. Independent Haar input averaging still produces the four uniform memory shifts. The mean cosine selects only j differences ±1 by Haar integration over the true phase, so the four reports reproduce the CCH3 score. No claim of identical full error laws. Coarse relabelling at loading end can use residue measurement and a charge offset supplied by a stationary battery, treated as ideal here. Flags, sink, incoming token and control electronics are additional apparatus.

## SLCG2 · PROVED · Diffusion during loading

Add the generator −[H,[H,·]]/T₂ during each gate, H the memory charge alone in unit-step coordinates, block diagonal across input and output flags. Unit-gap coherence thus decays as exp(−t/T₂) when idle. Retain the independent between-slot costs of MTCL4 for idle intervals only. First keep reading idle noise as in MTCL4 and telescope the reading gate differences with noiseless loading. Then add all loading noise by telescoping ideal loading prefixes and noisy suffixes. This order preserves the MTCL4 idle estimates. For finite registers the propagator is trace-norm contractive on states and on arbitrary operators by duality with unital completely positive maps (or unitary dilation and partial trace). The diffusion channel is an average of charge rotations with Gaussian variance 2t/T₂, and alternating short steps with Hamiltonian evolution gives the combined propagator by first-order expansion. Variation of constants bounds each difference by the time integral of the noise norm on the ideal trajectory.

In a loading gate with k≤4000 tokens including the incoming one, total charge C has centered fourth moment ≤3k²/4096 under the ideal prefix by MTCL4. This distribution is preserved throughout. The memory charge differs by at most 1/4 from C and commutes with it. Center H at k/8. Minkowski gives fourth-root moment ≤(3k²/4096)^(1/4)+1/4 <11. For any state the trace norm of its double commutator with H is at most four times the square root of the fourth moment by purification and expanding the rank-one products. Thus at most 4000 loading gates cost ≤4000·484 T/T₂ in score, averaging over the classical spin record and conditioning only on arrival pattern. Unused slots have no transfer.

## SLCG3 · PROVED · Reading depends only on small charge differences

For a total-charge difference q, write [C,X]=qX. During the read gate H=C−A where A has eigenvalues in [0,3] (input rail or output sink). Both the ideal transfer and diffusion preserve q. Therefore

    ‖[H,[H,X]]‖₁ ≤ (|q|+3)² ‖X‖₁

by subtracting 3/2 from A and applying the single commutator estimate twice. Projecting a matrix to one charge difference is contractive by Fourier averaging of unitary conjugations.

For the current score only q=0 contributes because the pointer effects commute with C. For fixed input phase the trace norm of the projected input is at most one, so the current cosine change is ≤9 T/T₂. For a later score, ignore the current pointer, since the receiver never feeds its value back. Averaging the current Haar phase makes the rail diagonal. Any later mean cosine depends only on memory differences ±1: integrate its phase with exp(−iθ), selecting the rail difference +1, while intervening Haar inputs carry difference zero and all maps are covariant. The real cosine is the real part of this one complex expectation. Thus only one signed difference is needed, with output test norm at most one. The telescoped change in each later mean is ≤16 T/T₂ by the same integral argument on that projected input. This remains true with guards, random losses and invariant classical flags by conditioning on the independent availability schedule. No postselection is used. Averaging scores before summing over gates gives a safe reading cost ≤94000·16 T/T₂.

## SLCG4 · CONDITIONAL · Budget

Take T₂≥10^9 T for the gate noise and retain MTCL4 idle noise limits. Then the expected cosine across all attempts exceeds 0.489−0.00344=0.48556. If the same Brownian law applies while idle, sufficient additional conditions are T₂≥8·10^8 times each loading idle duration and T₂≥8·10^6 times each reading idle duration. This is a sufficient lifetime, not a measured device specification. In particular fixed G,S with arbitrarily long waits do not imply the guarantee.

## OPEN

The parallel generator has bounded norm but requires charge-dependent matrix elements at thousands of addresses. Bound the cost with restricted spatial controls, finite label routing and a noisy register conversion. Physical aperture, temperature, synchronization and priority remain pending. All gates OPEN.
