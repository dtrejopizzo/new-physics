# Delayed transverse readout in a thermal product factor
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1961](../phase-1961-thermal-score/LAW.md), [1960 C](../phase-1960-factor-memory/LAW.md). This experiment tests every spin with a countable question family. It does not transfer the finite-tuple exponent by changing the temperature alone.

## TR1962A · PROVED · Input and oracle
Use the infinite product of qubits with identical density ρ=(I+bZ)/2, 0<b<1, and 0<c<√(1−b²). In its product representation this is the Powers factor of type III with parameter (1−b)/(1+b) [CITED, Musat slide 13](bibliography/), interchanging the local energy basis if needed. The product state is faithful normal. Neither a global density against the product trace nor a total finite Hamiltonian is required. Each finite block is a Gibbs product for local energy −E Z with b=tanh(βE). The product modular flow rotates every transverse pair.

Choose site j with positive decreasing probabilities p_j summing to one, axis A=X or Y uniformly, and a fair sign. Replace only that site's density by ρ±ucA/2 at amplitude 0<u≤1. These normal states have symmetric score cA at zero and satisfy the domination assumption. The local scores generate the whole factor. Before disclosure retain arbitrary standard Borel classical labels and d coherent levels by one normal instrument as in 1957. No shared entanglement is free. After disclosure read any classical output. Compare its average conditional sign information H(u) with the unrestricted oracle j(uc) of 1961 (here j applied to a real argument denotes the even entropy function). Indeed adjoining or discarding the fixed remaining sites gives exact channels both ways for each question. Thus the mean input information is exactly j(√(b²+u²c²))−j(b) by data processing in both directions, and the strict input-to-oracle gap of 1961 survives. Write V_d for the supremal worst-amplitude ratio to the oracle.

## TR1962B · PROVED · One accurate site consumes negative conditional entropy
For site j fix the effective channel from that qubit into memory with all other spins in baseline states. Compute normalized trace Fisher deficits δ_X,δ_Y using the two actual decoders with this site's input replaced by the maximally mixed qubit. Let δ=(δ_X+δ_Y)/2. Each is one minus the corresponding normalized posterior second moment under trace. By 1961 B–C each site's fractional loss to the oracle is at least a_b δ at every amplitude, where a_b=(1−b)/(6 log 2) with natural log, using λ≥1/3 and j(t)≤t² log 2.

Purify the site by √((1+b)/2)|00⟩+√((1−b)/2)|11⟩ and send the input through the effective channel. Call its reference R and the memory M. We show that for some ε_b,κ_b>0 depending only on polarization,

    δ≤ε_b implies H(R|M)≤−κ_b   (bits).

Take B_X,B_Y the stored first moments of the normalized trace posterior reports, Hermitian contractions. For the adjoint E and normalized qubit trace τ, τ(A E(B_A))=1−δ_A. Measuring reference X and guessing it by a binary POVM with mean B_X has error

    e_X = [1−√(1−b²)(1−δ_X)]/2,

since the off-diagonal blocks of the purification scale the trace correlation by √(1−b²). To predict reference Z, use C=(B_X B_Y−B_Y B_X)/(2i), a Hermitian contraction. For an isometric dilation W of E suppress the stored representation. In Hilbert–Schmidt norm divided by √2, ||B_A W−W A||²≤δ_A by Schwarz and the cross pairing. Expanding each product as in 1959B gives ||C W−W Z||≤√δ_X+√δ_Y≤2√δ. Hence the trace error for guessing Z with binary mean C is ≤√δ by Cauchy–Schwarz. The thermal error e_Z is at most (1+b)√δ since only the two diagonal input weights change.

Let h₂ be binary entropy in bits. Set κ_b=(1−h₂((1−√(1−b²))/2))/2>0. Choose ε_b<1/2 small enough that (1+b)√ε_b≤1/2 and

    h₂((1−√(1−b²)(1−2ε_b))/2)+h₂((1+b)√ε_b) ≤ 1−κ_b.

Existence follows by continuity. Conditional entropy of each reference measurement given M is at most the binary entropy of the corresponding guess error by data processing and the binary error identity. Apply the X,Z uncertainty inequality with memory from [1960 C](../phase-1960-factor-memory/LAW.md) to get the assertion. This step uses a hypothetical alternative decoder for Z, not simultaneous X and Z access.

## TR1962C · PROVED · A storage bound for arbitrary site weights
For any finite subset of accurate sites purify all of them simultaneously and use baseline elsewhere. The marginal of each reference and M agrees with B. For k such sites, strong subadditivity gives

    −log₂ d ≤ H(R₁…R_k|M) ≤ Σ H(R_i|M) ≤ −kκ_b.

The first bound holds conditionally on each classical label since the coherent register has dimension d. All conditional entropy arguments integrate finite matrix states over the label law as in 1960. Thus at most floor(log₂(d)/κ_b) sites are accurate, even with unlimited classical recording.

Put T(n)=Σ_{j>n}p_j. Summing the pointwise losses and using decreasing weights yields

    a_b ε_b T(floor(log₂(d)/κ_b)) ≤ 1−V_d ≤ T(floor(log₂ d)).

The upper bound stores the leading whole qubits and ignores the rest. The lower bound holds even if the strategy is selected for a known amplitude. In particular no finite d achieves the oracle.

## TR1962D · PROVED · Tail law and control
For p_j proportional to j^(−s), s>1, integrating the decreasing power between n and n+1 as lower integration limits for the tail gives

    1−V_d = Θ((1+log₂ d)^(1−s)).

For p_j=1/(j(j+1)) the exact tail is 1/(n+1). The constants depend on b and are not uniform at full polarization. The same argument works at b=0 with a tracial product, so this logarithmic exponent is not a signature of type III. Geometric tails give different upper and lower powers and are not settled by C. For a commuting control ask only Z with centered direction of density (Z−bI)/(1+b) relative to baseline. All sites can be read in a single classical product basis, and the full record is sufficient by diagonal preparation and measurement. The control changes the signal family. No comparison at identical spectra is claimed.

## TR1962E · NUMERICAL · Checks
[Controls](checks/control.py) check a concrete entropy margin at b=3/5, exact sample tail sums and dimension rounding. No entropy software or sampled input.

For the concrete check one can use the weaker price 1/4 directly instead of B's formula. The proof needs only an entropy sum at most 3/4. Use h₂(p)≤p log₂(e/p) from −(1−p)log(1−p)≤p, and e<3. At ε=1/65536 the X error bound is below 0.101 and the Z bound is 1/160. Evaluating the entropy upper estimates at these error bounds gives a sum below 0.101·5+9/160<3/4. This price is sufficient, not optimized.
