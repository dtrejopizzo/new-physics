# CLOSED · Full joint readout of a two-path Ramsey memory
## Record check
[Screen](bibliography/). Reopen [1663 A](../phase-1663-ramsey-memory/FINAL-MEMO.md) by allowing the entire classical history to select the terminal qubit POVM. Triple-specific flag correction and polynomial test selected during analysis. Priority OPEN.

## JR1664A · PROVED · Conditional moment constraint
Take independent half-power ideal Bell outputs at the center as in 1663. Prepare the equal path superposition and on each of k arrivals apply the same controlled exp(±iθ Lx), then record charge and the spectral outcome of Ly. Resolve the two charge flags. No feedback inside the block until the final arbitrary conditional qubit measurement. All angles are allowed. Let H=.6 be either directional score energy. For one arrival at y=0 the outcome law is independent of x and identical on both paths. Its normalized path coherence (twice the off-diagonal entry) is a+i b x. Here is the explicit table, grouping the two equally likely signs together. Entries are 16 times the mass, then that weight times a and b. Put α=.6θ, c=cos(2θ), s=sin(2θ), z=sin²α.

    flag       4        4c          4s
    |Ly|=.6    10−8z    9−10z+c     3sin(2α)+s
    |Ly|=1 P   2+8z     1−10z+c     3sin(2α)+s

Indeed in the Pauli block the I,X plane has weights (9,1)/16 and generator .6 times exchange. The Y,Z plane has weights (1,1)/16 and imaginary Pauli generator of unit magnitude. The X derivative is the half anticommutator with the generator. For U=exp(iθ Lx) the path diagonal uses UρU* and the coherence uses UρU. In the first plane their central diagonals times 16 are (9−8z,1+8z) and (9−10z,1−10z), with coherence derivative 3i sin(2α) on both. The second plane gives (1,1), (c,c) and i s. The derivative of the path diagonals has zero diagonal. Ly eigenvectors combine I with Y or X with Z in equal weights, with no interplane input terms at y=0. Flags follow by Pauli rotation.

Write A=E a², B=E b², C=E ab, d=1−A. Endpoint positivity gives B≤d. Also C²≤AB. Crucially,
    B+C²/d ≤ H
when d>0. Purify the output at the center with tangent Lx acting on the state vector (twice the local derivative, valid by the symmetric score equation). Carry both vectors through the controlled interaction and a coherent copy of the classical record. Call them ψ and w, with squared norms 1 and H. In the real Hilbert metric w is orthogonal to iZ_path ψ since the interaction preserves the path populations and the incoming path is balanced. In each orthogonal outcome sector j the vector −Y_path ψ_j has norm squared p_j, pairing p_j b_j with w and pairing ±p_j a_j with iZ_path ψ, with a common sign. These are precisely the derivatives and Pauli products for the table. Project w and iZ_path ψ onto the span of those vectors. Their residual squared norms are H−B and d, and the residual pairing has magnitude |C|. Cauchy proves the claim. For d=0 there is no X information.

## JR1664B · PROVED · Any terminal decoding
The classical record at the center is iid. Conditional coherence is the product of the single-step factors, so its X derivative is purely imaginary and orthogonal to the central Bloch vector. Its squared magnitude bounds any terminal X information as in 1663 A. Expanding the derivative square gives the following per-use bound for k≥2:
    F_x ≤ B A^(k−1)+(k−1) C² A^(k−2).
Y information is at most H by input score contraction. These are separate upper bounds on the same joint record, not sums of marginal records.

For k≥7 use C²≤min(AB,d(H−B))≤HAd and B≤d. Maximizing d(1−d)^(k−1) gives F_x≤(H+(1−H)/k)(1−1/k)^(k−1). Both factors decrease (differentiate the log of the second and use log(1−1/k)<−1/k). For 4≤k≤6 split at kd=1. Up to B=Hd the bound using AB increases in B. Beyond that point the bound using d(H−B) has slope A^(k−2)(1−kd). Thus for kd≥1 use B=Hd, giving at most H(1−1/k)^(k−1). For u=kd≤1 substitute B=d in the second expression to get
    (1−u/k)^(k−2) u [H+(1−H−u)/k].
The [check](checks/local.py) bounds the increasing factor at right endpoints and the other two at left endpoints on 2000 rational intervals. All these total traces are below .861.

## JR1664C · PROVED · Short blocks
For triples sharpen the Y bound. Given charge and magnitude, flipping the local sign is conjugation by the π spin rotation around X, leaving the interaction invariant and negating the y derivative. Thus the classical Y scores and conditional qubit tangents are odd in the corresponding sign. At zero the signs are independent fair coins and the central conditional state does not depend on them. The conditional qubit directional information upper is the symmetric score quadratic form on the sum of conditional tangents. Averaging kills its cross terms. Explicitly at central Bloch vector (a,0,0) this form is v_x²/(1−a²)+v_y²+v_z² by solving the symmetric score equation, with radial derivative zero and term omitted at pure states. The contribution of one slot with all others central undergoes dephasing by the product of their a values. This cannot increase the form by the formula. Thus classical plus conditional contributions from Pauli slots are bounded by their single-use input energy by effect Cauchy (the conditional symmetric score can itself be measured for that one direction).

On flags the local classical Y score is ±c and the conditional coherence is (c±y)/(1±cy), with balanced populations. The radial derivative is ±(1−c²). If the remaining product is m, the conditional energy is at most m²(1−c²), since 1−m²c²≥1−c². Thus F_y≤H−(1−A²)s²/4 for triples, including the flag probability. The classical and conditional energies add by centering the conditional score.

Set x₀=cos(2θ/5). The table uses cos(2θ)=T₅(x₀), cos(2α)=T₃(x₀), and the sines are sin(2θ/5) times U₄ and U₂. With p,q the two Pauli weights in the table, D=16pq>0. Code variables A,B,C are the polynomial numerators of the moments after factoring out respectively 1, 1−x₀² and sin(2θ/5), with denominator D. The code proves
    .23 − [BA²+2C²A−(1−A²)s²/4] > 0
in moment notation by multiplying by 100D³ and checking the resulting polynomial throughout [−1,1]. For power coefficients c_i on a rescaled unit interval, the Bernstein coefficient of index j times binom(n,j) is Σ_{i≤j} c_i binom(n−i,j−i) by binomial expansion. Positive coefficients suffice by nonnegativity and partition of unity. [Replay](experiments/local.txt) verifies 12 leaves. Triple trace is below .83.

For one and two uses apply 1660 and 1662 directly. Hence no such repeated binary receiver crosses J=1324273973/1536000000 at any length, even with full joint decoding. Classical adaptation between reset blocks preserves this ceiling by conditional score additivity. The [1663 qutrit](../phase-1663-ramsey-memory/FINAL-MEMO.md) does cross it. This comparison does not give the exact pair optimum or rule out noncommuting controls, intermediate feedback, varying angles or other local measurements on a reusable qubit. Next test path mixing. All gates OPEN.
