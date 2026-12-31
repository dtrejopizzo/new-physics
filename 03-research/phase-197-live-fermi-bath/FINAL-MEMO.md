# CLOSED · A dynamically excited continuum storage sea

## Record check

[Persistent bath](../phase-196-persistent-bath/FINAL-MEMO.md), [pulse schedule](../phase-195-signed-chain/FINAL-MEMO.md), [earlier projection](../phase-093-chiral-interaction/FINAL-MEMO.md), [sources](bibliography/). Route 196-1 reopens with an explicit storage line. Priority OPEN.

## LFB1 · PROVED · Bounded interaction on an unbounded chiral spectrum

Use an additional independent spinless chiral line, not one of the four capture streams. Its one-particle space is L² of the real arrival coordinate x in seconds. In angular Fourier variables the free generator is multiplication by ν on the maximal domain {f:ν f in L²}, self-adjoint by real multiplication. Use its unitary translations on the CAR generators and the gauge invariant Fermi state with negative frequencies filled. Work in its cyclic representation: the inner product on algebra elements is the state of A*B modulo null vectors, completed, with cyclic vector the identity class. Left multiplication is bounded by the algebra norm. Free translations preserve the state and hence act unitarily there, strongly continuously by continuity on finite field polynomials and density. No filled vector in the empty-vacuum Fock space or finite sea trace is required.

Let W=40Δ and f(x)=√(2/W) sin(πx/W) on [0,W], zero outside. This unit vector has square integrable weak derivative of norm π/W since the endpoint values vanish. For f_t the free translate, ||f_t−f_s||≤π|t−s|/W by Fourier multiplication. Use N(f)=a*(f)a(f), a projection by CAR. The field norm bound ||a(f)||≤||f|| follows from the anticommutator, giving ||N(f_t)−N(f_s)||≤2π|t−s|/W.

Let Q=n₁−n₂ and, in the bath interaction picture during each delay, choose the angular Hamiltonian residual

    D(t) = g Q ⊗ (N(f_t)−I/2),      gΔ=1/2.

Use absolute time for translation across trials. The coupling is to a normalized extended mode, a rank-one bilocal kernel f(x) conjugate(f(y)), not a point charge density. Products of even operators on distinct registers commute. The sector trace of Q is zero. Thus AΔ≤1/4 and BΔ²≤π/40<0.1. Bounded norm-continuous generators on each storage interval give the unitary by the convergent time-ordered series, concatenated with free motion outside. No derivative bound across a disconnected register change is used. The model grants switching at the endpoints. Consecutive modes displaced by 2Δ have overlapping support and nonzero inner product by positivity inside the support. The sea is neither reset nor projected onto holes or particles after a trial.

## LFB2 · PROVED · Strict departure from Wick factorization

Consider a separate diagnostic on the first storage interval, time origin zero, with a known Slater input (|13〉+|23〉)/√2. Then Q has zero mean and Q² has mean one. Split f into normalized negative and positive frequency parts u,v. Both original parts have squared norm 1/2 since f is real. On the two bath modes the sea has u occupied and v empty with certainty. In that one-particle basis N(f)−I/2=X/2 for the Pauli matrix X. Use bath observable Y₀=−Y, extended as the corresponding number-conserving bilinear (zero on empty and double occupation), of norm one. Its initial mean vanishes. The bath factor satisfies i[X/2,−Y]=Z on this subspace, with Z expectation one.

Use dimensionless time s=t/Δ in the interaction picture of both free propagation and the actual signed controls. Read Q and Y₀ there, equivalently rotating the final measurement bases in the laboratory. The generator H(s) is D in that frame times Δ. Its norm is at most 1/4 and its Lipschitz constant at most

    L=π/40+2(2π·768)/4,

since the additive two-particle control norm in these units is at most twice the one-body peak. For O=Q⊗Y₀, the initial derivative i⟨[H(0),O]⟩ is 1/2 by the preceding two-mode calculation. For any unit-norm observable the error of first-order expectation expansion at zero is at most (L+1/8)s²: replacing H(t) by H(0) in the integrated commutator costs Ls², and the change in state costs at most the double-commutator bound 4(1/4)²s²/2. Each initially centered marginal has absolute mean at most s/2 by integrating its commutator. Hence the connected expectation is at least

    s/2 − (L+3/8)s².

At s=1/100000 this exceeds 0.0000047 by the [exact check](experiments/live.txt). Both factors are bilinears, including after the passive control rotation. All cross two-point functions vanish by separate charge symmetries of the initial state and dynamics. Consequently Wick factorization would give zero connected expectation. This is a finite-time witness against a single quasifree state. It does not exclude mixtures of quasifree states or establish contextuality. The test needs access to frequency-split bath modes, which are not compactly supported, and interrupting the echo. It is not an extra observation in the reconstruction run.

## LFB3 · CONDITIONAL · Reconstruction implication

Under PBM3's capture, source and trusted-control assumptions this same Hamiltonian on the entire repeated storage schedule meets both operator bounds for every conditional bath state. Thus the 706-millionths risk ceiling applies without freezing the storage sea. The classical worst-case comparison uses a family including zero coupling. The diagnostic proves that the model can generate a non-Wick joint state, not that interactions enhance the disk information or that the terminal counters detect it. Capture and storage leads remain independent. Next test what bath correlations can be inferred from strictly bounded observation windows.
