# From an enclosing radius to a geometric median
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2008 A,D](../phase-2008-clifford-radius/LAW.md), [2009 D–F](../phase-2009-clifford-rate/LAW.md). The prior below is fixed before the choice of game. No entanglement assistance, extra classical output or postselection is permitted.

## FP2010A · PROVED · Fixed-prior value
Use the orthogonal labels v_i=e_i on the infinite Clifford chain, or the m+1 unit vertices of a regular centered simplex of even dimension m. Write ρ_v for density I+sΓ(v), 0<s<1. Order the positive prior masses p_i nonincreasingly, with at least two labels. Each label has a verification effect on the returned matrix. The erased sender has no input information and may optimize the response to the same payoff. For fixed encoder C into d dimensions, the supremum of the full minus erased score over effects is
    min_σ Σ p_i D(Cρ_{v_i},σ),
where D is half trace norm. Indeed the payoff difference is the minimum over constant states of the weighted sum of effect differences. Finite-dimensional bilinear minimax exchanges effects and center for finite lists, and each effect maximizes to D. For countable lists truncate without renormalizing: both values change by at most omitted mass since individual differences are bounded by one. Taking the supremum over C is legitimate because both encoder and effects are maximized.

Put M=min_z Σ p_i ||v_i−z|| in the real unit ball. A minimizer z exists by weak compactness and lower semicontinuity. M>0 and M≤1 by testing zero. The unrestricted supremum over finite output dimensions is sM/2. For the upper bound use Cρ_z and contraction. For the lower bound project the label vectors onto the span of the first k labels and encode by restricting to the Clifford subalgebra on that span, as in 2008D. Every matrix center gives a coordinate vector of norm ≤1. Thus the encoded value is at least s/2 times the minimum average projected distance. This minimum is at least M−Σ_{i>k}p_i by triangle inequality since each projection residual has norm ≤1 and is zero on the retained labels. Let k exhaust the prior.

## FP2010B · PROVED · Upper cost
Define N(x) to be the smallest number of largest masses with remaining probability ≤x. For ε in (0,1) let b be the least integer qubit budget whose supremal gain is at least (1−ε)sM/2. Then
    b ≤ ceil(N(εM)/2).
An even-dimensional real span of size k uses k/2 qubits by 2009B. Pad odd spans by one orthogonal direction, possible on the infinite chain or in the even simplex ambient space. This is a sufficient budget, independent of the signal amplitude at fixed relative accuracy.

## FP2010C · PROVED · A large family of good displaced directions
First consider orthogonal labels. For any ε'>ε take an encoder meeting the target with ε'. Let r_i=||e_i−z||. With Φ its adjoint, choose output symmetries U_i maximizing the signed correlations and define
    Δ_i=r_i−τ(Γ(e_i−z)Φ(U_i)) ≥ 0.
This is the decrease in directional trace norm without the factor s. By evaluating the encoded objective at Cρ_z we get Σ p_i Δ_i ≤ ε'M. Consequently at least N(ε'M/t) labels have Δ_i≤t for every t>ε'M. No division by r_i is required, even for a point mass at the median.

Fix k even among these good labels. Use the Stinespring representation Φ(U)=V*π(U)V in the tracial GNS space with trace vector Ω. Then
    ||π(r_i U_i)VΩ−VΓ(e_i−z)Ω||² = 2 r_i Δ_i ≤4t.
Subtract the mean of the k observables from each, obtaining Y_i=r_i U_i−Σ_j r_j U_j/k. Since the mean of k distinct orthogonal unit vectors has norm 1/√k, we obtain
    ||π(Y_i)VΩ−VΓ(e_i)Ω|| ≤ 4√t+1/√k =: η.
Thus the common median displacement can be removed before decoding. The Y_i need not be contractions.

## FP2010D · PROVED · Rounding and entropy lower bound
On the auxiliary equiprobable input densities I±Γ(e_i), measure Y_i and predict the sign by threshold zero. Its mean squared error against the signs is exactly
    1+τ(Φ(Y_i²))−2τ(Γ(e_i)Φ(Y_i)) ≤ η²
by C. A wrong sign costs at least one, so the threshold symmetry has correlation at least 1−2η². The auxiliary states are used to test the channel mathematically, not to change the prior in the original game. Apply the paired commuting bit construction and information bound of 2009D–E with directional deficit 2η². For each even k≤N(ε'M/t), provided 4η²<1/2,
    b ≥ (k/2)[1−H₂(4η²)].
H₂ is binary entropy in bits. This argument does not assume an optimizer in the infinite-label problem. In particular for a fixed infinite positive prior, choose ε'=2ε and t=1/4096. Then k equal to the largest even integer ≤N(8192 ε M) tends to infinity and 4η² tends to 1/64. Thus b is at least a positive constant times this covering count for all sufficiently small ε. The upper and lower quantile arguments are different.

## FP2010E · PROVED · Three different costs
For geometric p_i=(1−r)r^(i−1), fixed 0<r<1, N(x)=ceil(log(1/x)/log(1/r)) for 0<x<1. Choose ε'=2ε, t=1/log(1/ε) and round k down to even in D. Then k~log(1/ε)/log(1/r) and η tends to zero. Together with B,
    b ~ log(1/ε)/(2 log(1/r)).
For r=1/2 the largest label is a median: the triangle inequality shows moving away costs at least as much at the first label as can be saved elsewhere. Thus M=√2/2. At relative error 1/100, eight retained labels and four qubits suffice since 2^(−8)≤M/100. This is not a finite-error lower bound.

For p_i proportional to i^(−α), α>1 fixed, the omitted tail after k lies between the integrals from k+1 and k to infinity of x^(−α), divided by the normalizing sum. Hence B and D give
    b=Θ(ε^(−1/(α−1))).
The leading constant is unresolved. The baseline M differs by prior. For α<2 the divergence can even be faster than the optimized-prior cost of 2009, because the two relative errors concern different optima and different games.

For the uniform simplex, zero is a geometric median by ||v_i−z||≥1−⟨v_i,z⟩ and averaging, so M=1. At least fraction 1−2√ε of the vertices have signed deficit ≤√ε for an encoder meeting ε'=2ε. Take the largest even k≤min(m,(1−2√ε)(m+1)). Use 2009D directly on the good simplex directions with e=√ε+√(2/k), since the offset is zero. The lower budget is (k/2)(1−H₂(2e)) for 2e<1/2. Identity on m/2 qubits suffices. Consequently b~m/2 whenever ε→0 and m→∞, with no condition on their relative speeds. At fixed m exact saturation still requires m/2 since even optimizing the prior requires that dimension by 2008E.

## FP2010F · PROVED · Operational distinction
The fixed-prior cost can be large even for states with little total probability individually. It measures the dimension required to witness a prescribed fraction of the fixed-prior loss. It is not the expected code length, a worst-label return guarantee or a statement about information in a single electron. The infinite orthogonal set still has worst-case reconstruction error s/2 through every finite matrix by 2009F, independently of the prior. The uniform simplex result uses noncommuting input states, with the lower bound obtained from the same physical channel acting on commuting auxiliary preparations.

## FP2010G · NUMERICAL · Controls
[Exact checks](checks/control.py) verify dyadic threshold examples, the common-offset identity and the limiting entropy argument's error threshold. [Output](experiments/control.txt) does not numerically optimize channels.
