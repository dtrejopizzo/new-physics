# CLOSED · A sharp two-query recovery frontier

## Record check

[941 HSPX3](../phase-941-hidden-spin-parity/) gives the one-sign prediction norm. [069](../phase-069-normal-envelope/) treats shared decision records and [105](../phase-105-steering-receipt/) a steering test. Here a single weighted score controls extractable Bell overlap with a fixed trusted qubit. [Search](bibliography/), [control](checks/frontier.py), [receipt](experiments/frontier.txt). Related steering and recovery literature remains unaudited. No priority claim.

## TQRF1 · PROVED · Exact envelope

Let ρ be any normal state on M₂ tensor N for any von Neumann memory N. This includes restriction to an accessible subalgebra of a larger memory. Fix two unit Bloch vectors a,b and corresponding Pauli observables A,B. Query probabilities are λ,μ>0 summing to one. The memory holder learns the requested axis and guesses the sign on the trusted qubit. No access to its actual outcome. Put

    t = λ ||ρ(A ⊗ ·)|| + μ ||ρ(B ⊗ ·)||,
    c = max ||λa ± μb||₂ = √(λ²+μ²+2λμ|a·b|).

The optimum success is (1+t)/2 by binary effect duality. Let F be the maximum overlap with the fixed normalized Bell vector (|00⟩+|11⟩)/√2 after a deterministic channel from N to one qubit. Overlap means probability, not its square root. For c<1 the sharp universal lower bound is the polygon through

    (0,1/4), (1/3,1/3), (c,1/2), (1,1).

Explicitly F≥max of the following lines:

    (1+t)/4,
    (t+2c−1)/(6c−2),
    1/2+(t−c)/(2(1−c)).

At c=1 omit the final line. Sharp means the minimum over all states and memories at each specified t. The inequalities apply also to faithful states; extremizers need not be faithful. No lower bound on a spectral gap or trace on N is used. This is Bell extraction, not recovery of every input state by a single channel.

## TQRF2 · PROVED · Positive-part channel certificate

Choose self-adjoint unitaries U,V in N attaining the two functional norms. For justification, maximize each Hermitian normal functional on the ultraweakly compact self-adjoint unit ball. A maximizing contraction is an average of sign thresholds by spectral calculus (uniform threshold on [−1,1]); normality and maximality give a maximizing symmetry. Define

    S=λ A⊗U + μ B⊗V,    ρ(S)=t.

The set of Bell effects of deterministic decoders is exactly Q≥0 in M₂ tensor N with unnormalized partial matrix trace Tr₂ Q=I/2. Indeed the adjoint decoder sends matrix units to 2Q_ij; this is unital and completely positive by factoring the positive block matrix as a Gram matrix (apply the factorization to arbitrary positive matrix amplifications). Conversely apply the amplified adjoint to the Bell projection. This set is ultraweakly compact: positivity bounds diagonal blocks by I/2 and off-diagonals by Cauchy–Schwarz. Thus F is attained.

For each affine line l above it suffices that Tr₂ l(S)_+ ≤ I/2. Then add half the missing positive partial trace to each diagonal block to obtain a Bell effect dominating l(S). To prove the trace test rotate the first qubit coordinates so A,B lie in the XZ plane. In the Y eigenbasis S is off diagonal, and its square has diagonal blocks

    D_±=(λ²+μ²)I + λμ [(a·b)(UV+VU) ± i |a×b| (UV−VU)],

up to exchange of signs. These commute since VU=(UV)*. At any spectral point of UV put x=√D_+, y=√D_−, interchanging to arrange x≥y. They satisfy 0≤y≤x≤1 by ||S||≤1, and x+y≤2c by (x+y)²≤2(x²+y²). The odd part of any continuous function of S has zero diagonal blocks by conjugation by Y. The even part is a continuous function of S². Consequently Tr₂ l(S)_+ is pointwise half the sum of positive parts of l evaluated at x,y,−y,−x. This argument uses continuous functional calculus and does not require matrix fibers for N.

