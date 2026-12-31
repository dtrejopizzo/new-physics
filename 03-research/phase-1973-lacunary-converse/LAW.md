# A dimension converse without a parity hypothesis
## Record check
[Design](DESIGN.md), [1969 A](../phase-1969-orbit-converse/LAW.md), [1970 A](../phase-1970-suffix-tilt/LAW.md), [1972 B–D](../phase-1972-entangled-bases/LAW.md), [sources](bibliography/). The factor four below arises because the commutator squares the dyadic coefficients. No diagonal or parity requirement is imposed on storage.

## LC1973A · PROVED · Statement and finite reduction
Use the two thermal questions of 1963, p=(1−b)/2 in (0,1/2), fixed λ=uc>0 with λ/p≤1/8 and 12Rλ≤1, R=(1−p)/p. Let Δ_d be the unrestricted oracle minus the best average sign mutual information with d coherent levels and unlimited standard Borel classical labels before disclosure, in nats. For every p≤q≤1/2 with Bernoulli relative entropy K(q) to p at most four bits,

    limsup_{d→∞} −log₂ Δ_d / log₂ d ≤ 4/h₂(q).

The inputs, admissible resources and strictly positive finite-d loss are as in 1966. Only the small-signal regime of 1969 is used. No free pre-shared entanglement is added.

It suffices to rule out sequences with m≥N input spins, log₂ d≤(1−ε)N h₂(q) and mean regret g≤2^(−(4+δ)N) for fixed positive ε,δ as N tends to infinity. Indeed, given a larger limsup, take N just above log₂ d/h₂(q) by a sufficiently small fixed factor and use near-optimizers with slack in δ. For any strategy substitute the fixed product tail after m spins before applying its encoder. This leaves the baseline output unchanged and changes each posterior mean by at most λ2^(−m)/√(1−b²), by the order estimate of 1963D. Hence mutual information changes uniformly by at most this bound times atanh(λ/√(1−b²)). Take m sufficiently large for each N. No upper bound on m is needed below.

Use the matrix-valued instrument densities of 1972B and refine each into finitely many Kraus rows of the Choi square root, retaining the index as an extra classical label. This is Borel in the density, and ignoring the extra index simulates the old strategy. Write W_l for the resulting single Kraus map from the m-spin space to d levels, E_l=W_l*W_l, ∫ E_l dl=I under a dominating probability. Then rank E_l≤d, with no constraint on its matrix entries. Use the old decoders if desired. By 1969A and the tail removal in 1972B, for each P=X,Y there are stored Hermitian L_P(l) such that, with S_P=Σ_{i=1}^m 2^(−i)P_i and ρ the p-product density,

    D_{P,l}=L_P(l) W_l−W_l S_P,       ∫ ||D_{P,l}√ρ||₂² dl ≤ Cg.

Here and below matrix Schatten norms are unnormalized and constants can depend on the fixed signal, tilt and slack but not on m,N,j,d.

## LC1973B · PROVED · Tilted commutators with buffered projections
Fix j≤N. Let σ be product with bias p before j, normalized trace at j, bias q on j+1 through N, and p thereafter. Write ||F||_σ=||√σ F √σ||₁. On the tilted suffix let Π₀ be the diagonal projector where the base-two log likelihood of q relative to p is at most (N−j)K(q)+δN/2. Define Π₁,Π₂ by raising this threshold by one and two times a fixed constant greater than the maximum single-bit log likelihood change. Thus a single flip maps each range into the next. The excluded σ-mass of Π₀ is exponentially small uniformly in j by the bounded-increment argument of 1972C.

Set e_j=√g 2^((N−j)K(q)/2+δN/4). The order bound Π₂σ≤C 2^((N−j)K(q)+δN/2)ρ includes the one tracial site and two fixed buffers. From [E_l,S_P]=D_{P,l}*W_l−W_l*D_{P,l} and trace Hölder on the two projected legs,

    ∫ ||Π₂ [E_l,S_P] Π₂||_σ dl ≤ C e_j.

Indeed the integrated squared norm of W_l Π₂√σ is at most one and the D term costs at most C e_j². It is crucial to tilt before taking the square root.

Let Z₀=Σ 4^(−i)Z_i=[S_X,S_Y]/(2i), where i in the denominator is the imaginary unit. By the commutator product rule,

    ∫ ||Π₁ [E_l,Z₀] Π₁||_σ dl ≤ C e_j.

To see this, insert Π₂ between the inner commutator and the outer S_P on both sides of each product, using the one-flip range property. Left and right multiplication by S_P costs at most √R in the weighted trace norm since conjugating each bit flip by σ^(±1/2) costs at most √R and the coefficients sum to at most one. No inverse smallest eigenvalue of the whole prefix is used.

