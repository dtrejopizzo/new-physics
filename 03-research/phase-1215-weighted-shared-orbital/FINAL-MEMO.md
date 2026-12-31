# CLOSED · Weighted singleton contraction

## Record check

[Design](DESIGN.md), [screen](bibliography/), [unweighted law](../phase-1214-shared-minor-bound/FINAL-MEMO.md), [matched reduction](../phase-1212-matched-slater-reduction/FINAL-MEMO.md). Same ideal uniform phase score H with all outcomes and an arbitrary blind network. We bound a complementary pair at a common frame. The estimates survive mixtures of covered pairs and independent randomization among covered settings. No component label is released.

## WS1215A · PROVED · Arbitrary second-orbital splitting

For the entire SM1214B family, including arbitrary extra vacuum ports,

    H ≤ 5/16 < 1/3.

Keep its notation. For each left pair y take A,U as columns of two complex numbers and v scalar. Write E=transpose(D), because Σ_y A A* = Σ_y U U* = E and the right synthesis on conjugated coefficients has squared norm A*(I−E)A. Let Z=diag(1,−1). For any positive definite weight W with I−E ≤ kW, the left-pair sector absolute cross sum satisfies

    S_L ≤ (1/4) √{ Tr(WE) [ k + Tr(W⁻¹ Z E Z) ] }.

Indeed after the right singleton contraction the squared norm inside the factor 1/4 is |v|² A*(I−E)A + |A* Z U|² by orthogonality. Bound this by (A*WA)(k|v|²+U* Z W⁻¹ Z U), then sum using Cauchy–Schwarz and Σ|v|²=1. The right-pair sector obeys the same bound with E replaced by I−E, since reversing the branch signs leaves the norm unchanged. H=(S_L+S_R)/2.

Write l≤h for the eigenvalues of E and Δ=h−l. Choose W with eigenvalues 1,t on the l,h directions, respectively, where 0<t≤1 and t≥1−Δ. Then k=1−l works since (1−l)(1−Δ)≥1−h. Moreover

    Tr(W⁻¹ Z E Z) ≤ l+h/t

by writing W⁻¹ as identity plus (1/t−1) times a line projector and applying the Rayleigh bound. Thus 4S_L≤√[(l+th)(1+h/t)]. For 4S_R replace (l,h) by (1−h,1−l) with the same t. By two-term Cauchy–Schwarz the average of these two square roots is at most the value at the averaged eigenvalues l₀=(1−Δ)/2, h₀=(1+Δ)/2. Hence

    4H ≤ √[(l₀+t h₀)(1+h₀/t)].

For Δ<1 set t=1−Δ. The product becomes (2+Δ)(3−Δ)/4 = 25/16−(Δ−1/2)²/4. For Δ=1 take t down to zero, giving product 1. These estimates prove the claim without dividing by a possibly vanishing eigenvalue. The worst upper bound occurs at intermediate spread. No assertion of attainment is made.

## WS1215B · PROVED · First orbitals need not be shared

Consider more generally the two determinants (a_i+c_i)∧(b_i+d_i), i=1,2. On the left the a family is orthogonal to the b family and on the right the c family is orthogonal to the d family. Let the Grams of a,c be F,I−F with F_ii=x_i. Take the b,d Grams diagonal with entries u_i,1−u_i. All columns are orthogonal to the signal on their respective sides. This defines four orthonormal incident orbitals after embedding. Neither a nor c needs to be collinear. Put

    L(x,F) = [x₁+x₂+√((x₁+x₂)²−4|F₁₂|²)]/2.

For any positive weights w_i with 1−u_i≤k w_i the shared-frame bound becomes

    2 S_L ≤ √{ (Σ w_i x_i u_i) [ k L(x,F) + Σ (1−x_i)u_i/w_i ] }.

Here A_i=a_i∧b_i, v_i=s∧a_i and U_i=s∧b_i evaluated on the left pair. The singleton vector before the mixture factor 1/2 is Σ conjugate(A_i)(v_i d_i−U_i c_i). Its d part has squared norm at most (Σ w_i|A_i|²) k max_i |v_i|² by diagonality. Its c part has squared norm at most (Σ w_i|A_i|²) Σ (1−x_i)|U_i|²/w_i by vector Cauchy–Schwarz. The two parts are orthogonal. Sum as before. To see Σ_y max_i |v_i(y)|²≤L, use max(a,b)=(a+b+|a−b|)/2. The diagonal absolute sum of v₁v₁*−v₂v₂* is bounded by its trace norm by expanding in eigenvectors. The two possible nonzero eigenvalues have sum x₁−x₂ and product |F₁₂|²−x₁x₂, giving the stated radical for the norm. The right formula replaces x,u,F by 1−x,1−u,I−F.

In particular set x_i=1/2 and δ=√(1−4|F₁₂|²). Sort u as l,h and choose the same weights 1,t as in A. Then

    4 S_L ≤ √[(l+th)(1+h/t+(1−l)δ)].

The same averaging works since the factors are affine. At the averaged eigenvalues the extra term is at most δ times the old second factor because 1−l₀≤1. Thus H≤(5/16)√(1+δ). For δ≤1/8 this is strictly below 1/3 since 225/2048<1/9. This includes distinct first-orbital directions on both sides. For an unequal first split example take x₁=3/5, x₂=2/5, |F₁₂|=√6/5, and u₁=u₂=1/2. With unit weights, k=1/2 and L=3/5 on both sides, H≤√(2/5)/2<1/3.

## Limits and controls

These are sufficient criteria at the physical frame, not allowed changes of the hidden branch labels. The weights act only in inequalities. The first proof permits arbitrary complex D; the second requires the indicated block orthogonality and diagonal second Gram. For F=I/2 and u_i=1/2 the second bound with unit weights gives only 1/(2√2), so this argument alone does not establish a universal gap at one third. General eight-port frames can have nonzero cross terms between the two orbital families. Controlling them and finite calibration remains OPEN.