Write l(z)=az+b₀ here with scalar slope a≥0. The sum of positive parts is the largest partial sum including the empty sum. The four nonempty sums are bounded respectively by

    a+b₀,   2ca+2b₀,   a+3b₀,   4b₀.

They are ≤1 exactly when l lies below the four listed vertices. Each displayed line does so because 1/√2≤c≤1 and the consecutive slopes are increasing. This proves the envelope.

## TQRF3 · PROVED · Saturation and shared classical information

At t=0 use the maximally mixed trusted qubit in product with a fixed memory. At t=1/3 use two qubits in the uniform mixture of the three Bell states orthogonal to the target. Its density is (I−Φ)/3 with Φ the Bell projector. Each Pauli functional is minus one third the Bell functional, since the identity contributes zero. Any Bell effect has ordinary trace one here, so the overlap is ≤1/3, attained by rotating an occupied Bell state to the target. At t=c choose a pure trusted Bloch vector along a longest signed sum and a product memory. The weighted absolute projections sum to c by optimizing the two signs. No product decoder exceeds overlap 1/2, attained by preparing the conjugate vector. At t=1 use the Bell state. Mix adjacent vertices with a classical orthogonal flag on the memory. Both t and F interpolate exactly since the flag can be read before choosing a decoder and each branch separately bounds the payoff. If desired the trusted marginal can always be made maximally mixed for the product vertex by flagging antipodal vectors. These witnesses also embed with an independent spectator algebra by taking a product state, since slicing out the spectator reduces any augmented strategy to one on the original algebra.

Let t_cl be the best signed score from one classical record made before the axis is known. Every record outcome prepares a conditional qubit with Bloch vector r of length ≤1. Its weighted sign score is at most c by the same signed-sum argument. Equivalently use four effects for the two guessed signs; equality requires each positive-probability conditional Bloch vector to point along its assigned longest signed sum and have unit length. Hence for t≥c,

    t−t_cl ≥ t−c,      F−F_cl ≥ (t−c)/(2(1−c)),

where F_cl is the best Bell overlap after a classical record and repreparation. The second inequality follows because separable two-qubit states have Bell overlap ≤1/2 by product-vector Cauchy–Schwarz. Both are simultaneously tight for the entire upper segment. In the Bell branch measure the conjugate of the longest-sum axis to prepare antipodal eigenstates and use their signs. In the product branch use the known pure state. In both cases reprepare its conjugate. Thus the same early classical record attains c and 1/2. At c=1 only the prediction statement applies.

For equal X,Z queries, c=1/√2. At t=1 the early-record success deficit is exactly (1−1/√2)/2 on the Bell benchmark. Here the preparation bound, the mandatory loss from early classical recording and the guaranteed quantum recovery all come from the same two axes. This is a scoped unification. It neither equates relative entropy loss to decision loss nor proves a universal law for every observable algebra.

## TQRF4 · PROVED · Spin-parity realization and limits

On the two electron spins choose X_L=X₁Z₂, Z_L=Z₁Z₂ and Y_L=Y₁. They square to identity and obey the Pauli products. The change of variables controlled by the second spin applies Y₁ when its Z sign is negative, turning X₁ and Z₁ into X_L and Z_L. Thus the representation is a qubit with multiplicity two, which can be ignored. Each queried logical X or Z sign is the product of two local spin measurements with the same second-spin setting. For the single-query masking construction of 941 rotate the first spin to the requested axis before dephasing. The two individual optimal calibration sign correlations are the corresponding normal functional norms on the same hidden N, by the argument of HSPX3. The early-record comparison restricts the hidden prediction to one record before the request. It does not impose that timing on every apparatus in 941. No untested hidden-memory decoder is claimed experimentally accessible.

Next determine which complementary entropy or full-state recovery statements follow from this task-specific certificate. In particular test whether a score separating an early record from a delayed question controls recovery of the original memory rather than one qubit.
