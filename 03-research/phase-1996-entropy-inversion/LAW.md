# Exact entropy inversion and finite-copy obstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1995 A–D](../phase-1995-entropy-crossing/LAW.md), [1994 B–F](../phase-1994-shift-recovery/LAW.md), [1988 A–E](../phase-1988-periodic-weights/LAW.md). Earlier power estimates remain subject to independent audit.

## EI1996A · PROVED · Target
Use the 1995 notation V,F,L=F−V and calibrated λ with known b in [0,1/20], a=3/4 and c=1/4. Allow any positive summable profile w of sum one. Outside a profile-independent at most countable set of biases, any ONE of these three curves on 0<λ<1/64 determines the multiset of weights. At trace the conclusion always holds. Thus for decreasing weights it identifies the experiment, including any existing memory powers. This is an exact data statement. For the finite-copy converse restrict to the periodic class of 1988.

## EI1996B · PROVED · Dimension independent expansion
For finitely many spins write R for the reference density and H for the traceless Jordan perturbation with weights d, Σ|d_i|≤1. Set g=√(1−b²), B_s=(R+sI)^(−1/2) H (R+sI)^(−1/2). By 1994B, −R/g≤H≤R/g. For j≥2 the coefficient of λ^j in D(R+λH||R) is

    (−1)^j / j ∫₀^∞ Tr B_s^j ds.

Indeed the derivative is Tr H(log(R+λH)−log R) by trace differentiation. Insert the scalar logarithm resolvent integral by spectral calculus and expand the perturbed resolvent geometrically. To justify integration, ||B_s||≤1/g and ∫Tr B_s² ds≤Tr H R^(−1) H≤1/g². The first integral inequality follows in the eigenbasis by bounding 1/[(r_i+s)(r_j+s)] by the mean of the two inverse squares. The second follows by writing H=√R K √R with ||K||≤1/g. Hence absolute coefficient bounds g^(−j)/j hold uniformly. There is no constant or linear term.

## EI1996C · PROVED · Stable symmetric polynomial
The degree 2k coefficient is an even polynomial in each d_i by conjugation with local Z. Odd total degrees vanish. It is symmetric by permutation and unchanged on appending zeros by tensor cancellation. Write p_j(d)=Σ_i d_i^(2j). Then the coefficient is a polynomial Q_k in p₁,...,p_k of weighted degree k (p_j has degree j), independent of the number of spins. Indeed group monomials by partitions of k and obtain distinct-index sums by inclusion-exclusion from products of power sums. The coefficients stabilize since no monomial needs more than k sites. Uniqueness follows from the Vandermonde Jacobian on k distinct positive squared weights. The coefficients are real analytic in b on (−1,1) by finite positive matrix logarithm calculus on k sites. For infinite sequences pass to the limit termwise by B and convergence of power sums. The real function agrees with this expansion by 1995B applied to truncations (the omitted ℓ¹ mass tends to zero). This argument requires no trace on the infinite factor.

## EI1996D · PROVED · Triangular recovery from loss alone
Write p_j=p_j(w). For V insert c^(2j)p_j into Q_k and for F insert a^(2j)+c^(2j)p_j. Thus both curves at order 2k contain the same linear coefficient A_k(b)c^(2k) of p_k, with A_k the coefficient of the last variable in Q_k. In L that term cancels. At order 2k+2, expanding in the hidden weight, all surviving terms involve at least a². The coefficient of p_k is a² c^(2k) B_k(b), where B_k is the coefficient of p_k in ∂Q_{k+1}/∂p₁ (including the factor two for k=1). All other visible terms use only earlier powers.

At b=0 let κ_{2k} be the derivative of order 2k of log cosh at zero. It is nonzero by the tanh recursion in 1995C. The fair sign sum moment at order 2k equals κ_{2k}p_k plus lower power terms by exponentiating the cumulant series. By 1995D,

    A_k(0)=κ_{2k}/[2k(2k−1)],    B_k(0)=κ_{2k}/2.

The latter follows by choosing exactly two hidden factors in the order 2k+2 moment. Exclude the union over k≥1 of the real zeros of A_k and B_k. Each analytic nonzero function has isolated zeros in (−1,1), so the union is at most countable and excludes zero from its membership. No common open bias interval free of all these zeros is claimed. At remaining biases recursively solve for all p_k by Taylor coefficients. The finite measure Σ_i w_i² δ_{w_i²} has mass p₁. Its moments of orders j≥0 are p_{j+1}. Polynomial density on [0,1] gives uniqueness, and dividing each positive atom's mass by its location recovers multiplicity. Zero weights are invisible. This proves A.

## EI1996E · PROVED · Nonuniform inference of memory powers
Use the tails T,T' of 1994E with a single common first weight 1−ε and remaining weights εT or εT', 0<ε<1/4. Their distance h in ℓ¹ is ≤2ε. By 1995B the uniform difference of each V,F is at most h log 2 and of L at most 2h log 2 on the indicated interval. Yet at a fixed sufficiently small positive b the 1988 power envelopes for the two families differ by at least

    [C(T)−C(T')] b⁴ / (2 ln 2) > 0

for the visible experiment at λ=1/64, independently of ε. To see uniformity here, in 1988C contract the one exceptional site before starting the periodic blocks. The first-site gap bound uses only the upper ratio 2/3. Any normalization cost proportional to an inverse tail weight is finite for each ε and disappears in the dimension exponent. All subsequent block defects involve the normalized tail alone. In 1988D store the first spin intact and scale the tail squared residual by ε², with the transfer bounds using the original total weight as in 1994F. Thus after the dimension limit the same two tail bounds apply independently of ε. Take b small enough for their combined remainder to be below half the positive quartic difference. This proves failure of uniform stability even for the three curves together. The limiting one-spin profile is outside the positive infinite class, so this argument alone does not assert pointwise discontinuity there.

## EI1996F · PROVED · No uniform finite-shot tail classification
Even give an observer the full labeled states and allow adaptive choices of axis, sign and classical amplitude up to λ₀=1/64, with arbitrary quantum memory. The one-copy half distance is at most λ₀ c h/2 by the Jordan norm bound. After N fresh preparations the final half distance is at most Nλ₀ c ε by telescoping: at each step propagate the old difference by the same channel, then change the source on the same classical control distribution and conditional memory. The latter cost is bounded by the largest single-copy distance by tensoring the unchanged conditional memory. Final processing contracts distance. Thus fair success is at most (1+min(1,Nλ₀ c ε))/2. Taking ε arbitrarily small shows worst-case success at most 1/2 for every finite N, attained by guessing. This rules out uniform classification of the separated power regimes without tail restrictions. It does not rule out consistent estimation for each fixed profile or give a sharp sample rate with a tail floor.

## EI1996G · NUMERICAL · Controls
[Exact recurrence](checks/control.py) compares the two trace coefficients against direct coefficient extraction from fair moments. [Output](experiments/control.txt) covers finitely many orders only.
