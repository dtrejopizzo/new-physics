# A logarithmic local energy frontier
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LC](../phase-2367-local-car/LAW.md). Routes, research and context checked for soft fermions, graph density and endpoint polynomial bounds. Unlike route 2243-5 use frequency endpoint control for arbitrary local Kraus columns. Constants and same-line pair construction selected after design.

## LL2368A · CONDITIONAL · Scope
Use LC2367A,C exactly, s≥1 fixed, sharp sea, no Gaussian assumption. Scale time to (0,1) by unitary dilation, so angular frequencies scale by T. Write u=TE/ℏ and M(u) for supremal nonvacuum probability at cost at most u. Allow all local homogeneous Kraus columns or only even columns. Include all outcomes. Control bandwidth is unrestricted. For either class we show M(u) has order u log(1/u) as u decreases to zero. All implicit constants below are independent of carrier and u.

## LL2368B · PROVED · Analytic occupation amplitudes
For each sign and line the graded commutator column in LC2367C with internal smearing g defines a linear or antilinear map from L²(I) to the direct sum of field spaces of norm ≤2. Evaluate it on the restricted normalized plane wave exp(±ix(t−1/2))/√(2π) and stack the 2s outputs as F(x), x>0. Conjugate the input convention for antilinear maps as needed. Then the folded occupation density is ‖F(x)‖²: expand the LC band trace in a frequency basis, interchange the bounded map with integration on finite bands and apply vector Parseval. The midpoint phases do not change norms. Thus N=∫‖F‖² and u=∫x‖F‖². For integer k≥1 on [0,R], R=k/2, replace exponentials by degree k−1 Taylor polynomials. The resulting vector polynomial P satisfies
    sup ‖F−P‖ ≤ r = √(4s/π) (3/4)^k.
Indeed the real-argument integral remainder is at most (R/2)^k/k! and k!≥(k/exp(1))^k by integrating log.

## LL2368C · PROVED · Upper bound
For a degree <k vector polynomial on [0,R], squared sup norm is at most k²/R times squared integral norm. Expand in shifted orthonormal Legendre polynomials and use Cauchy–Schwarz with sum of squared pointwise bounds Σ(2j+1)/R=k²/R (the classical Legendre bound follows from the integral average of (cos θ+i sin θ cos φ)^j over φ in [0,π], by expanding the generating function). Thus
    sup ‖F‖² on [0,R] ≤ 4k² N/R + (4k²+2)r².
Split N at δ=1/(16k). Below δ charge δ times this supremum, above charge u/δ. Moving N/2 to the left gives
    q m ≤ N ≤ 32 k u + (4k²+2)r²/(8k)
with LC's q. Taking k=ceil(log(1/u)/log(16/9)) for 0<u<1 gives the asserted upper order, including countably many outcomes.

## LL2368D · PROVED · A soft local two-plane
Use Fourier kernel exp(−iωt). On one line let x=log(t/(1−t)), g=t(1−t) exp(−inx) and h=tg, zero outside, n a positive integer. Their fixed nonsingular full Gram matrix permits a fixed orthonormalization. Both are in H¹ after extension by zero (zero endpoint traces, bounded interior derivatives of order O(n)). Write P₊ for positive frequencies, D for multiplication by ω in frequency coordinates, and w=exp(−2πn)n⁵.

Here are details of the spectral identity used in [Paper 02 Appendix A](../../04-papers/02-optimal-capture-modes/main.tex). Under the unitary change multiplying by √(dt/dx), the positive projection compressed to the interval becomes half identity plus convolution with i csch(x/2)/(4π). Indeed regularizing the positive Fourier integral by exp(−εω) gives the half delta plus i/(2π) times principal value 1/(t−t′), and the Jacobian ratio gives the stated kernel (symmetric cutoffs have limiting ratio one). Its multiplier is λ(s)=1/(1+exp(−2πs)): expanding csch on the positive half-line and pairing opposite arguments gives the sine sum 2Σ_{j≥0} s/((j+1/2)²+s²)=π tanh(πs), by logarithmic differentiation of the Euler product for cosh. The calculation first holds on smooth interior tests and extends by boundedness.

