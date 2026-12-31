# CLOSED · The price of a visible routing choice

## Record check

[907](../phase-907-burst-phase-broadcast/FINAL-MEMO.md) BPBR1–3 give the private-switch value. Here the outage sees the encoder setting before choosing which endpoint survives, but has no information about the independent Haar phase or quantum outcomes. Use exactly the same conditional M-split isometries and synchronized K-level receiver. [Search](bibliography/), [check](checks/public.py), [receipt](experiments/public.txt).

## VPR1 · PROVED · A strict fourth-order gap

Write C=cos(π/(K+1)), K≥2, n=2M, θ=π/(n+1), c=cos θ. Let V be the supremal worst-output mean cosine conditional on availability. Then

    3c/4 − V/C = Θ(M^−4)

as M grows, and the left side is strictly positive at every finite M. Classical mixtures cannot improve the best deterministic setting because the adversary minimizes separately for each setting. Giving the setting to the receiver only helps the converse. The proof below uses absolute constants independent of K.

### Converse

Use the three adjacent-pair paths of BPBR1. For pair j let v concatenate the nonnegative norm vectors divided by √2. Let H have off-diagonal weights 1/2 on all path edges, and D the same with positive sign for output A and negative for B. Then h_j=〈v,Hv〉 is the mean of the two overlap bounds and d_j=〈v,Dv〉 their signed half-difference. Thus

    3c − 4V_setting/C ≥ sum_j δ_j + |sum_j d_j|,   δ_j=c−h_j.

If any path forest has no component of size n, its deficit is at least c−cos(π/n), of order n^−3 by the cosine difference identity and the small-angle sine limit. Otherwise each is a single n-site path. The signs alternate. On any such path choose orientation of signs for D with first edge positive. Its last edge is also positive. For the normalized sine vector z_i=√(2/(n+1)) sin(iθ),

    HD+DH = (|1〉〈1|+|n〉〈n|)/2,
    d_* = 〈z,Dz〉 = z_1²/(2c) = Θ(n^−3).

The matrix identity follows by cancellation at distance two and on interior diagonals. With opposite signs the expectation reverses. Three signed copies cannot sum to zero. Equality at fixed n is excluded even as a supremum: any sequence with vanishing deficits must eventually use full paths and approach their unique positive top vectors by the spectral gap.

For the rate, write v=αz+w with w perpendicular to z, 0≤α≤1 and δ=〈w,(cI−H)w〉. The next eigenvalue is cos(2θ), so ‖w‖=O(n√δ). Also 〈w,(I−H)w〉=δ+(1−c)‖w‖²=O(δ). Here 1−c and c−cos(2θ) are both of order n^−2 by the sine identity. The Dirichlet form is half the sum of squared successive differences with zero endpoints. Hence |w_1|+|w_n|=O(√δ) and ‖Dw‖=O(√δ), since D takes signed half differences of the two neighbors. Likewise ‖Dz‖=O(1/n). To avoid losing a power of n in the cross term, use

    2c〈Dz,w〉 = 〈(HD+DH)z,w〉 + 〈Dz,(cI−H)w〉.

The boundary term is O(n^−3/2 √δ) and the second is O(√δ/n) since ‖(cI−H)w‖²≤2δ. Expanding the quadratic form, including 1−α²=‖w‖², gives

    |d_j − sign_j d_*| ≤ const (√δ_j/n + n δ_j).

If the summed deficit is below ε n^−4, the total perturbation is at most const (√ε+ε)n^−3. Choose a fixed positive ε small enough that this is below d_*/2 for all sufficiently large n. Then the imbalance itself costs at least d_*/2. Otherwise the deficit already costs ε n^−4. This proves the lower order bound without assuming any alignment between different pair paths.

### Construction

Use BPBR2's unswapped amplitudes a,b. Put b_M=0 and y_r=b_r−b_(r+1). The output overlap difference B minus A on the first edge is Δ=a·y=2d_*. The other two contribute −Δ and Δ. Replace only the j=0 vector a by its normalized orthogonal projection onto y perpendicular. Then the first difference is zero and the others cancel. This is valid for sufficiently large M: ‖y‖²=Θ(n^−2), as the entries are −4 sin θ cos((2r+2)θ)/√(n+1) including the zero endpoint convention, and a fixed fraction of the cosines have modulus at least 1/2. Thus Δ²/‖y‖²=O(n^−4). The projected vector has inner product √(1−Δ²/‖y‖²) with a. The first pair's mean overlap is now c times that inner product by the sine eigenvector equation. Other means are unchanged. The canonical angle rule attains the signed real overlaps by linearity even if a component changes sign. The resulting deficit is O(n^−4), matching the converse.

## VPR2 · PROVED · Same finite threshold for the 890 source

Even without projection the unmodified deterministic routing guarantees C(3c−d_*)/4 since the half-differences alternate. At K=6 and M=10, multiplying by availability 0.8 Q with Q>0.899 gives more than 0.48. The private upper bound at M=9 and Q≤0.9 is below 0.48 and bounds all smaller caps. Thus ten remains the least split cap. See the [rational margins](experiments/public.txt) using the alternating bounds of BPBR3. For burst length B, endpoint transmission still needs only B+1 slots for this target even with visible routing. This is a single-use phase score, not faithful state transport. The exact optimum at general finite M and the leading asymptotic constant remain open.

## OPEN

Test a shared drifting receiver clock across trials. No result here permits replacing a coherent hop in 905 by a phase-only channel without separately controlling disturbance. Priority and all gates remain open.
