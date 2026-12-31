# CLOSED · One transpose channel for all quadratic questions

## Record check

[824](../phase-824-bayes-restriction/FINAL-MEMO.md) defines the shared penalty J and separate restriction cost L. [826](../phase-826-expectation-transfer/FINAL-MEMO.md) assumes an expectation. [1074](../phase-1074-qubit-resolvent/FINAL-MEMO.md) and [1077](../phase-1077-modular-orbit-loss/FINAL-MEMO.md) provide graph defects and bounded scores. Here we need modular conjugation rather than real time. [Search](bibliography/) incomplete. The transpose construction itself is standard. [Checks](checks/) cover scalar controls only.

## SMT1 · PROVED · Conjugation on bounded scores

Use QMR1 notation A,D,V, R,T,U at ratio s. Write J_M,J_N for modular conjugations and ε=sup_s d(s). For any restricted optimal quadratic score vector ξ=XΩ for a label in [−1,1],

    ||J_M V ξ − V J_N ξ|| ≤ K ε,   K=3√3 (1+√2)/(2−√2).

Indeed self-adjointness turns the left side into ||A^(1/2)Vξ−VD^(1/2)ξ||. Write a=√A, b=√D. On the restricted band E for D in [s,2s) put Y=(aV−Vb)E. It is bounded by the form identity in QMR1. Put H=RU−UT so ||H||=d(s)/2. Then

    Y = − Σ_{k≥0} (a²+s)^(1/2) (a+√s)^(-1−k)
                       H (s+b²)^(3/2) (√s−b)^k E / s.

To verify, first project on the left to a bounded spectral window of a. There H=(s+a²)^(1/2)(RV−VT)(s+b²)^(-1/2) on E. Clearing resolvents gives aY+Yb=−(s+a²)^(1/2) H (s+b²)^(3/2)/s with the same projections. Solve by moving Y(b−√s) to the right and iterating the inverse of a+√s on the left. The norm ratio is at most √2−1. The leading left factor has norm ≤1 before the additional inverse powers, uniformly in the window. Remove the window by strong convergence and the geometric bound. Thus

    ||Y|| ≤ 3√3 √s ε / (2(2−√2)).

For s=2^j use MOL4's ξ=2(1+D)^(-1)η with ||η||≤1. The sum of √s ||E_j ξ|| over j<0 is at most 2 by Cauchy–Schwarz, and over j≥0 at most 2√2 by the same argument using 1/s. This yields the safe constant

    K = 3√3 (1+√2)/(2−√2).

Band truncations converge in the graph norm by the form identity. No analytic continuation of a real-time estimate is assumed.

## SMT2 · PROVED · Transfer of a whole record

For any unital inclusion with faithful normal mean, including type III, let r be the number of targets. Then

    √J(N) ≤ √J(M) + √L + K ε √r.

In fact one fixed map works before minimization. Let W=J_M V J_N, a complex isometry, and E(X)=W* X W. For y' in the restricted commutant write y'=J_N y J_N with y in N. Then W y'=(J_M y J_M)W, so compression of M commutes with every y'. Thus E maps into N, is normal unital completely positive and preserves the mean since WΩ_N=Ω_M. No bimodule property is needed.

For an ambient cube POVM F and target i put a_i=S_i(N)Ω_N, A_i=S_i(M)Ω_M. The restricted excess of E F equals the sum over i of the integrated squared seminorms

    ∫ ⟨x_i Ω_M − W a_i, F(dx)(x_i Ω_M − W a_i)⟩.

Indeed expansion gives the second moment, the score cross term by the restricted normal equation, and ||a_i||². Replacing W a_i by A_i gives the full excess by the same argument. Triangle inequality in this direct sum of positive forms (first on simple functions, then by uniform approximation) bounds the square root difference by the Euclidean sum norm of A_i−W a_i. The pieces A_i−V a_i cost √L, and the pieces V a_i−W a_i cost at most K ε √r by SMT1 and antiunitarity. Minimize over F. Equivalently the modular term for mean squared risk per coordinate is independent of target count. At ε=0 this recovers EXT1 with K there equal to one. The map transfers a classical output POVM and need not implement a passive electronic receiver.

## SMT3 · PROVED · Separate loss alone cannot pay for sharing

Use two qubit blocks indexed by h=±1, common matrices accessible, prior mean blocks W_h=(I+h z X)/4 with Pauli X,Z and 0<z≤1/2. Take c=1/4 and labels u,v=±1 with subnormalized densities in each block

    (W_h + c u {W_h,X}/2 + c v {W_h,Z}/2)/4.

Positivity follows from 1−cz ≥ √((z+c)²+c²), strict even at z=1/2. They sum to the mean. Both full and restricted scores are cX,cZ by the Jordan equations, hence L=0. Restricted mean is tracial and every POVM has posterior estimates c(n_x,n_z) for Bloch effect vector n of length at most one, so maximum explained square is c², attained by measuring Z. Thus J(N)=c². In M reading h and Z gives posterior means c h z and c times the Z sign. Hence J(M)≤c²(1−z²), strictly smaller.

In the X eigenbasis each reference transition and matrix entry has two scalar polarizers as in MOL3. Their log ratio arguments differ by at most 2 log((1+z)/(1−z))≤8z. Half-Lipschitz dependence and use of the first block output as common approximation give ε≤4z. Thus an extra term is necessary even for arbitrarily small defect. This does not settle the sharp exponent of the excess gap.

## Next decision

Determine the sharp worst-case rate of J(N)−J(M) at L=0. This concerns genuinely incompatible targets. The commuting zero-loss case is already exact. Priority and implementation remain OPEN.
