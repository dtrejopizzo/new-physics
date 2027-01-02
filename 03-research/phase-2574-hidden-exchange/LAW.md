# A paid gap against label-aware collective local processing
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SS2573](../phase-2573-separable-source/LAW.md), [PE2572](../phase-2572-paid-exchange/LAW.md), [earlier crossed array](../phase-1161-crossed-passive-disk/FINAL-MEMO.md). Replace a readable energy flag by a fresh hidden ordered pair of frequencies. Unlike 1160–1161 this uses source-separable spinors and a transpose bound on all copies.

## HE2574A · CONDITIONAL · Access and resource
One electron per orthogonal input A,B per trial. Use independent input banks across trials (or reset copies). Allow local processing of the entire accessible Hilbert space at each input, including joint processing across copies, classical communication and independent local ancillas. No shared entangled ancilla, quantum communication or preparation log. More generally allow all effects positive under partial transpose (PPT) across all A versus all B after restriction to the source support. Local protocols obey this since each classical transcript gives a positive product effect and the cone is closed. Fixed local particle numbers give the ordered tensor identification. The joint receiver instead mixes sources as in PI2569C. Assume synchronous ideal mixers, number resolution, and output gates acting as temporal projections in a chiral one-particle representation with no additional bath counts. No interacting sea or engineered pulse bandwidth is established.

## HE2574B · PROVED · Source and exchange
Take d orthogonal positive-frequency envelopes indexed by i. Independently draw i,j uniformly with replacement, fresh per pair. Prepare the two spinors

    A: (|0,i〉 + exp(i(λ+γ+ξ)) |1,j〉)/√2,
    B: (|0,i〉 + exp(iλ) |1,j〉)/√2.

Here λ is a common uniform quarter-turn, ξ an independent random 0 or π with E exp(iξ)=a in (0,1), and γ=θ+β on signals, θ on standards. These are mixtures of Slater determinants with shared classical controls and local rail-frequency coherence. Both one-input marginals are independent of γ. With |li,mj〉 denoting A rail l label i and B rail m label j, each (i,j) contributes populations 1/4 on |0i,0i〉, |0i,1j〉, |1j,0i〉, |1j,1j〉, and only coherence

    (a/4) exp(iγ) |1j,0i〉〈0i,1j| + adjoint.

Hence p=1/2. The exchange fringe has r=a/2 because label exchange aligns the two odd histories for every pair, whereas rail-only tracing gives a/(2d). Even outcomes carry no angle. Apply PE2572C to γ and the difference β, irrespective of a,θ being unknown.

## HE2574C · PROVED · Local memory ceiling
Transpose B in the displayed basis. Each odd coherence becomes |1j,1j〉〈0i,0i| times its original scalar. Put |L_l〉=Σ_i |li,li〉/√d. After averaging, the only parameter-dependent block lies on L_0,L_1 and is

    [ [1, a exp(−iγ)], [a exp(iγ),1] ] /(4d).

Indeed each even diagonal on the matched-label space is 1/(4d), and the odd diagonal on its full space is 1/(4d²). Thus the transpose is a state with phase-block mass 1/(2d). In that block the symmetric logarithmic derivative is a times the equatorial Pauli tangent at γ, zero elsewhere, by direct anticommutation with the radial Pauli. Its squared expectation is a²/(2d).

For any PPT measurement, transposing effects gives a POVM with unchanged probabilities on the transposed states by trace duality. Compression to the finite occupied local supports suffices even for continuum analyzers. By the product score proof in PI2569C the classical β information is at most T a²/(2d) for T pairs, even granting known θ and all signals. With known θ fixed standards are parameter-independent separable inputs and may also be prepared locally instead of consuming a signal. This argument covers arbitrary local quantum memory for a fixed input schedule. It does not give a bound for coherent queries to the source. PE2572C integration by parts therefore gives worst-case squared chord risk at least

    1 / (1 + T a²/(2d)).

For regularity restrict to the constant support of the transpose, where the states are strictly positive at a<1. Its tensor product is finite dimensional with a positive minimum eigenvalue uniform in β for fixed T. This also justifies differentiation for general outcome measures.

## HE2574D · NUMERICAL · Positive frequencies and finite gate
Take d=64, a=.8, T=50000 pairs, 25000 paid standards and 25000 signals for the joint receiver. For angular bandwidth B>0 choose the i-th envelope sqrt(2/B) sin(π(ω−iB)/B) on [iB,(i+1)B], zero elsewhere, i=1,...,64. With unitary Fourier normalization its time second moment is π²/B² by the squared weak derivative norm (endpoint values vanish). Thus a gate |t|≤H misses at most ε=π²/(BH)² on each envelope. Each spinor has orthogonal rails so the same bound holds. Time projection commutes with the frequency-independent port mixer. Full and gated port counts therefore admit a joint refinement into inside and outside occupations; their records agree unless at least one electron is outside. By the expected outside number and a union bound the T-trial probability of any discrepancy is at most 2Tε. Incomplete pairs may be scored zero. The chord loss increases by at most 8Tε. No postselection or compact time support is used.

At BH=200000, PE2572C with n=12500 and δ=.2 plus this gate allowance gives worst-case risk below .001662. Even granting the full ungated inputs and θ to the PPT comparator, its worst-case risk is at least 1/251. Thus the ratio is below .418. This is a finite minimax comparison for β on the circle with 100000 incident electrons in the ideal bank model, not a realistic hardware budget or a result about all backgrounds.

## HE2574E · NO-GO · Side information
If i,j are broadcast each receiver can map its two occupied rail-label modes coherently to a known rail pair. After discarding λ, a local equatorial product has mean (a/2)cos(γ+α). It therefore supplies a²/4 local information at quadrature with known θ, independent of d. The 1/d local ceiling fails under this disclosure. The contrast gap relies on hidden preparation choices despite full local access to the emitted particles. It does not certify source entanglement or contextuality.

## HE2574F · NUMERICAL · Replay
[Checks](checks/control.py) enumerate transpose entries in the matched subspace, bound the gate and enclose the two risks. Priority and physical realization open.
