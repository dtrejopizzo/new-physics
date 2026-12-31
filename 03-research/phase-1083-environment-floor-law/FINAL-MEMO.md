# CLOSED · The cost of an environmental spectral floor

## Record check

[1081 NRM1–2](../phase-1081-noisy-record-margin/FINAL-MEMO.md) give the tracial dual and the tetrahedral experiment. [1082 CPF1–4](../phase-1082-coherent-purity-frontier/FINAL-MEMO.md) solve the two-level case. Here k varies with the defect budget. [Search](bibliography/) incomplete. [Checks](checks/) test rational controls. Priority OPEN.

## EFL1 · PROVED · Uniform theorem

Use a finite d-level system with normalized trace marginal, full joint matrix access versus system-only access, a faithful joint prior mean W and zero separate loss. Fix three labels in [−1,1], k≥2 environment levels, marginal σ≥αI with 0<α≤1/k, and complete reference defect ε≤δ≤1, δ>0. Write e=1−kα. The supremum of the shared penalty increase J(N)−J(M) has order

    δ² + min(δ² e/α, δ √e).

The constants are independent of k,α,δ. The upper bound holds at any d and scales at most linearly in the label count r. The lower bound uses d=3. This is a worst case under a floor, not an equivalence for each specified spectrum. The statement also holds at α=0 with the first term inside the minimum interpreted as infinity, by taking positive floors down to zero (every finite faithful example has positive floor).

## EFL2 · PROVED · Square-root comparison

Set W₀=I/d tensor σ. Then ||√W−√W₀||_HS≤4ε. For a system Hermitian contraction U and full Hermitian Z the real projection argument of NRM1 gives

    |Tr i[W,U] Z| ≤ 2ε √(Tr W Z²).

In the eigenbasis of W with eigenvalues w_i, the squared dual norm at H=i[W,U] is Σ_ij 2|H_ij|²/(w_i+w_j), by testing the inverse Jordan multiplier. Since (√x−√y)²≤(x−y)²/(x+y), the squared Hilbert–Schmidt norm of [√W,U] is ≤2ε². For a unitary split into real and imaginary contractions. Their commutators are anti-Hermitian, hence orthogonal after multiplying the second by i in the real Hilbert–Schmidt metric. This gives norm ≤2ε.

Let E average system unitary conjugations, equivalently the system normalized partial trace followed by adjoining identity. It is the orthogonal projection in Hilbert–Schmidt space onto environment matrices. Set B=E(√W). By averaging, ||√W−B||_HS≤2ε. Also E((√W−B)²)=W₀−B²≥0. Square-root monotonicity gives √W₀≥B (from the positive resolvent integral for square root and inverse order). Consequently Tr √W₀ B≥Tr B² and ||√W₀−B||_HS²≤Tr(W₀−B²)=||√W−B||_HS². This proves the comparison without an environment dimension factor.

## EFL3 · PROVED · Two upper bounds

For a full POVM use NRM1's dual Y, slack integral R and G=Re R=Y−H(F). Write g=Tr W₀ G≥0. The payoff gain is −Tr W G. Recall ||G||≤5r and Tr W₀ R R*≤5r g. Thus Tr G²≤5rd g/α by Hilbert–Schmidt contraction of the Hermitian part. Splitting σ=αI+(σ−αI) gives

    Tr W₀ G² ≤ 5r g + min(5r g e/α,25r² e).

Here the remainder has trace e and norm at most e. Expand √W=√W₀+D in Tr √W G √W. By EFL2 and Cauchy–Schwarz,

    −Tr W G ≤ −g + 8δ √(Tr W₀ G²) + 80r δ².

Using the first branch and maximizing over g gives ≤160rδ²+80rδ²e/α. Using the second with subadditivity of square root gives ≤160rδ²+40rδ√e. Take the smaller. This step includes coherently entangled measurement effects.

## EFL4 · PROVED · Uniform witnesses

All examples use the same restricted sign experiment of NRM2. Orthogonal environmental sectors with fixed weights are combined by direct sums of the subnormalized label states, allowing full matrix access. The common Jordan equations hold blockwise. For clarity on the complete defect, at each reference ratio s use the graph polarizer of CPF2. It preserves sector-diagonal inputs. An accessible X repeats across all sectors. Its squared graph norm in each sector is exactly its sector weight times (1+s) Tr(X*X)/3, since each system mean is tracial. Thus approximating the output by the same accessible scalar multiple (s−1)X/(s+1) combines sector residual bounds by weighted root mean square. Off-sector effects do not change this projection estimate.

**Flat baseline.** Pair as many levels as possible into equally weighted copies of NRM2 with z=δ/4, leaving a product singleton if k is odd. The environment marginal is flat. The scalar approximation above costs at most 4z in each pair: each entry's polarizer differs from the value at unit density ratio by at most half of log((1+z)/(1−z))≤2z. The singleton costs zero. The sector-labelled decoder gives gain at least (2/3)·2c²z²/9 with c=1/8. This proves a δ² lower bound even at e=0.

**Concentrated pair.** If e<2α or e<δ² the minimum in EFL1 is at most 2δ², so the baseline suffices. Otherwise put m=e+2α, u=δ/√m and p=max(α/m,u/4). Then u≤1 and p≤1/4. Give two levels mass m with normalized CPF2 state at bias p and coherence t=u/16. Give each other level mass α and the product experiment. All eigenvalues meet the floor. The reference residual is at most √m·8t≤δ. The CPF3 decoder restricted to the pair, with the ordinary tetrahedral readout elsewhere, gives at least

    (c²/2304) m min(u,u²m/α)
      = (c²/2304) min(δ√m,δ²m/α).

This dominates a constant times the required second term. The larger of the two witness gains controls half their sum. The proof permits k to diverge without changing the constants.

## Consequence and limits

For α=1/k only quadratic order survives. For α=1/(2k) the order is δ²+min(kδ²,δ); k growing on the scale 1/δ already allows linear loss. This is not an advantage from adding spectator levels alone. The admissible spectra change. Determine next what is possible for a prescribed spectrum, where splitting the small weights may prevent the concentrated construction. No continuum instrument or priority claim follows.
