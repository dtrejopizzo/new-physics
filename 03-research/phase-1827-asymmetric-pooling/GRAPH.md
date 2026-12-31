# Approximate partner constraints with all four modes in play

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827T](CROSS.md) by replacing the pure partner intersection with a graph. Use [AP1827M](WEDGE.md) for additional copies. The example parameters were chosen after obtaining the bound. The [arithmetic check](checks/graph.py) verifies dimensions and costs only.

## AP1827V · PROVED · Graph bound
Use the disk center, η=4/5, N copies and rank 2N retained signal plane K. Write R for its orthogonal complement, using the same letters for projections. Choose n active sites A with p=3n−2N positive. All remaining sites form B. On A use the flag orbitals a,c, balanced u=(a+c)/√2 and partners b,e of CROSS. Require the following witnesses.

* R contains u_i+w_i for each active i, where w_i has no component in the two flag orbitals of site i. Put D=Σ ||w_i||².
* A rank p partner plane P on A has local traces at most 1/200. For all f in P the vector f+Lf belongs to R, where L maps P into the active flag space plus the entire B space. Write l=Tr L*L.
* On B let δ_j be the local trace of K and use W of AP1827M.

There is no assumption of local support for R or of a pure partner vector in R. For every unit disk direction the unnormalized quantum information satisfies

    I ≤ η² 2N·5/18 − (16/1125)p
        + [√(17D/10) + (8/3)√(g l) + η√(Σ_B W(δ_j))]²,

where g=4/15. The comparison is strict below the benchmark whenever the square is smaller than 16p/1125.

### Proof
Use the same real state norm on supported columns as in CROSS. On A start with the ideal representative V=Y−(2/3)B₀ of that proof before the corrections are made admissible. Its cost calculation needs only the rank and local traces of P, since at this stage the rows are algebraic functionals. Thus

    ||V||² ≤ η² 5n/6 − (4g/3)p + (4/9)(46/125)p
           = η² (3n−p)5/18 − (16/1125)p.

V preserves each active flag count and total active particle number. Replacing the ideal u_i by u_i+w_i in the first subtraction and both endpoint repairs costs an error E−(2/3)H of norm at most √(17D/10) by CROSS. Indeed that argument only uses the squared error sum and exclusion of the flag at the same endpoint. A component on B still changes the original active flag count and cannot introduce another active flag change. The bound of two contributing endpoints per nonzero active flag sector remains valid. Hence this error is orthogonal to V.

For the remaining partner constraints replace Pj by Pj+LPj for each active partner basis vector j. The replacement uses L on the range of P. The extra functional J pairs [Y,a_j] with the test commutator along LPj, summed over j. Its squared norm is at most 16g l. In fact [Y,a_j] removes the opposite partner with a flag-dependent coefficient and squared norm g. The new annihilator never acts on an active partner. Distinct j therefore give different single active partner occupation changes and orthogonal rows even on Hermitian tests. Apply the commutator norm bound 4 from [EQUALITY](EQUALITY.md), then Σ ||LPj||²=l. These terms change either an active flag count or total active number, so are orthogonal to V. This repairs the raw partner commutators independently of the endpoint corrections, whose local flag vectors have already been replaced. The complete subtractions vanish on retained even tests.

On B use only the raw wedge representatives from WEDGE. Their summed squared cost is at most η² Σ_B W(δ_j). They are orthogonal to V since every term with external indices has a unique negative site in B, while the local terms are centered there. V acts with identity spectators on B. The three error groups need not be mutually orthogonal. Apply the triangle inequality to them before adding the squared cost of V. This proves the formula without any rank or gap assumption on the output state.

## AP1827W · PROVED · Strictly interior example
Take n=201, N=301 and p=1, with cyclic active indices. Put z_i=(a_i−c_i)/√2. In the active space define R₀ as the span of

    u_i + (z_{i+1}+e_{i+2})/1000  for all i,
    f + z_1/50,    f=Σ b_i/√201.

The u coordinates and the common b coordinate give linear independence. The projection of R₀ onto active flags is injective, since the u components determine the first 201 coefficients and the remaining z_1 component determines the last. Thus R₀ contains no pure partner vector. Its projection onto each site's four orbitals is surjective by the three shifted rows and the common row. It contains no vector supported on one site: the b components would force the common coefficient to vanish, the u components would leave only that site's row, and its shifted e component then forces zero.

