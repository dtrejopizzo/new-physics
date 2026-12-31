# CLOSED · A continuous obstruction from the orientation of a correlation tensor
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1478-4. Post-design extension to separable output effects and a larger interval. Keep the 1478 disk. On the one-per-pair logical block, with Pauli products and θ=(θ₁,θ₂), its unnormalized state at the worst bath is

    [C I + Cκ ZZ + H θ₁(XX−YY) − H θ₂(XY+YX)]/2,

where C=199/1250, κ=25/199, H=1/25. Allow arbitrary within-pair orbital unitaries before one controlled sign and arbitrary separable logical POVMs after it. Refine effects into positive multiples of pure product projectors. Other blocks are blind and may be flagged. This permits classical adaptation but excludes general orbital mixing between pairs. Symmetric noise has sign moments x=y=z=s with 0≤s≤1. Work with known law, independent across shots.

## CL1479A · PROVED · A product effect after propagation
For a unit-trace output product projector, pull back through noise, gate and rotations. Let T_ij be its expectation of Pauli product i,j in the resulting unit-trace effect. Before the local input rotations choose transverse frames with both output Bloch vectors in XZ planes. This is possible since local Z rotations commute with the channel. Write their transverse lengths u,v in [0,1] and longitudinal components p,q. Pauli conjugation by controlled sign gives

    T = [ 0   0   su ]
        [ 0  suv   0 ]
        [ sv  0   pq ].

Indeed XZ pulls to XI, ZX to IX, YY to XX and ZZ is fixed. All transverse terms are damped by s. Input rotations act by proper orthogonal matrices on both sides, preserving determinant and singular values.

For 0<s<1 the ordered singular values are a,b,c with b=suv, ac=s²uv and a−c=|pq|. To verify order first call the two corner-block singular values a≥c. Testing the two coordinate axes and the transpose gives a≥s max(u,v), and a≤1 because every product Pauli direction has expectation bounded by one. If a≥s then c≤b≤a. To see a≥s, evaluate the corner Gram characteristic polynomial at s²: it is s²(s²−1)p²q²≤0. This includes zero transverse lengths. Thus b=ac/s and

    a−c=√((1−u²)(1−v²)) ≤ 1−uv = 1−ac/s².

In particular c≤s, since c≤b≤s. The determinant is nonpositive.

## CL1479B · PROVED · Pointwise bound for every orientation
After arbitrary input rotations set d=T_zz and G²=(T_xx−T_yy)²+(T_xy+T_yx)². Then G≤a+b and G−d≤a+b−c. Indeed G maximizes the transverse pairing with a two-dimensional reflection. The first bound follows by writing that reflection as two orthogonal rank-one terms: in singular coordinates their diagonal absolute sums are at most two by Cauchy-Schwarz, each entry at most one. Appending −1 on the longitudinal axis gives a proper rotation. For negative determinant the corresponding orthogonal matrix in singular coordinates has determinant −1, hence trace at most one by its eigenvalues. Its weighted trace is at most (a−c)+(b−c)+c. For zero determinant the same bound follows from c=0.

Let s₀ be the positive root of (1+s)(1+κs)=4s², strictly between .673667 and .673668. At s=s₀ we claim

    G² ≤ (1+d)(1+κd).

For d≤0 the positive two-by-two corner on words 00 and 11 gives G≤1+d: their diagonal sum is (1+d)/2 and G is four times the off-diagonal modulus. For d≥0 it suffices to show a+b≤√((1+c)(1+κc)). Indeed the square root function of d on the right is increasing, with derivative ≤(1+κ)/2<1 by concavity. Above c use G≤a+b, below c use G≤a+b−c+d.

By A, a+b≤(1+c)(1+c/s)/(1+c/s²). The required polynomial inequality is

    (1+κc)(1+c/s²)² − (1+c)(1+c/s)² ≥ 0.

After dividing by c the quadratic has constant κ+2/s²−1−2/s>0 and leading coefficient κ/s⁴−1/s²<0 by the [rational enclosure](experiments/local.txt). Its value at c=s is (1+s)[(1+s)(1+κs)−4s²]/s³=0. Concavity proves the result throughout, including c=0 by continuity. At s=0 only a rank-one tensor remains, with a≤1 and b=c=0, so the same argument applies. Intermediate channels mix the endpoint channels, and G²/(1+κd) is convex in the tensor by quadratic over linear. The inequality thus holds for every 0≤s≤s₀. Above s₀ this particular pointwise bound fails for the transverse product effect with diagonal entries s,−s,s after proper rotations. This does not imply an attainable information threshold.

## CL1479C · PROVED · Exact leading risk
A refined effect of weight w contributes w·H²G²/[2C(1+κd)] to the central Fisher trace. Completeness gives Σw=4 and Σwd=0 since the channel preserves identity. Thus the trace is at most 2H²/C=4/199. At radius ρ every denominator is at least 1−ρ times its central value by positivity on the full disk. Conditional information adds under adaptation. Apply the integration-by-parts argument of 1478 B on a shrinking square of half-width n^(−1/4): prior trace is O(√n) and the radius vanishes, giving liminf n times worst squared error at least 199.

For equality rotate the selected transverse correlation XX or −XY to ZZ before the gate. Counting Z on both rails is unchanged by gate and noise. Report the product of signs along the chosen uniform axis divided by H, zero outside the logical block. Its mean is θ since the selected correlation is 2H times the coordinate. Its second moment is at most 2C/H²=199 at every bath. Thus the minimax leading constant is exactly 199.

## CL1479D · PROVED · Equal distance, unequal optimized performance
The symmetric s=2/3 law has largest probability 3/4, so passive distance 1/4 by 1477 A. The same distance holds for (.75,.25,0,0), which admits leading constant at most 17531/105 by 1477 D within the local class. Thus optimizing continuous local rotations does not make distance determine recoverable information. This is an asymptotic comparison. It does not restore the original finite reversal refuted in 1478. Next test arbitrary passive four-orbital output mixing, which can induce nonseparable logical effects with weight on blind sectors.
