# CLOSED · Charged memory above a filled sea

## Record check

[643](../phase-643-filled-sea-diameter/FINAL-MEMO.md) gives the neutral comparison. [1021](../phase-1021-memory-assisted-aperture/FINAL-MEMO.md) reopens with filled negative frequencies. [1020](../phase-1020-interleaved-route-test/FINAL-MEMO.md) supplies the audit application. [Design](DESIGN.md), [search](bibliography/), [code](checks/response.py), [receipt](experiments/response.txt). Constants chosen during analysis. Priority open.

## FMR1 · PROVED · Response column

Use FSD1 on a centered unit time interval. Frequencies x are in inverse aperture units. H on excitation Fock space multiplies each sector by the sum of absolute frequencies on its maximal graph domain. Use form expectations in units ℏ/T. Order an arbitrary finite fermionic memory R first, then the port. Physical annihilation a carries memory parity P and acts on the port by positive particle annihilation plus conjugate negative hole creation. Total charge counts memory and particles positively and holes negatively.

D(e) maximizes in the supremum sense the absolute probability difference over R, charge-invariant effects A in the joint memory and local field von Neumann algebra and two normal invariant preparations with identical memory marginal and port mean energies ≤e. Stored energy is unpriced. Put Vr=r⊗Ω for the excitation vacuum Ω, B=V*AV and g the unit constant time mode. Define

    T+ = P V* [a(g),A] V,    T− = P V* [a†(g),A] V,
    K = sup over R,A of ||T+*T+ + T−*T−||^(1/2).

The two entries lower and raise memory charge respectively. Each Majorana a+a† or i(a−a†) at g has norm one, so its commutator with A−I/2 has norm ≤1. Averaging squared compressed norms on each vector gives K≤1. With one memory annihilator c take A=(I+c†a(g)+a†(g)c)/2. The exchange term swaps single occupations and vanishes otherwise. CAR give column entries Pc/2 and −Pc†/2, hence K≥1/2.

Write b± for ordinary port excitation annihilators without memory strings. For the normalized indicator f of (0,b) in either excitation copy, b≤1/4,

    ||V*(I⊗b±(f))AV − √(b/(2π)) T±|| ≤ b.

Indeed the physical annihilator on the positive band or creator on the reflected negative band kills Ω on the right. Replace the product by a commutator and remove P. The part outside the time interval commutes with even A by graded locality, also in weak closure. Inside, the wave differs from √(b/(2π))g in norm by at most √(b/(2π)) b/2 by the exponential difference bound. Centering the effect proves the estimate.

## FMR2 · PROVED · Uniform remainder

Set u=1_(0,1/4)/√(2π), Y the sum of Tj⊗bj†(u) and their adjoints, and D₀=A−B⊗I−Y. Its vacuum block vanishes and its norm is ≤1+4||u||<2. Let P_b require vacuum outside absolute frequency b, allowing arbitrary soft particle and hole populations. We claim

    ||P_b D₀ P_b|| ≤ 42 b.

Here are details controlling the memory amplification of FSD2. The local Fourier map L into the signed band has trace norm ≤√(b/π) exp(b/2) by summing rank-one Taylor kernels (each term costs at most √(b/π)(b/2)^n/n!). Removing the constant term leaves ≤0.34 b^(3/2) using exp(b/2)≤1/(1−b/2). Each local right singular mode splits as s_i l_i + √(1−s_i²) h_i in orthonormal low and high families. Zero singular modes stay high. Rotate h_i to that combination by the anti-self-adjoint sum G of θ_i times a†(l_i)a(h_i) minus its adjoint, θ_i=arcsin s_i. Each unweighted generator has norm one by the two-mode CAR. Thus ||G||≤π||L||₁/2≤1.1√b and the sum converges in norm.

Write A=exp(G) A₀ exp(−G) with A₀ even on high modes and memory. Truncation after the commutator costs ≤2||G||²≤3b by the integral remainder. In G project low legs onto the two half-band constants with projection Q. The discarded hopping matrix has trace norm ≤π||(1−Q)L||₁/2 by right multiplication by the map sending h_i to the right singular vector times θ_i/s_i. Taking its own singular decomposition bounds the discarded generator by this same norm. The commutator error is therefore ≤3b.

Compression of A₀ to high vacuum leaves only a memory operator. In the commutator, low fields commute with even A₀, leaving one low field times an odd high-memory coefficient. In memory, low, high order, terms odd in high fields vanish in the high vacuum. Surviving coefficients have odd memory degree and no low parity string. These polynomial identities extend by bounded weak approximation and normal compression. Thus up to 6b the compression is a memory constant plus two memory coefficients multiplying normalized soft excitation creators and their adjoints. Its vacuum block fixes the constant to B within 6b. Vacuum-to-one blocks fix each coefficient to √(b/(2π)) Tj within 7b by FMR1. This gives (6+6+4·7)b≤42b as claimed.

For a purification of either preparation, compression at 1/4 changes expectation by ≤8√e by the energy tail. At successive r=1/4,1/8,... the shell P_r−P_(r/2) costs energy at least r/2, so the change is ≤84r√(2e/r) by subtracting quadratic forms. The projections converge strongly to the vacuum block. Summing yields |⟨D₀⟩|≤212√e independently of memory size.

## FMR3 · PROVED · Matching coefficient

For 0<e≤1/16 put I=log(1/(4e))/(2π). Below e the contribution of Y has norm ≤4√(e/(2π))≤2√e. On (e,1/4) the sum of squared norms of the two annihilators smeared with u restricted to this band acting on a purification is ≤eI. Indeed apply weighted Cauchy–Schwarz with weight x to each annihilation density, whose integrated weighted squared norms sum to the form energy by the sector definition. Pair with the T column on that purification. Since the B terms cancel,

    D(e) ≤ 4K√(eI)+428√e.

Choose a unit memory charge eigenvector r with column norm k arbitrarily near K, varying R,A as needed since the squared column preserves charge. Form χ by summing Tj r tensored with one excitation in copy j of wave 1_(e,1/4)/(x√(2π)), then multiplying by √e/(k√I). It has energy expectation e before normalization and squared norm n=(1−4e)/log(1/(4e))<1. The states √(1−n)Vr ± χ have common total charge and identical memory marginal by port orthogonality. Their Y expectations differ by 4k√(1−n)√(eI). Subtract at most 424√e for the two remainders. Taking the supremum gives

    D(e) = 4K√(e log(1/e)/(2π)) + O(√e).

For neutral memory with trivial charge action the column vanishes and FSD1 supplies a matching order √e lower bound. The enhancement needs access to charge coherence across subsystems. These optimizing preparations are unrestricted correlated inputs, not a fixed continuous packet family.

## FMR4 · CONDITIONAL · Alarm application

Under IRT2 with one such port, no bypass, common conditional memory marginal and each conditional incident energy ≤10^−8, any alarm effect after common charge-preserving processing has probability gap <1/20. Pull back the effect and use FMR3 at the cap where I<3. The receipt checks arithmetic only. This gives neither device feasibility nor a universal ceiling. Next test whether a continuous phase family retains the enhancement with a common calibrated reference. The exact value of K remains open.