Write K₀=R₀ perpendicular in the active space, of dimension 602. The pure active flags orthogonal to the flag image of R₀ form a 200-dimensional subspace of K₀. Choose an isometry U from the 400-dimensional B space into K₀ mapping the 200 B partners onto precisely that subspace. Complete it on the B flags by any orthonormal 200-frame in its complement inside K₀. Such a frame exists since 602−200≥200. Define the global missed plane

    R = R₀ ⊕ { b − Ub/100 : b in the B space }.

The direct sum is orthogonal and has dimension 602. There is no pure partner vector even globally: its B component would have to be a partner, and its image under U would be a pure active flag orthogonal to the flag image of R₀. Cancellation forces b=0 and then the active vector vanishes.

Every local compression of R and K is positive definite. On A, R projects surjectively onto each site and contains no local vector since an active-only vector in R must be in R₀. On B the graph projects surjectively and has no wholly B vector even after adding R₀ by orthogonality and injectivity of U. These properties are equivalent to strict interior spectra of the compressions. In particular no individual local flag is kept or discarded exactly.

The witnesses above give D=402/10⁶, P the line of f with local trace 1/201, and l=1/2500. The B block of K is identity divided by 10001 by normalization of the graph. Thus each δ_j=4/10001. The three error norms are below 27/1000, 28/1000 and 3/1000 respectively by [exact arithmetic](experiments/graph.txt). Consequently I is below η² 2N·5/18 by more than 1/100 in unnormalized units. This does not compute the achieved information.

## Boundary
The test still needs approximate missed rows, distributed partner leverage and small aggregate error. Neither the existence of suitable witnesses for arbitrary K nor global optimality follows. The next section prices these witnesses directly. Concentrated partner projections still require different local estimates.

## AP1827X · PROVED · Intrinsic witness costs
For any fixed active partition and flag bases let E_i be the isometric inclusion of the two local flags, and F the inclusion of all active partners. Form M_i=E_i* R E_i and C=F* R F using the missed projector. Write u for the two-coordinate balanced vector. Then

    D_min = Σ_i (⟨u,M_i⁺u⟩−1),
    l_min = min_P Tr[P(C⁺−I)],

where ⁺ denotes the Moore–Penrose inverse. The first expression requires u in every corresponding range. The second ranges over rank p partner projections supported on ran C with the local trace cap 1/200. Any infeasible minimum is infinite.

Indeed for any such inclusion E and requested coordinate vector q, the map E* restricted to the missed space has product with its adjoint E* R E. It has the same range as that product by the orthogonal kernel identity. The minimum-norm missed lift is R E (E* R E)⁺ q, as direct substitution shows feasibility and orthogonality to every homogeneous solution. Subtracting E q leaves an orthogonal error of squared norm ⟨q,(E* R E)⁺q⟩−||q||². Apply this independently to the local flags. For partners the minimum lifts depend linearly on q, hence attain the summed minimum on an orthonormal basis of P with one common L. The constraints do not require orthogonality between the two sets of lifts. Compactness gives attainment whenever feasible.

If C has positive eigenvalues λ₁≥…≥λ_k with k≥p, then Σ_{j≤p}(1/λ_j−1) is a lower bound on l_min, attained whenever a leading p-plane meets the cap. This follows by distributing the diagonal weights of P in the eigenbasis, each in [0,1] and summing to p. The cap is essential. For example take n=201, p=1 and R the span of all u_i, the single partner b_1 and the entire B space from the preceding example. This has the correct rank and C has one nonzero eigenvalue equal to one. The unrestricted spectral cost vanishes but every feasible lift of a unit partner would concentrate at site one, so the capped problem is infeasible. Failure of the test is not evidence of a physical gain.

## Reproduction history, 2026-12-30
During FA a filename collision overwrote the untracked W arithmetic script and output. Their original SHA-256 values were 4d49fefc392345a0fe0377a04a3a9c7bc5aaa2c14627b1d71497406964c4ad7f and 56eec11c230a79b4bedfea947fe780a205589d260eb35bc1a1cd9a347ad29910 respectively. The original bytes were unavailable. The replacement independently checks the dimensions, three squared costs and strict margin above from V, W and M with rational arithmetic. FA now uses graph_overlap.py.
