# CLOSED · A scale-independent gap from isotropic saturation

## Record check

[230-1 and 230-2](../phase-230-saturation-rigidity/FINAL-MEMO.md) reopen for uniform stability. Keep the notation of [229](../phase-229-joint-deficit/FINAL-MEMO.md) and the receiver basis of [228](../phase-228-decoder-deficit/FINAL-MEMO.md). All norms below are operator norms unless specified. [Search](bibliography/). Priority OPEN.

## URG1 · PROVED · Relative rigidity

For every ACP1 channel with δ>0 the normalized directional slack satisfies

    λ > 10^(−3000).

The constant is intentionally conservative. The assertion rules out sequences with vanishing relative slack, even when δ vanishes. It does not materially change a device threshold.

**Common estimates.** Suppose otherwise. Write r=√δ≤√2. For every reference unit vector v the compression U(v) of the late-pass unitary to v has some message off-diagonal of modulus at least 1−2λδ. Indeed the two opposite product scores average to at least 1−λδ by JDP1, each is at most one, and the off-diagonal bound is SRG1. Thus both diagonal entries in that message basis have magnitude at most 2√λ r. The leakage matrix

    L(v)=〈v_perp|U|v〉

on the message has smallest singular value ≤2√λ r by testing the corresponding column. In particular |det L(v)|≤2√λ r ‖L(v)‖. Also ‖Tr_message U‖≤8√λ r, by the numerical radius bound (polarize the scalar quadratic form on the four sums with phases 1,i,−1,−i). Write τ=10^(−1498), so both the leakage singular value and this trace norm in operator norm are ≤τ r. Each axis n must satisfy c(n)≥(1−λ)δ. We will instead exhibit c(n)<δ/2.

### 1. Deficit at least 10^(−120)

Write U=I tensor B₀ + Σ σ_j tensor B_j. Each coefficient is a contraction by taking normalized partial traces, and ‖B₀‖≤τ. Comparing Pauli coefficients of both unitarity identities as in SRG1 yields

    ‖B_i* B_j−B_j* B_i‖, ‖B_i B_j*−B_j B_i*‖ ≤ 2τ    (1≤i,j≤3).

There are common left and right bases of the reference in which all three matrices have off-diagonal entries below 10^(−300). Here are details. If any singular gap is at least G=10^(−650), diagonalize that matrix by left and right unitaries. The equations for the two off-diagonal entries of another matrix are the SRG1 equations with errors ≤2τ each. Adding and subtracting bounds the entries by 4τ/G. Otherwise diagonalize a coefficient with norm x≥1/2, which exists since Σ B_i* B_i=I including i=0. Its distance from xI is ≤G. The remaining two matrices differ from their Hermitian parts by at most 4G, by the first product inequality. Their Hermitian parts have commutator norm ≤30G by the same inequality and the triangle inequality. If the first Hermitian part has eigenvalue gap at least √G, diagonalize it, leaving off-diagonal entries of the other at most 30√G. Otherwise diagonalize the other, leaving the first within √G of a scalar. These common basis changes preserve the G proximity of the first coefficient to xI.

For right and left basis vectors v_i,l_i, the block 〈l_j|U|v_i〉 for j≠i therefore has norm ≤10^(−298). On the other hand ‖U(v_i)‖≥1−2λδ implies |〈v_i,l_i〉|≥1−2λδ−10^(−298) since the matching block is contractive. Thus |〈v_j,l_i〉|<10^(−148) for j≠i. Returning to the right basis on both sides gives transverse reference Pauli coefficients U_n of norm <10^(−147). The transpose convention simply selects the corresponding reflected axis. By ‖F(n)−F(0)‖₁≤1 in nuclear norm, |c(n)|≤2‖U_n‖<δ/2.

### 2. Smaller deficit · block estimates

Now r<10^(−60). In the CDP1 receiver frame write U=[D B; C E]. The traces of B,C divided by two are real nonnegative, the former 1−h with h≤δ. From unitarity,

    ‖B−I‖, ‖D‖, ‖E‖ ≤ 2r,    ‖D+E‖≤τr,
    ‖C−J‖≤2r²,

where J is a polar unitary for C. Indeed the squared Frobenius norms of B−I and D sum to 4h, as do those of B−I and E. The last estimate follows from equal singular lists of B,C and the trace of B. In addition tr D=tr E by the message frame, so |tr D|≤τr. We will find a reference basis in which transverse components are small.

In any selected basis choose a real unit axis n transverse to its diagonal and annihilating w'₃ of CDP1. This is always possible. In the notation of that proof |v'|²+|w'₁|²≤4δ, |w'₂|≤1. Thus it suffices to have

    ‖U_n‖≤0.01r,     |Re B_n|+|Re C_n|≤0.1r².

