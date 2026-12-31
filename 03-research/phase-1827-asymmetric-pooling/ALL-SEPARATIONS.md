# Free reference locations and arbitrary conditional planes

> **2026-12-30 correction** [ED–EG](DISK-RISK.md). Multiply scaled traces by 2/3 to obtain Fisher information. EC reports scaled trace, including the table. Its physical upper bound is .60630 and the physical B value exceeds .61032. Historical replay outputs retain their original units.

## Record check
[Design](DESIGN.md), [screen](bibliography/), [EA](PLANE-BOUND.md), [DV](TWO-OUTPUTS.md), [DY](PLANE-READOUT.md). The initial spectral estimates using only the positive wedge did not close distance one. Exploratory floating evaluation suggested retaining the leading pair wedge as well and evaluating its directional cost. Only the [integer enclosure](checks/all_separations.py) is used for the [bounds](experiments/all_separations.txt). Priority OPEN.

## AP1827EC · PROVED · Separation for the two original networks
At the center of the DO disk with transmission 4/5, use the original n=16 networks A and B, each with 20 inputs including padding and 40 retained modes. Allow two adaptive orthogonal reference measurements as in DS, then any conditional two-dimensional partner subspace, then any POVM on that plane's Fock space. In units of Fisher trace per block,

    sup A < .90945 < 118861214/129833825 ≤ sup B.

The upper bound is uniform. Exact optimizers are not identified. This does not compare every Fourier choice in DT, nor allow switching the partner plane after the first partner count, mixing reference and partner sectors, or joint decoding of different blocks.

### Reduction
By DV grant access to the simulation seed, so deterministic site trees suffice for an upper bound. DY reduces every conditional decoding to counting an orthonormal pair r,s. In original A the retained v and g projections have Fourier sets 6 through 15 and 2 through 15 respectively. Translation preserves them and reflection followed by complex conjugation interchanges the two flagged sites while preserving the trace objective. It suffices to study sites 0,j for j=1,…,8. Use EA for j=8.

Write V_i,G_i for the **unnormalized** projected site vectors. Define B₀=Σ w_i V_i G_i* over the two sites. For equal bits use weights (1,1) and restore the common scalar later. For mixed bits use (3/5,−2/5). Write singular values √m, k√m with 0<k<1, and corresponding left and right vectors a,f and b,e, respectively (pairs a,b and f,e). This ordering and nondegeneracy are certified below.

The normalized directional response is the Hermitian off-diagonal operator with upper block exp(iφ)B₀/√m. Its eigenvalues are ±1,±k and zeros. Denote it by T. The modulus is independent of φ. Use EA's x_r,x_s,C,S with normalization α=√m, restoring the common scalar in α for equal bits. Choose φ along the summed slope. For P the two-plane projection, 2C=Tr PT and the relative trace is b(d)S+[a(d)−b(d)]C² with the scalar functions of EA. Here and below d is the summed squared local minor, not site distance.

### Two simultaneous overlap bounds
Put ξ=r∧s and use EA's local minor map W, with ||W||²≤D=5/8. In the eigenbasis of T let u be the squared wedge coefficient for eigenvalues (1,k) and v that for (1,−1). These are orthogonal coordinates, so u+v≤1. Write ξ₊ and ξ₀ for their unit wedges. The local minor vectors up to global phase are

    Wξ₊ = (a_i e_i − b_i f_i)_i / 2,      Wξ₀ = (a_i b_i)_i.

Indeed the positive vectors are balanced combinations of the corresponding singular vectors with a common phase. Set E=||Wξ₊||², d₀=||Wξ₀||² and R=||W*Wξ₀||²/d₀.

For a positive contraction H and unit vectors with expectations x,y, splitting their inner product through H and I−H bounds squared overlap by (√(xy)+√((1−x)(1−y)))². Apply this to W*W/D. For v sharpen it by taking the rank-one operator |W*Wξ₀⟩⟨W*Wξ₀|/(d₀R). Its expectation at ξ₀ is d₀/R and at ξ at most d/R by Cauchy. The overlap bound increases in the smaller argument until equality of arguments. Thus with

    F(d,t,h) = (√(dt)+√((h−d)(h−t)))²/h²,

we can impose u≤F(d,E,D) for d>E and v≤F(d,d₀,R) for d<d₀. Use one otherwise. Importantly R need not bound W*W globally.

### Coupled slope bound
Let z be the total squared wedge weight of basis pairs involving at least one zero eigenvalue. The remaining weight 1−u−v−z has eigenvalue sum at most 1−k. Since the one-body trace on the plane is the weighted sum of the pair eigenvalues (expand ξ in Slater coordinates),

    2C ≤ (1+k)u + z + (1−k)(1−u−v−z).

For each output vector let t_i be its squared mass outside the ±1 subspace and z_i its mass in the kernel. Its response norm is at most 1−(1−k)t_i−k z_i by taking its own direction. Squaring costs at least k² z_i relative to [1−(1−k)t_i]² because the latter bracket before squaring is at least k. Also Σz_i≥z and Σt_i≥1−v by counting the corresponding occupations in the wedge. The convex decreasing square on [0,1] has largest two-term sum under this last constraint at 0,1−v. Therefore

    S ≤ 1−h+h²/2−k² z/2,      h=(1−k)(1−v).

This step retains the loss from putting either output outside the leading singular pair.

### Exact finite maximization of the upper envelope
For fixed d the resulting majorant is convex in (u,v,z), since a(d)≥b(d)>0 and the upper bound on C is nonnegative. For z use zero and 1−u−v. On the clipped triangle with u≤U,v≤V check (0,0),(U,0),(0,V),(U,min(V,1−U)),(min(U,1−V),V). The replay enlarges U,V to interval upper bounds on each closed d cell, then uses those exact enlarged vertices. It never assumes the true maxima occur at sampled d.

The replay builds complex Fourier kernels using nested square roots and integer endpoint rounding at scale 10²⁴. It computes the two squared singular values from the trace and determinant of DT. Applying B₀B₀* minus the opposite squared singular value to V₀ isolates each left singular line inside the two-dimensional range. The normalization divisions certify nonzero vectors. Applying B₀* and normalizing gives the paired right vectors. For R the convolution kernel of WW* is the pointwise product of the two retention kernels. Nonnegative radicands are intersected with the nonnegative half-line. Both bit types use 4096 cells for distance one and 512 for each distance two through seven.

For a given distance let M and H be the upper bounds on m times relative trace for equal and mixed bits. Conditional on first bit zero the trace bound is 2(q p² M + p H)/q². Conditional on one it is 2(p q² M + q H)/q², exactly q/p times the former. Hence maximizing these bounds over distances before averaging gives the same upper bound as maximizing the combined expression 4p² M+4p H/q. This handles second-site adaptation without granting foreknowledge of its bit. EA supplies the same form at distance eight by its separate bit bounds.

| Distance | Trace upper, rounded up |
|---|---|
| 1 | .909448 |
| 2 | .827709 |
| 3 | .803545 |
| 4 | .816269 |
| 5 | .791820 |
| 6 | .791462 |
| 7 | .791898 |
| 8 | .906500 |

DX attains the stated lower bound on B by counting both ports. This proves the strict comparison. These are bounds on local information, not a finite-shot minimax gap. The result removes the site constraint from EA while keeping the original signal model and receiver budget.
