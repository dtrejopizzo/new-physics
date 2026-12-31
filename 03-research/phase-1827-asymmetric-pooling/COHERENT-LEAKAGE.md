# Uniform stability under coherent mixing before discard

## Record check

[Design](DESIGN.md), [GD–GE](VIRTUAL-SCORES.md), [GA](POOLED-FIBRES.md), [screen](bibliography/). GE required a floor on the actual local density and then independent blocks until discard. Here even the discarded ports participate in a global rotation. The proof uses a bounded local purification generator and a variance bound on its transported sum. Radius chosen after deriving constants. Priority OPEN.

## AP1827GF · PROVED · Local cancellation survives global rotations

Use B independent nominal blocks of d physical fermion modes each, with local finite ancillary modes. Write Ψ for the even product purification at the center (each factor even). In each block split physical outputs into retained and discarded modes. Allow a passive one-particle unitary R on **all** physical outputs before discard, with ||R−I||≤δ<1. Ancillas are never observed. Denote second-quantized conjugation by α.

Suppose a scalar tangent splits into a paid part with purification derivative of norm at most s√B/2 and a residual derivative iHΨ with H=Σ H_j. Each H_j is even Hermitian on local discarded modes and ancillas, ||H_j||≤C. Then for every collective readout the directional information satisfies

    √F ≤ √B (s + 96 d C δ).

No actual output eigenvalue enters. The hypotheses concern a nominal realization and do not require that the actual receiver factorize.

### Proof

At the rotated output subtract iH acting there from the purification derivative. Its expectation derivative against every retained test is zero by commutation. Pulling back gives residual iDΨ with D=H−α_{R*}(H). Subtract its scalar mean as a phase. Cauchy-Schwarz on the derivative of a centered test mean bounds √F by s√B+2√VarΨ D. This also bounds any classical score by applying the estimate to the measurement dilation.

Let P_j project onto the local purified vector, extended by identity. These even projections commute, their product is the global vector projection, and I−∏P_j ≤ Σ(I−P_j). Thus

    VarΨ D ≤ Σ ||[P_j,D]||².

To bound each term put S=R*. For a unit physical orbital f, [a(f),H] is a sum of odd local operators of norms at most 2C||f_j||. In the anticommutator with the adjoint all cross terms vanish by CAR. Hence its norm is at most √8 C (the squared norm is bounded by the anticommutator norm). Consequently ||[a*(f)a(f),H]||≤6C. By spectral decomposition any one-body Hermitian k satisfies

    ||[dΓ(k),H]|| ≤ 6C ||k||₁.

For a fixed j let L be its physical d-plane. Construct U agreeing with S* on L. Write S*=exp(ih) with ||h||≤2δ by the principal angle bound. Let Q_t project onto exp(ith)L and set

    k_t=h Q_t + Q_t h(I−Q_t).

This is Hermitian and has trace norm ≤2d||h|| by the rank of each summand. Solve U'_t=i k_t U_t from identity. On L the path exp(ith) obeys the same equation since k_t equals h on ran Q_t. Therefore U=U₁ works. Integrating the derivative of α_{U_t*}(H) gives

    ||α_{U*}(H)−H|| ≤ 24 d C δ.

Now SU fixes L pointwise and fixes all ancillas. It fixes P_j and [P_j,H]=[P_j,H_j]. Using α_S=α_{SU} α_{U*} gives ||[P_j,D]||≤48 d C δ. This proves the claim without accumulating operator norm errors linearly in B in the root information. The finite physical spans may be embedded in continuous rails as in GA.

## AP1827GG · PROVED · Delocalized asymmetric exclusion

Take B nominal GE splitters (p=13/20, q=7/20, flip), each completed to eight physical outputs after independent loss η=4/5. Apply arbitrary R as above on 8B modes, then discard four designated ports per block. With δ≤1/25000,

    J ≤ 1585081/3125000 < 51/100 < 5/9.

This includes dense mixing between kept and discarded ports of different blocks, with B unrestricted. For example exponentiate a one-body Hermitian off-diagonal matrix with a normalized discrete Fourier matrix between the kept and discarded halves and its adjoint in reverse, at angle δ. Its generator squares to identity.

### Local purification construction

For a unit direction v use GE's virtual coefficients a,b. Purify the lossy null input by copying occupation labels to local ancillary modes, with square-root weights. This gives even parity. For a tangent take half its input score acting on the purification, then apply the nominal splitter. The partial trace derivative is correct by the score equation. Paid coefficients a,b give s=η√(a²+b²)<7η/10 since the local score means vanish. Residual coefficients 1−a,1−b give a vector of squared norm

    η² [(1−a)²+(1−b)²]/4.

Its retained density derivative is zero by GD. To realize it on the environment, write the nominal block vector as Σ √λ_i |i⟩|e_i⟩ in Schmidt form, retained leg first. All retained directions occur by GE, with minimum λ_i=m=8281/781250. Write the residual as Σ |i⟩|w_i⟩. Define K e_i=w_i/√λ_i on the Schmidt span. Zero retained derivative says exactly that the compression of K there is skew-Hermitian, by comparing matrix entries. Extend K by putting minus the adjoint of its lower left block in the upper right and zero on the complementary diagonal. Its Hilbert-Schmidt norm squared is bounded by twice the residual squared norm divided by m. The extension preserves parity because both vectors are even and the Schmidt basis can be chosen homogeneous. Thus H_j=−iK is an allowed generator with norm below 8. Only the nominal eight-mode calculation uses m. The global state needs no lower spectral bound.

Apply GF with d=8,C=8. The root bound per √B is at most 2518/3125. Divide its square by 2η² since there are 2B copies, for each direction and therefore their normalized average. See [rational check](checks/coherent_leakage.py), [output](experiments/coherent_leakage.txt) and [nominal enumeration](checks/virtual_scores.py).

OPEN. The argument pays for a local generator norm and small rotation. To remove the neighborhood restriction test the variance directly under finite rotations via the product-state contraction of the transported generators. An arbitrary receiver need not lie close to this family.
