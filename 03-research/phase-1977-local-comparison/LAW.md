# Multiscale energy comparison and the exact local price
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1976](../phase-1976-schmidt-energy/LAW.md), [1973](../phase-1973-lacunary-converse/LAW.md), [1970](../phase-1970-suffix-tilt/LAW.md). We derive a form inequality before imposing a marginal or rank. The subsequent rate theorem uses both constraints.

## MC1977A · PROVED · Statement
Use H,D,G,B,s,w of 1976 on m sites. On doubled site j let P_j project onto the unit vector v_p=√(1−p)|00〉+√p|11〉. Put Q_j=I−P_j and L_a=Σ 2^(−aj)Q_j for a>0. Uniformly in m,

    c_s L_4 ≤ H ≤ C_s Σ j² 4^(−j) Q_j

with positive constants depending only on s. Write l_a(d) for the supremum over m of the minimum L_a energy at Schmidt number ≤d with the prescribed thermal input marginal. These minima increase weakly by tracing out extra pairs (local Kraus maps cannot increase pure matrix rank). The same theorem holds with both marginals prescribed. With binary entropy h, Bernoulli relative entropy K(q)=D₂(q||p) in bits, q_a maximal in [p,1/2] with K(q_a)≤a,

    lim_{d→∞} −log₂ l_a(d)/log₂ d = a/h(q_a).

This separates the local rate problem from collective cancellations.

## MC1977B · PROVED · First mismatch
Use Hilbert–Schmidt norm throughout. Split M by its matrix entries into diagonal and first differing bit r, writing u_r for the norm of the latter component. The commutator [D,G] in 1976D and ||D||,||G||≤1+s imply

    Σ 16^(−r) u_r² ≤ (9/16)||[M,Z]||² ≤ (9/8)(1+s)² E(M)/s².

Indeed the first differing bit gives eigenvalue distance ≥(4/3)4^(−r). Let T_j select entries differing at j, and A_j pinch the first j bits (keep entries agreeing there). Then

    Σ 16^(−j)||T_j M||² ≤ (16/15) Σ 16^(−r)u_r².

This follows by charging an entry only from its first mismatch onward. The same bound holds with T_j replaced by I−A_j.

## MC1977C · PROVED · Control of diagonal dependence
Write D=Σ w_i D_i using the single-site lowering matrices. Let U_j select entries first differing at j and b_j=||U_j D M||. Since the lowering operation on either leg toggles the difference bit or gives zero, the i=j contribution is exactly w_j D_j A_j M. For i<j the incoming entries first differ at i. For i>j they first differ at j. Hence

    w_j ||D_j A_j M|| ≤ b_j+(1+s)(Σ_{i<j} w_i u_i+w_j u_j).

Multiply by w_j. With z_i=4^(−i)u_i the contamination becomes at most (1+s)Σ_{i≤j}2^(i−j)z_i. Its sequence norm is ≤2(1+s)||z|| by summing shifted sequences. Also Σ b_j²≤E(M). On the j-diagonal the local map is (x,y)↦x−s y, so ||D_j A_j M||=√(1+s²)||Q_j A_j M||. Combining B and the triangle inequality gives

    √〈M,L_4 M〉 ≤ (1+(2(1+s)+√(16/15))·3√2(1+s)/(4s)) √E(M).

For the other direction D_i and G_i annihilate P_i and have norm ≤1+s. Apply Cauchy–Schwarz to Σ w_i ||Q_i M|| with factors 1/i and i w_i ||Q_i M||. This gives C_s=4(1+s)² since Σ i^(−2)≤2. No site independence of M is assumed.

## MC1977D · PROVED · Filtered rank converse
Take fixed q in (p,1/2] with K(q)≤a. Suppose there are states Ω on N pairs with input marginal ρ_p^⊗N, Schmidt number d with log₂ d≤(1−ε)Nh(q), and L_a energy ≤2^(−(a+δ)N) for fixed positive ε,δ along an unbounded sequence. Here ρ_p=diag(1−p,p). Define Ω_j by applying the positive diagonal filter √(ρ_q/ρ_p) on input sites j through N on both legs of Ω, with Ω_{N+1}=Ω. These are normalized by the marginal and retain Schmidt number ≤d. Their input marginals are product with the selected biases.

In Ω_{j+1} the probability of Q_j is exponentially small uniformly in j. Indeed split the suffix likelihood at 2^((N−j)K(q)+δN/2). Below threshold the probability is bounded by this factor times 2^(aj−(a+δ)N), at most 2^(−δN/2). Above it Q_j commutes with the suffix filter and is bounded by identity, so the contribution is at most the q-law upper tail of the log likelihood. This is exponentially small by Hoeffding for N−j independent bounded summands with excess δN/2 (empty suffix has zero tail).

Consequently Ω_{j+1} differs in trace norm by exponentially little from P_j tensor its own reduction off j. Indeed compression by P_j costs at most twice the square root of the failure probability by two-leg trace Hölder, and replacing the reduced compressed operator costs at most the failure probability. Filtering site j costs at most the fixed squared filter norm and converts v_p exactly into v_q. Thus Ω_j is exponentially close to the q pair tensor the reduction of Ω_{j+1}. Iterate from N down to 1, tracing out earlier sites as needed: the reduced state on j through N differs from the q product there by at most the previous suffix error plus the uniform local error. Hence Ω_1 approaches the pure q product on all pairs.

But the squared overlap of any Schmidt-number-d state with that product is at most the mass of the d largest q words by 1976D. This tends to zero: words with probability above 2^(−(1−ε/2)Nh(q)) have vanishing total mass by the law of large numbers for self-information, and the rest contribute at most 2^(−εNh(q)/2). This contradiction gives the upper exponent a/h(q) by taking N just above log₂ d/h(q) by an arbitrarily small fixed factor, then letting δ and this factor decrease to zero.

## MC1977E · PROVED · Attainment and collective scope
When q_a<1/2 retain the words of weight ≤ceil(N q_a). In the canonical thermal vector keep their coherent sum as one subnormalized vector and split the other words into separate diagonal vectors. This mixture has both correct marginals. Its Schmidt number is ≤2^(Nh(q_a))/q_a by the word count of [1967C](../phase-1967-thermal-coding/LAW.md). The discarded mass is ≤2^(−aN) by exponential Markov. Since every Q_j kills the full canonical vector, the retained vector costs at most the discarded mass per site by subtraction, and the split terms together cost at most that mass again. Extend beyond N with independent classical correlated pairs, adding at most Σ_{j>N}2^(−aj). Take N=floor(log₂(d q_a)/h(q_a)). If q_a=1/2 keep all words on floor(log₂ d) sites and use the same tail. This proves A.

For H the upper comparison uses the same construction at a=2 with at most polynomial overhead in N. The lower comparison controls every prefix witness simultaneously by restriction, so [1976E](../phase-1976-schmidt-energy/LAW.md) gives, in its small-signal regime,

    2/h(q₂) ≤ liminf (−log₂ Δ_d/log₂ d) ≤ limsup (−log₂ Δ_d/log₂ d) ≤ 4/h(q₄).

This recovers the existing interval independently at the energy level. It does not narrow the interval. A lower comparison by L_2 with subpower losses on relevant scales would settle the unrestricted power. The proof identifies the commutator cost in B as the source of the fourth power. A failure of that stronger form inequality alone would not establish a coding advantage.

## MC1977F · NUMERICAL · Controls
[Checks](checks/control.py) enumerate first-difference selectors, weighted gaps and thermal cutoffs. [Output](experiments/control.txt). These checks cover finite examples only.
