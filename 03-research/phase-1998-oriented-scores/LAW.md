# Directional entropy misses the orientation cost of joint estimation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1996 B–D](../phase-1996-entropy-inversion/LAW.md), [1997 B,D,E](../phase-1997-safe-bias/LAW.md). The estimation calculation below is independent of the memory exponent arguments.

## OS1998A · PROVED · Directional data
On the countable product of spins with reference ω of common Z bias 0<b≤1/20 take real transverse columns u_i,v_i with summable norms. Put P(x)=x₁X+x₂Y and S(x)=Σ_i P_i(x_i). Use the local state family

    ω_θ = ω + ω({θ₁ S(u)+θ₂ S(v), ·})/2.

The sums converge in norm. For Σ_i |θ₁u_i+θ₂v_i|<√(1−b²) these are faithful states by the single-site sandwich in 1994B and summation. The symmetric logarithmic derivatives at zero are S(u),S(v). Their real Gram is Σ G_i where G_i=[u_i,v_i]^T[u_i,v_i]. Their imaginary inner product is b Σ det[u_i,v_i] by the Pauli product rule and independence. Thus the latter equals the expected commutator divided by 2i.

Data are the germs D(ω_{λd}||ω) for all real directions d. For each direction local Z rotations align the summands with X and preserve ω, extending normally by the reference GNS isometry. Thus only the multiset of lengths √(d^T G_i d) enters. This holds also after the fixed preprocessing of 1997D since both transverse axes scale alike. In particular independent reflections preserve every such curve, even without preprocessing. The aligning rotations may depend on d.

## OS1998B · PROVED · Exact quotient
At safe bias or after the fixed preprocessing, the directional data determine precisely the multiset of nonzero G_i. Indeed 1996B–D and 1997B recover all length power sums at each d, undoing known attenuation. Unit total length is unnecessary: rescale by a common sufficiently large constant when comparing two families, or use the Taylor coefficients directly and the finite moment measure on a bounded interval. Zero directional lengths are invisible.

For two proposed multisets take d=(1,t). Exclude the real roots of each nonzero quadratic from either list and of each difference between distinct quadratics in their union. There are only countably many excluded values. At any remaining t equality of projected multisets forces equality with multiplicities of the quadratics, hence of their matrices. Conversely equal matrices give equal data by A. This is a uniqueness proof, with no finite precision reconstruction algorithm. At a given site equal Gram matrices are equivalent under an orthogonal map by extending the isometry on the column span. A reflection of a rank-two pair reverses its determinant.

## OS1998C · PROVED · Joint cost and its statistical meaning
Suppose the real score Gram is hI with h>0 (whiten first if invertible and evaluate identity weight in those coordinates). Write e=S(u)/√h, f=S(v)/√h. On centered bounded self-adjoint operators put (U,V)=Re ω(UV), ||U||²=(U,U) in this section. Define the identity-weight Holevo functional H as the infimum of

    ||U||²+||V||²+2|Im ω(UV)|

over (U,e)=(V,f)=1/√h and (U,f)=(V,e)=0. This bounds below the summed variances at zero of any locally unbiased joint estimator with bounded real outputs. Indeed integration against its POVM is unital completely positive from a commutative algebra. Its two first moments obey the constraints by differentiation. The real second moment matrix minus their complex Gram is positive by compression of the multiplication operators in a dilation (equivalently matrix Schwarz). Its diagonal sum therefore dominates twice the absolute imaginary off-diagonal by the two by two determinant inequality. This proves the claim without a global trace. No attainability is assumed.

## OS1998D · PROVED · Exact variational solution
Let J act on each transverse column by J(x,y)=(y,−x), extended to the corresponding sums. Put r=(e,Jf)=Σ det[u_i,v_i]/h, |r|≤1. For any bounded self-adjoint W and transverse sum F,

    Im ω(WF)=b(W,JF).

For a single site slice W over all other sites in the product reference and expand the resulting Hermitian matrix in the Pauli basis. Only its transverse components contribute, giving the identity. Sum by norm convergence. J is skew and orthogonal on the real transverse space.

Replace the absolute term in C by 2t Im ω(UV) for −1≤t≤1. The resulting quadratic is positive semidefinite on all pairs by Cauchy–Schwarz. For z=bt its constrained minimum is attained at

    U_t=(e−z Jf)/(√h(1−zr)),    V_t=(f+z Je)/(√h(1−zr)).

The four constraints follow by skewness. The half-gradients against arbitrary bounded centered variations are represented by U_t+z JV_t and V_t−z JU_t, equal respectively to e and f times (1−z²)/(√h(1−zr)). They annihilate all feasible variations, proving global minimality by positivity. Pairing these gradients with the minimizer gives the minimum
    m(t)=2(1−z²)/(h(1−zr)).
At a maximizer t* on the closed interval the derivative m'(t*)=2 Im ω(U_t* V_t*) by stationarity along the feasible curve. It vanishes in the interior, is nonnegative at the right endpoint and nonpositive at the left. Hence the chosen linear term equals the absolute term there, proving the exact saddle formula

    H = max_{|z|≤b} 2(1−z²)/(h(1−zr)).

One may take z equal to r/(1+√(1−r²)) clipped to [−b,b], by differentiating (numerator r−2z+rz²). In particular H=2/h exactly for r=0 and H=2(1+b)/h exactly for |r|=1 since for nonzero z the best sign agrees with r and the value strictly increases with |r| at fixed such sign. For N independent copies the score sums have h replaced by Nh and identical r, giving H/N for the variational bound, including collective bounded-output estimators.

## OS1998E · NO-GO · Infinite example
For every j≥1 use two sites of equal weight 2^(−j−1). Set u_i=(w_i,0), v_i=(0,s_i w_i). In one family all s_i=1. In the other choose opposite signs within each pair. Both have sum of weights one, h=1/6 and identical G_i=w_i² I at every site. Every raw and processed directional curve coincides. Nevertheless r=1 versus 0 gives H=12(1+b) versus 12. This refutes determination of the joint functional by even the entire directional entropy surface. The gap concerns lower bounds, not an observed difference in attainable risk. For b=0 it vanishes.

## OS1998F · PROVED · Restoring the missing data
If a second preparation can replace v_i by Jv_i while holding u_i fixed, the cross entry of its total real Gram equals hr. This single additional scalar suffices for D. It follows from the mixed quadratic entropy coefficient by polarization using 1997C and the common known bias. A global rotation of both columns would leave the Gram unchanged and cannot implement this control.

For full local identification permit v_i ↦ cos α v_i + sin α Jv_i. After B the possible oriented quadruples (|u_i|²,|v_i|²,u_i·v_i,det[u_i,v_i]) have at most two choices per distinct matrix since the squared determinant equals det G_i. For any two distinct candidates with the same diagonal entries, their rotated cross entries differ except at finitely many angles modulo 2π. Avoid the countable union of these collisions. The extra directional surface at such an angle identifies all candidates with multiplicity by B. Equal oriented data specify local rotations up to permutation, including rank-one pairs since an isometry on a line can be extended with positive determinant. This additional preparation is a resource assumption, not a channel inferred from the original data.

## OS1998G · NUMERICAL · Controls
[Exact rational controls](checks/control.py) check the saddle identity and finite paired prefixes. [Output](experiments/control.txt) does not verify physical attainability.
