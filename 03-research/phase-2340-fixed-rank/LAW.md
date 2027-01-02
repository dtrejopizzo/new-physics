# A fixed accessible algebra has a resolution floor
## Record check
[Design](DESIGN.md), [screen](bibliography/), [OA](../phase-2339-occupied-aperture/LAW.md), [PB](../phase-2337-positive-band/LAW.md), [SS](../phase-2336-single-stream/LAW.md). Project, context and route searches covered retained rank, rank budgets and Borsuk arguments. [1827](../phase-1827-asymmetric-pooling/JOINT-FLOOR.md) prices passive rank on a different family. Here test equal restricted states after physical band normalization. Post-design choices include cube saturation, midpoint approximation and constants.

## FR2340A · CONDITIONAL · Contract
Use OA2339A. Fix before data a deterministic subspace S of complex dimension at most r in the first station's two aperture rails. Only its CAR algebra is accessible there, with arbitrary operations inside it and arbitrary other stations. No coupled processing before restriction. Across independent copies even collective POVMs on retained systems are allowed for the lower bound. The upper bound uses the SS settings and losses. Price r, not the number of outcomes or the complexity of synthesizing a mode. Risk is expected integrated squared error for the original unit phasor on uniform u.

## FR2340B · PROVED · Exact fibre
Let M=4r for integer r≥1. Divide u into M equal bins and let t_j be the triangular tent on bin j with slopes ±1 and zero endpoints. Put h=Σ c_j t_j/2 with real |c_j|≤1 and
    z_±=√(1−h²) ± i h.
These are allowed because the phases ±arcsin h have derivative magnitude at most (1/2)/√(1−1/16)<1 almost everywhere and are absolutely continuous. Denote the first upper rail embedding by U, the physical band projection by B and the modulated base orbital by F. Impose
    P_S U B(F h)=0.
This gives at most 2r real homogeneous equations. There is a solution saturating at least M−2r cube coordinates: start at zero and move in a nonzero kernel direction vanishing on saturated coordinates until another hits the boundary, repeating while fewer are saturated. Demodulation turns B into a symmetric low-pass projection commuting with conjugation. Thus B(F z_±) have equal nonzero norms by conjugation after demodulation and PB2337B. Their normalized projections onto S coincide (normalize before restricting).

For clarity, expand any local CAR polynomial into fields on the source band and the independent background. The latter contractions are common. Normal ordering the former uses only fixed CAR inner products. On the one-particle first station each surviving normally ordered term has at most one creator and one annihilator there. Identity terms use the same branch Gram matrix by rail orthogonality; remaining terms use only overlaps with S. This also applies to cross-branch coherences with all other stations. Hence restricted states coincide, including on tensor powers, by polynomial density. The integrated squared separation is Σ c_j²/(12 M³)≥1/(24 M²). By the parallelogram identity one of the two risks is at least 1/(96 M²)=1/(1536 r²), for every N.

## FR2340C · PROVED · Compression
Let P be OA2339C's guarded projection. On each first rail use Q projecting onto the span of P(F 1_{u in bin j}) for b equal bins. The rank is at most b, and Q≤P so thermal trace cannot increase. For the normalized band orbital p of Fz, use the midpoint phases in each bin to get
    ||(1−Q)p|| ≤ ||(1−P)p|| + dist(Pp,ran Q)
                 ≤ 400/W + 9/W + 1/(2b).
Indeed projection contracts, PB normalization costs at most 9/W, and the phasor is 1-Lipschitz. For the constant branch omit the last term. Keep the other stations exactly as in OA.

## FR2340D · PROVED · Cost of reusing the record
Use OA2339E with Q on the first two rails. Its conditional Gaussian argument still diagonalizes the compressed sign; local response bounds are unchanged. In each coherent branch at most one orbital incurs the additional 9/W+1/(2b) beyond OA's 400/W residual bound. Normalizing a projection costs at most √2 times its residual. The additional change enters twice, once in comparing the six-particle purification to the retained state, once comparing the first time law to the ideal. For b≥2 all projections are nonzero. Hence root probability distance is at most
    Δ=4000/W + 2√2 (9/W+1/(2b)) ≤ 4030/W + 1.415/b.
The time POVM remains continuous; the synthesis bins need not coincide with estimation bins. This argument controls arbitrary SS time-dependent survival under the shared channel contract.

## FR2340E · PROVED · Rate
For r≥4 use b=floor(r/2). Apply PB2337D with ceil(N^(1/3)) histogram bins and perturbation Δ. Together with B and PB2337E this gives
    minimax risk ≍ N^(−2/3) + r^(−2)
for W≥max(10^6,N^(1/3)). The sampling lower bound survives ancillary states and restriction by pulling measurements back to the band. The lower bounds combine via max≥half the sum. The upper bound uses a single deterministic space for the whole experiment and does not need the visibility or survival profile. Thus rank of order N^(1/3) suffices and is necessary in order for the optimal rate. The witness below is available simultaneously once the stated constant rank floor is met.

## FR2340F · PROVED · Finite witness
At b=512 and W≥10^6 the nearest directional mean exceeds 1/8+.026 since it is at least
    (3/8)(.7(1−(22/112)²/2)−5/24)−4Δ.
At threshold 1/8 the SS null rejection bound is 16 exp(−12.5) for 40000 trials and miss is at most exp(−40000·.026²/8). Thus at most 1024 first-station modes and ten further matched modes suffice for this witness and the joint estimator. The estimator bound is asymptotic in E; this is not a precision guarantee at 40000 shots or proof of minimum finite witness rank. Use b=max(512,ceil(N^(1/3))) to retain both properties as N grows.

## FR2340G · NUMERICAL · Boundary
[Checks](checks/control.py) test constants and a rational cube example. Changing the subspace among shots can increase its total span; B alone does not price the per-shot adaptive budget. No apparatus complexity or independent priority certification follows.