## LC1973C · PROVED · Suppression of coherences and recovery of one bit
For r≤m write O_r(F)=(F−Z_r F Z_r)/2, selecting entries differing at site r. For F=Π₁ E_l Π₁,

    ∫ ||O_r(F)||_σ dl ≤ C 4^r e_j.

Indeed eigenvalues of Z₀ at strings first differing at t≤r differ by at least 2·4^(−t)−2Σ_{i>t}4^(−i)≥(4/3)4^(−r). Choose a nonnegative probability density on the real line proportional to (sin(x/4)/(x/4))^4. Its first absolute moment is finite and its characteristic function vanishes outside [−1,1] by fourfold convolution of interval indicators. Average conjugation by exp(i x 4^r Z₀) against this density. The average kills all entries selected by O_r. Subtract from F, apply the contractive O_r and integrate the derivative of the conjugation. Since σ and Π₁ commute with Z₀, B gives the claimed estimate. This bound uses no algebraic symmetry of E_l.

Let B be the product of I−O_i for i<j, A=B(I−O_j), H=B O_j. These contractive selectors ignore all bits after j. Set w_i=2^(−i). Multiplication on either side by X_i toggles difference bit i. Thus

    H([F,S_X]) = w_j [AF,X_j] + Σ_{i≠j} w_i [T_i F,X_i],

where T_i=H for i>j and for i<j one replaces the factor I−O_i in H by O_i. Each T_i contains O_min(i,j). Sandwich by Π₀. The left side now equals H applied to Π₀[E_l,S_X]Π₀ by the buffer property. Thus

    w_j ∫ ||Π₀ [AF,X_j] Π₀||_σ dl
       ≤ C e_j (1 + Σ_{i≠j} w_i 4^min(i,j)) ≤ C' 2^j e_j.

Write R_j^a for averaging bit j against the Bernoulli a state and replacing it by identity. On the j-diagonal this average for a=1/2 is the half sum with the X_j conjugate. Since X_j commutes with Π₀ and σ, the last estimate after division by w_j and the O_j estimate bound the integrated compressed norm of (I−R_j^(1/2))B E_l by C 4^j e_j. Here the superscript denotes the tracial state. Both positive families B E_l and R_j^(1/2)B E_l integrate to identity. Removing compression costs at most twice the square root of excluded mass per family by splitting off one excluded leg at a time and applying trace Hölder to the square roots followed by integral Cauchy–Schwarz. Since 4^j e_j≤2^(−δN/4) by K≤4, the uncompressed error is exponentially small uniformly in j.

## LC1973D · PROVED · Rank test
Let σ' equal σ with q in place of the tracial site. Since R_j^p fixes site-independent operators, for G=B E_l and F=G−R_j^(1/2) G we have

    ||G−R_j^p G||_{σ'} ≤ 2·2 ||F||_σ.

Indeed changing the tracial site to either p or q costs at most 2 by two-sided multiplication. Partial trace after weighting with p contracts trace norm on Hermitian matrices, and tensoring the identity on the output site contributes unit mass in the q metric.

Let ν be q on the first N sites and p beyond N. Telescope the product of the commuting R_j^p over these sites from left to right. For the difference on site j the preceding sites have been averaged with p, which absorbs B exactly because the p density is diagonal, so by the same partial trace contraction its ν-norm is bounded by the σ'-norm just estimated. There are at most N terms. With F_l the p-average of E_l over the first N sites, C gives

    ∫ ||√ν E_l √ν − ρ_q^{⊗N} ⊗ (√ρ_tail F_l √ρ_tail)||₁ dl → 0.

Here ρ_q is the single-site q density and ρ_tail the product beyond N within the coded prefix. The first matrix has rank at most d. The second has at most a vanishing fraction of its trace on any rank d projection: for each eigenvalue of the tail factor the largest d prefix probabilities have sum at most the mass of d most likely q words. This mass tends to zero since log₂ d≤(1−ε)Nh by the typical word estimate of 1970D. Test on the complement of the first matrix's range and integrate. The tail traces integrate to one, contradicting convergence.

## LC1973E · PROVED · Comparison
For p=1/4096, u=1, c=1/65536 the signal tests hold. Take q=2/5. Then h₂(q)>24/25 since 5^25>2^34 3^15. Also log₂(4096/4095)<1/100 by the integer test below. Hence K=12q−h₂(q)+(1−q)log₂(4096/4095)<4. The upper bound is strictly below 25/6 versus 12+2 log₂(200/147) in 1969.

More generally take q_a maximal in [p,1/2] with K≤a. The optimized cutoff in [1967](../phase-1967-thermal-coding/LAW.md) provides the lower exponent 2/h₂(q₂). The upper exponent 4/h₂(q₄) is at most twice that since q₄≥q₂. Retain stronger previous bounds where applicable. Exact unrestricted optimality remains open.

## LC1973F · NUMERICAL · Controls
[Integer tests](checks/control.py) and [output](experiments/control.txt) check the example and finite selector identities through seven sites. They do not establish asymptotics.