Indeed the first contribution is bounded by 2r‖U_n‖ by normalized Pauli Cauchy-Schwarz and the remaining one by half the second bound.

### 3. Large polar splitting

If the eigenvalues of J have separation >10⁶ r, work in its eigenbasis. In either order i≠j the determinant bound on L(v_i) gives

    |D_ji|² ≤ |B_ji C_ji| + τr ‖L(v_i)‖ + |D_ji|τr.

Here ‖L(v_i)‖≤7r by the block estimates since |C_ji|≤2r². Thus |D_ji|≤10^(−25)r, and likewise |E_ji|≤2·10^(−25)r. In the reference basis rotated to equal sum and difference, each transverse C entry has magnitude at least 499999r. The determinant bound there gives |B_ji|≤10^(−4)r, since |D_ji E_ji|≤4r² and ‖L‖≤|C_ji|+6r. The same applies after introducing a relative phase i in the sum and difference basis. Thus both original transverse Pauli components of B are ≤10^(−4)r, by taking the average or difference of the two off-diagonals in the rotated bases. This proves the required first estimate.

For the second use

    2(I−Re B)=(B−I)(B−I)*+DD*,   C=J√(I−D*D).

In the original basis the off-diagonal entries of B−I are ≤2·10^(−4)r. Hence the first identity gives off-diagonal entries of Re B below 0.001r² by multiplying the two-by-two matrices. In the second identity the off-diagonal of D*D is below 10^(−23)r². Taking the square root does not increase it: the off-diagonal entry of the square of a two-by-two positive matrix is its off-diagonal times its trace, here greater than one for the trace. Since J is diagonal this proves the second estimate.

### 4. Small polar splitting

Otherwise ‖C−I‖≤10⁷r. Indeed J is within 10⁶r of either eigenvalue times identity, and its normalized trace is within 2r² of a nonnegative real number, forcing that eigenvalue within 3·10⁶r of one. Set P=(B−I)/r, Q=(C−I)/r, H=D/r. We claim there are real vectors b,c,d with

    ‖P−i b·σ‖, ‖Q−i c·σ‖, ‖H−d·σ‖ ≤ 10^(−44).

For P use the first identity of section 3 and the real trace of B. For Q use the corresponding identity with (C−I)*(C−I)+D*D and the real trace of C. For H use D*B+C*E=0, E≈−D with the explicit error τr, and |tr D|≤τr. The vector norms are ≤3, 2·10⁷ and 3 respectively. Moreover the Hermitian parts of B and C have transverse coefficients below 0.001r² in every basis: in the two identities for the Hermitian parts each quadratic product divided by r² differs from a scalar by less than 10^(−34), since a real Pauli vector squared is scalar.

For any ordered orthonormal real frame e,f,g in three dimensions with positive orientation, choose v in the +1 eigenspace of g·σ and the phase of v_perp so the three Pauli transition entries form z=e+i f. This follows from σ_e v=v_perp and σ_f v=i v_perp. Dividing the leakage determinant by r² and using the preceding approximations gives

    |zᵀ K z| ≤ 10^(−32),     K=(bcᵀ+cbᵀ)/2−ddᵀ.

Indeed the normalized leakage has norm ≤2·10⁷, determinant modulus ≤2·10⁷τ and each entry error ≤3·10^(−44). Taking eigenvectors of K for e,f shows all eigenvalues differ by at most 10^(−32). The quadratic form is nonpositive on b-perp and zero on some common perpendicular to b,d. Thus zero lies between its extreme eigenvalues and ‖K‖≤10^(−32).

Choose the longest of b,c as diagonal direction, arbitrary if both vanish. Suppose it is b, interchanging names if needed. On its perpendicular plane the bound on K implies ‖d_perp‖≤10^(−16). If ‖b‖<10^(−5), both b,c are small already. Otherwise the off-diagonal column of K gives

    ‖c_perp‖ ≤ 2(10^(−32)+3·10^(−16))/‖b‖ < 10^(−9).

This provides a basis with all transverse blocks of U of size below 0.001r. Together with the Hermitian part estimates it supplies both required inequalities. Every regime contradicts near-isotropy. This completes the proof.

## Scope and next dependency

This is a uniform obstruction to joint saturation for the entire ACP1 experiment, not a useful numerical improvement to the reported 0.225990441854 exclusion. In JDP1 the leftover coefficient k−0.4m near that endpoint is positive, but the slack established here is tiny. OPEN: obtain a practical inequality directly from the spectrum of the four leakage blocks or optimize the full receiver, without extrapolating to a universal thermodynamic ceiling.
