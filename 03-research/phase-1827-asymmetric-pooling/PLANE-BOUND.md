# A uniform separation over two-dimensional partner subspaces

> **2026-12-30 correction** [ED–EG](DISK-RISK.md). Multiply scaled traces by 2/3 to obtain Fisher information. EA reports scaled trace. Its relative trace divides physical information by (p/q) times the stated normalizer. EB is a ratio. Historical replay outputs retain their original units.

## Record check
[Design](DESIGN.md), [screen](bibliography/), [DY–DZ](PLANE-READOUT.md), [DX](TWO-OUTPUTS.md). Reopen DZ by controlling the exterior minors through the positive spectral space of a directional response. The slope envelope and interval count were selected after exploration. [Rational replay](checks/plane_bound.py), [output](experiments/plane_bound.txt). Priority OPEN.

## AP1827EA · PROVED · Arbitrary conditional planes, designated flags
Use original A and B of DO, n=16, p=2/5, q=3/5 and flags at 0,8 paired in B. Given the two bits, select any retained two-dimensional partner subspace and grant any POVM on its Fock space. At disk center the Fisher trace per block satisfies

    sup A ≤ 1813/2000 < 118861214/129833825 ≤ sup B.

Randomized settings are allowed. This restores a separation for these fixed flags after the failure of the opposite-port cap. The result bounds the optima without identifying them. Free flag locations and adaptive changes of partner plane after one partner count are outside the comparison.

### Conditional reduction
By DY it suffices to bound every orthonormal output basis r,s. Use the normalized projected vectors V_j,G_j from DZ at j=0,8. They are mutually orthogonal. Put L=35/64. Let w_j=F_j−p, α=√L max |w_j|, and k=min |w_j|/max |w_j|. The two marginal slope vectors, divided by pα/q, are x_r,x_s. By DO the scalar projection of x_f onto a unit disk direction is the expectation in f of a Hermitian T. On each V_j,G_j pair it has zero diagonal and off-diagonal of modulus |w_j|/max |w_j|, with common directional phase and respective weight signs. It vanishes elsewhere. Thus its nonzero eigenvalues are 1,k,−k,−1 and |T| is independent of direction.

Write C=||x_r+x_s||/2 and S=(||x_r||²+||x_s||²)/2. The four outcome gradients in DW, in the same units, are p(x_r+x_s), qx_r−px_s, qx_s−px_r and −q(x_r+x_s). Substitution of the four center probabilities gives conditional Fisher trace divided by 2α²/q² equal to

    b(d) S + [a(d)−b(d)] C²,
    b(d)=1/(1+2d/3),
    a(d)=2pq [1/(1−d)+1/(1−4d/9)+b(d)/12].

Here d is the summed squared local minor of DW. We have S≤1. On the interval below, b decreases and a increases since the first derivative term in the bracket is at least one and the negative contribution at most 1/18. Both start at one.

### Exterior bound
Let W map a retained two-vector to its coefficients on the local v_j∧g_j words, so d=||W(r∧s)||². Its squared operator norm is at most D=5/8. Indeed WW* is the entrywise product of the two retention projections K_v,K_g by the wedge determinant. It is bounded by K_v entrywise-multiplied with I since the difference is a compression of K_v tensor (I−K_g) to the diagonal coordinates. The resulting diagonal is D I.

Take the direction of x_r+x_s (arbitrary if zero). Let P be the output plane projection, E the positive spectral projection of T and e a unit wedge of its range. By DZ the two positive vectors are balanced V,G superpositions with a common phase for equal bits and opposite phases for mixed bits. Hence ||We|| is zero for equal bits and squared norm 1/1120 for mixed bits. In the latter case the DZ signed Fourier convolution becomes a sum instead of a difference. Both are checked exactly.

Set ℓ=Tr P(I−E). The squared wedge overlap |⟨e,r∧s⟩|² is the product of the two eigenvalues of EPE on E, hence at least 1−ℓ. Splitting the wedge along e gives

    √d ≤ ||We|| + √(Dℓ),       2C=Tr PT ≤ 1+k−kℓ.

The second inequality drops negative eigenvalues and prices every missing positive direction at least k. For equal bits this yields C≤1−d/(2D). For mixed bits k=2/3 and

    C ≤ U(d)=5/6−max(0,√d−3/100)²/(3D).

### Simultaneous use of both slopes
For mixed bits let t be the P weight on the eigenvector of T with eigenvalue −1. Each ||x_f||≤⟨f,|T|f⟩≤1 by choosing its own direction. Since |T| is common, 2S≤Tr P|T|≤2k+(1−k)(1+t). Also 2C≤2k+(1−k)−(1+k)t by bounding the remaining eigenvalues by k apart from the top pair. Eliminating t gives S≤1−C/5.

For equal bits the relative trace is bounded by b+(a−b)(1−d/(2D))². For mixed bits use convexity in C of b(1−C/5)+(a−b)C², checking only zero and U(d). Zero gives at most one. On 1024 closed intervals covering [0,D], the replay bounds b at the left endpoint, a−b at the right, and each C cap at the left. For the mixed endpoint the rounded-up cap can be used by convexity on the enlarged interval. It obtains relative upper bounds 1.09 and 1 respectively. Thus averaging all bit paths gives at most

    L [4p²·1.09 + 4pq] = 1813/2000.

DX supplies the strict lower comparison for B with the same resource count. The argument does not promote an upper certificate to an attainable value.

## AP1827EB · NO-GO · The equal-bit factor one fails
In DZ take the two balanced output modes with relative phases differing by π/3 between sites instead of equal. Their orthogonality is unchanged. Both normalized slopes have length one, with C²=3/4. The local determinant vector is linear in the two phase factors and vanishes when they agree. Its squared norm is therefore sin²(π/6) times the opposite-phase value, giving d=1/4480. On equal bits the relative trace is (3a+b)/4>1 exactly. Thus even simultaneous saturation of both marginal response norms does not fix their joint information. The effect is small and does not saturate EA.