The transformed Fourier image of 1 is B(v)=√(π/2) sech(πv) by beta integration. At v=s+n the images of g,h are respectively
    B(v) A(v),    B(v) A(v)(3/2−iv)/3,    A(v)=(1/4+v²)/2.
This follows by integrating t^(−1/2−iv)(1−t)^(−1/2+iv) times the indicated polynomial and using beta recurrence. Thus the positive Gram matrix for g,h/n divided by w tends to the Gram of 1 and −iy/3 in measure (π/2)y⁴ dy on (0,1). Indeed set v=ny. The weight λ(v−n)|B(v)|² exp(2πn) tends to 2π inside and zero outside, bounded by 2π exp(−2π dist(y,[0,1])). The polynomial factors after scaling have fixed polynomial majorants. Dominated convergence gives a strictly positive determinant. Consequently for any fixed orthonormalization f₁,f₂ of g,h,
    ‖P₊ f₁ ∧ P₊ f₂‖² ≍ n²w².
For energy, g′=(1−2t−in)exp(−inx) and h′=g+tg′. The transform of t^j exp(−inx) is B(v) times a degree j polynomial by the same recurrence. The preceding majorant gives squared positive norm O(exp(−2πn)n^(2j+1)). Hence ‖P₊g′‖²=O(w/n²), ‖P₊h′‖²=O(w). Together with the Gram limit this gives
    ‖D P₊ f‖ ≤ C ‖P₊ f‖/n
for every f in this plane, by using the scaled basis g,h/n. On the full plane ‖D f‖≤C n ‖f‖ by the derivative formulas.

## LL2368E · PROVED · Trace-preserving even construction
Set J=a*(f₁)a*(f₂). By CAR, L=J*J is the empty-pair projection. Use the two even local Kraus operators √p J and 1−cL where c=1−√(1−p), p=n⁻². Their squared moduli sum to identity. The jump vector JΩ is the pure particle wedge in D, of squared norm b≍n²w². Its dimensionless energy is at most C b/n by D applied to an orthonormal basis of the positive image plane. The no-jump excitation costs at most C c² n b: indeed LΩ=J*JΩ and commuting the dimensionless Hamiltonian through J* gives two products with one smearing replaced by D f_i, each bounded by C n. This commutator holds on finite-particle H¹ wedges by sector differentiation, including the negative-frequency hole sign. The norm of the Hamiltonian on JΩ is at most C√b/n by the same wedge estimate. Therefore ‖H LΩ‖ in scaled units is at most C n√b and ‖LΩ‖≤√b. Vacuum cross terms vanish.

Thus m≥p b≥c₀ w² and total dimensionless energy ≤C₀ w²/n for all sufficiently large n. For small u take the first such n with C₀ exp(−4πn)n⁹≤u. Successive ratios tend to exp(−4π)>0, so the selected budget is comparable to u and n≍log(1/u). This gives M(u)≥c₁ u log(1/u) even for one line and even operations. A two-level discarded controller suffices: the Kraus column extends to the unitary with rows (1−cJ*J,−√p J*) and (√p J,1−cJJ*) by partial isometry identities.

## LL2368F · NO-GO · Linear conjecture
E rules out any uniform finite linear coefficient at arbitrarily low energy, even with a pure qubit controller. DC's full-rank law is consistent because this dilation starts in a pure state. C rules out sharp square-root order. The two-sided result concerns excitation probability, not equality of PL defect, recoverable information or a hardware optimum. The lower sequence uses increasing drive derivatives.

## LL2368G · NUMERICAL · Example budget
[Checks](checks/control.py) verify one-line even m<3.57·10⁻⁶ at u=6·10⁻⁹ with fixed k=36 via C, sufficient for FI and PL under their other assumptions. No asymptotic constant is fitted. Priority open.
