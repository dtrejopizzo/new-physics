# CLOSED · Empty initialization and finite exit for dispersive cascades

## Record check

[543-1](../phase-543-graph-delay/FINAL-MEMO.md) reopens for finite flight. [Search limits](bibliography/). Priority OPEN. Choice of cut, initialization and finite readout selected after design. Keep the ideal reflectionless graph, compensated local gauge interactions and common incoming preparation of [542](../phase-542-flight-command/FINAL-MEMO.md). The conclusion concerns a quantum state on the exit leads and a specified mathematical readout. It does not model a local absorbing detector.

## FGF1 · PROVED · An exact spatial representation

Put the graph entrance at x=1 after the router. Take a finite cascade of constant unitary mixers and nonnegative wire delays as in GDL2, including every unused input and dump lead. View a length L as propagation distance, not time. The external Hilbert space before unfolding is a direct sum of full L² lines, one per channel. The free Hamiltonian is −∂²/64 on the sum of H² domains.

Construct W to the graph Hilbert space by keeping all fields at x<1. On the remaining half-lines use coordinate r=x−1. For a mixer replace the current fields by their pointwise unitary combination on r≥0. For a delay of length L in a given channel store the restriction to [0,L] on its internal edge, then pass the remainder as f(r+L) to the next stage. Other channels pass through unchanged. Store all final fields on outgoing half-lines. Each step is unitary onto the stored intervals plus the remaining half-lines by splitting and concatenation, or by unitary mixing. Reverse the finite recursion for the inverse. This is a spatial coordinate map independent of evolution time, not a transport equation with constant electron velocity.

On the transported H² domain the values and forward derivatives across a mixer obey the same unitary matching, exactly the value and outward derivative conditions of GDL2. Conversely matching lets one glue pieces in reverse without jumps of the value or derivative. Zero-length connections are algebraic, with their matching relations eliminated by forward substitution. Differentiation twice acts edgewise. Hence W intertwines the full free dynamics with the graph Hamiltonian, including negative momenta. No asymptotic completeness assumption or late-time limit is required.

The output recursion extended to whole lines gives a unitary Fourier multiplier S(k), the product of the mixers and exp(ikL) delays. Actual output fields are exactly its restriction to r≥0 on the shifted input f(1+r), since only larger coordinates enter the recursion. Retain the common translation by one in the output coordinate convention, i.e. identify exit points with x=1+r; then the whole-line comparison field is S(k) applied to f(x) with no extra phase. For total maximum path length L*, the norm on all internal edges and incoming leads is at most

    ‖1_{x≤1+L*} f‖.

Indeed a field supported strictly beyond that cut produces no stored interval by induction on the partial path lengths. Apply the complementary projection to W of the remaining field and use contraction. By equality of total norms this bound is also the norm of the full comparison output omitted on x<1. It has no multiplicity factor. Arbitrary feedback graphs and reflecting vertices do not satisfy the stated recursion.

## FGF2 · PROVED · No advance knowledge of the setting

Install both one-use and two-use circuits downstream of the two alternative signal paths, with independent unused inputs and reference alignment as in GDL3. The assignment affects only the upstream path switches. Do not rewire the graph after admission. This charges simultaneous availability of both branches, including their unknown phase elements. The earlier query count describes selected ideal paths; installed hardware and coherent access to both branches must be accounted for separately.

The local potentials of LGP1 and FCB3 act at x≤1, where W leaves the fields unchanged. More precisely the conjugated kinetic operators differ from free evolution by first-order and multiplication terms supported there, with g′ zero at the endpoint. Their common domain is H² in the unfolded representation. Conjugating by W therefore changes only the upstream differential expressions, leaving downstream vertex conditions fixed. This holds throughout the smooth ramp and piecewise through probe disconnection. A constant outgoing gauge multiplier in the line calculation is not an instantaneous rotation of the graph. The actual drive coefficients are local.

At launch −16T the ideal W-image could already have amplitude inside the unknown graph. Instead multiply the free input on each occupied rail by a smooth cutoff equal to one for x≤−10T, zero for x≥−10T+1, bounded between zero and one. Normalize the resulting vector. This is a preparation prescription for the joint state, using purification for mixed states, and assumes access to the truncated preparation. It is independent of S and gives exactly empty downstream edges. FCB2 bounds the removed norm on each rail by b=4·10⁻⁸. Telescoping the four contractions and normalizing costs at most 8b by the reverse triangle inequality. This also applies if valid pure components are normalized separately. Cutting a positive-momentum packet can create negative momentum. The full Hamiltonian accepts it and unitarity prices the discrepancy; exact positive momentum and exact empty initialization are not asserted together.

For four valid occupants the accepted vector comparison now costs at most e=24b including the earlier 16b from the probe. In CHG2 notation A=(1−0.001²/2)⁴, H=0.71(A−e)². The lower bound H>0.70 persists. Conditional trace distance to the intended free state at −5T is at most

    2e/(A−e) + 0.29·10⁻⁶/H.

All pre-coin assumptions on vacuum patterns and valid preparations remain. For each assignment add at most 2b(π/2+2) by FCB3 for the ramp and output path comparison. The comparison is to W applied to the desired free vectors at +T. Since W is an isometry the ramp bound holds even when part of the packet is already inside the network during switching.

## FGF3 · PROVED · Output at a finite time

With T=10¹⁴ the [check](checks/composition.py) bounds L* by 5523100109 in spatial units, using GDL3 stage counts times ℓ=π/16. This assumes zero extra geometric lengths for the constant vertices and the phase resource. Any extra propagation must be counted and its spectral phase compensated. At +T write x=1+L*−r for r≥0. The phase derivative k′x−T has modulus at least D+r/2 with D=T−2−2L*, since 0.8<k′<1.25. Also |x|≤4(D+r/2). Thus the FCB2 integral bound gives

    ‖1_{x≤1+L*} ψ_T‖² ≤ 2·1520²/[3(wD)³] < b².

By FGF1 the omitted exit norm is at most b per ideal input rail. At +T project onto outgoing leads, zero-extend to full lines and give the missing outcome to all unfinished branches. Compare to the full output by telescoping the four projections. Any complete event differs by at most 8b by the quadratic form bound, with the complementary comparison for defaults. The same holds with inaccessible dumps. The remaining stationary approximation adds at most 8·10⁻¹⁸ relative to the CPB target before its own previously budgeted leakage. The [receipt](experiments/composition.txt) adds admission, routing, exit and synthesis errors to obtain <2.935·10⁻⁶ per conditional event. This lies inside the four-ppm allowance of CHG2, so the DAQ quota-80 example is preserved under its other hypotheses and the readout below.

The mathematical decoder at +T may use the full exit field, projecting onto positive momentum and undoing the known free spectral phase exp(−iET) in its POVM before the earlier energy-to-arrival transform. Equivalently this is a translated temporal-mode observable. The ideal comparison is supported at positive momentum. Negative components or failures can be assigned a default. This calculation does not show that a point counter placed at a geometric endpoint realizes that global POVM. The incoming preparation, dispersive lead matching and readout basis are explicit resources.

## OPEN · Remaining physical costs

The equal-time state comparison closes the finite-injection gap for a fixed ideal graph, including an initially empty network. It requires no superluminal signal but gives no relativistic propagation bound. A local arrival instrument with priced capture bandwidth, a layout and loss tolerance for the very large graph, and physical access to both stationary phase branches remain open. In particular, a coherent superposition of imperfectly routed branches may interrogate both phase banks. A laboratory use count cannot be inferred from the selected branch alone.
