# CLOSED · An exact joint-charge deficit and two dense controls
## Record check
[Coverage](bibliography/). Reopen [1714 D](../phase-1714-isolated-charges/FINAL-MEMO.md) by keeping collisions. The single-character bound and adjacent placement test were chosen during analysis. Priority OPEN.

## CD1715A · PROVED · All charge words, including collisions
Use [1711 A](../phase-1711-joint-charge-code/FINAL-MEMO.md) with n independent disk qubits and any parameter-independent isometry V into the transmitted bank, including arbitrary global passive encoding of those inputs and fixed occupied ancillary columns. No deterministic slot number is required. Write D=2^n and S_i=Σ σ_i for i=x,y on the input tensor product. At the origin the input is I/D with tangent S_i/D. The full joint phase twirl projects onto the simultaneous eigenspaces P_c of all slot rail and orbital charges. It does not resolve total slot number.

Set C_c=P_c V and E_c=C_c* C_c. Then Σ E_c=I. Diagonalize each E_c separately with eigenvalues λ_j, using the corresponding basis for S_i in that summand. The directional symmetric logarithmic derivative (SLD) energy after twirling is exactly n−δ_i, where
    δ_i = (1/(2D)) Σ_{c,j,k} (λ_j−λ_k)²/(λ_j+λ_k) |(S_i)_{jk}|²,
with zero over zero set to zero. Indeed polar decomposition identifies the nonzero part of the central output block with E_c/D and its tangent with √E_c S_i √E_c/D. Solving the half-anticommutator equation entrywise gives energy coefficients 2λ_j λ_k/[D(λ_j+λ_k)]. The pre-channel energy Tr S_i²/D=n can be written as the sum with coefficients (λ_j+λ_k)/(2D) by completeness. Subtraction proves the formula including null spaces. Equality to the input energy holds precisely if every effect commutes with S_i. For both axes this requires commutation with collective spin rotations, since the two Pauli sums generate them.

The trace of any classical Fisher matrix after parameter-independent processing is bounded above by 2n−δ_x−δ_y by the effect Cauchy argument of 1710 D. No claim of simultaneous attainability is needed. For the uniform attenuation relaxation of 1714 A one may first reveal erasures and use this formula conditionally on every surviving set with its own reduced input and ancillary columns. For the examples below even the pre-loss bound suffices.

## CD1715B · PROVED · A short certificate
For arbitrary complex |z_c|≤1 put K=Σ z_c E_c. Then
    δ_i ≥ ‖[K,S_i]‖²_HS/(4D).
Indeed pair the commutator with any Hilbert–Schmidt unit matrix H. Apply Cauchy across the sector eigenbases with weights λ_j+λ_k. The difference-weighted factor squared is at most 2Dδ_i and the other factor squared is at most Σ_c Tr E_c(HH*+H*H)=2. Take the supremum. This uses only one compressed linear combination of the charge outcomes. In particular a unitary K anticommuting with S_i forces δ_i=n. A K commuting with S_i need not imply zero deficit unless every sector commutes.

## CD1715C · PROVED · Full Fourier mixing with half-period input pairs
Take any even n and 4n output rows indexed from zero, four per slot ordered b0,b1,d0,d1. Use the normalized Fourier matrix with entries exp(2πijk/(4n))/√(4n). Assign logical qubit j to columns j,j+2n for 0≤j<n. Fill both columns of each pair j,j+2n for n≤j<3n/2 as ancillary electrons. Every input reaches every slot.

Multiplying row k by (−1)^k interchanges the columns of each pair. Its many-body action is the measured phase character (−1) raised to the total rail-one count. On the code it is (−1)^(n/2) X tensor-powered n times, the sign coming from swapping occupied ancillary pairs. This anticommutes with S_y. Hence no y tangent survives, even with perfect reception. In fact the entire output law is unchanged by y→−y at fixed x since conjugation by this character is removed by twirling.

For x, each logical +X vector goes entirely to even rows and each −X vector to odd rows. Each filled auxiliary pair contributes exactly one odd electron by rotating its occupied basis. Total odd count therefore measures n/2 plus the number of −X results. At the center the score is n minus twice the latter number, of variance n by independent fair signs. Thus the perfect-reception trace per use equals exactly one. The matched noisy receiver cannot exceed it. This example has the same fully dense support as the failed isolation test, and its bound does not decay with bank size. The input column pairing is essential to the argument.

## CD1715D · NUMERICAL · Adjacent columns and repeated banks
At n=2 choose signal columns (0,1),(2,3) and ancillary columns 4,5 instead. The [exact calculation](checks/local.py) groups all 70 four-electron words by the four charge labels. For each block it constructs the unnormalized determinant matrix C (Fourier normalization suppressed), R=CC*, T=C S_i C*, solves RX+XR=2T and verifies the residual. Any solution gives the same Tr(TX) by self-adjointness of the equation map, even when singular. Divide the summed traces by 8·8⁴ for input dimension four, two uses and squared determinant normalization. Arithmetic is in the basis 1,ζ,ζ²,ζ³ with ζ=exp(iπ/4). Initial minors and Pauli factors use small exactly representable Gaussian integers in that basis. The solver uses rational field operations, inverting by conjugation and the quadratic norm.

The [replay](experiments/local.txt) reproduces C's (1,0) directional pair for the opposite placement. For adjacent placement the normalized energies are
    244697/434560 + (81/6208)√2,
    3605473/4432512 − √2/388.
Their sum lies between 1.39 and 1.40. These are SLD energies, not a certified jointly attainable classical trace. Arbitrary repetitions of this two-slot unitary keep the same per-use upper bound by product additivity even with a collective output measurement. Both examples fall below the matched 1711 benchmark. They do not bound arbitrary global matrices. Next seek a many-character lower bound on the deficit when no individual charge character has a large commutator. All gates OPEN.
