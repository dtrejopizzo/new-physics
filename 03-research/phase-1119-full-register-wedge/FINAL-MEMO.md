# CLOSED · Full register leakage through an exterior quotient

## Record check

Reopen [1118-2](../phase-1118-enlarged-exchange-filter/FINAL-MEMO.md). The second particle can now overlap the first register component. Neither a clean tensor factor nor an isometric extension is assumed. [Checks](checks/) test signed tensor identities. [Priority screen](bibliography/) incomplete.

## FRW1119A · PROVED · Family and generalization

Use 1118 notation, including p=1/4, but remove the rank bound on Y_B entirely. Keep the column norm cap on Y and the scalar block 4λ I on H plus B. For the geometric profile linear optimal source contrast still requires S=Ω(M), R=Ω(log(1/δ)). This holds in every orientation of V, including the matrix-unit stress orientation.

More generally let the decreasing positive eigenvalues of A have maximum λ, sum ≤2λ and satisfy

* Dλ→0 and only o(M) eigenvalues below D³λ².
* After removing k=o(D) leading terms, the remaining squared sum has square root o(λ/(D log(2+D))).

Use the same odds prescription on an admissible equalized collector. These are sufficient spectral assumptions, not claims for arbitrary full-rank noise. For 1118 take k=ceil(4 log₂ D), giving residual O(λ D^(−4)), and the number below the cutoff is O(log D). Even a Y_B cycling through an entire register basis scaled by 1/√2 and sharing each column with a fixed head vector of norm 1/√2 is allowed. Its register rank is D. The positive-band realization of [1114D](../phase-1114-relative-transverse-budget/FINAL-MEMO.md) applies in the geometric case since YAY*≤2λ I.

## FRW1119B · PROVED · Exterior identity

Set E=T⊕B. Use B₀ orthogonal in B to the first k columns of Y_B. The map J:E⊗B₀→∧²(H⊕T⊕B) sends x tensor y to x wedge y. It can have a kernel, but has norm at most √2 by normalized antisymmetrization. Use K,H₁ from 1118B with C=B. Write x=x_T+x_B. For a register basis vector b and optional head vector h let P=P_b+P_h, with the absent projection zero, and N=I+rP as in 1118. Summing the first variation divided by r gives

    Σ_b [ NFN x wedge P_b y + P_b x wedge NFN y ]
       = (Kx + (I+rP_h)H₁x) wedge y + x_B wedge A Y_B* y.

Indeed the terms along b vanish when wedged with b. The terms from the right-hand P_b in N cancel in pairs: for any fixed map L, L P_b x wedge P_b y + P_b x wedge L P_b y=0 by rank one. What remains is (I+rP_h)Fx wedge y + x_B wedge (I+rP_h)Fy. Since the head-register block of F is zero, Fy=4λy+A Y_B* y. Combining the two 4λ terms gives the 8λ register diagonal in K. In particular the formula vanishes for x=y in B₀, including the residual. Dropping that residual without a bound would not respect the quotient.

As in 1118B the zeroth exterior map vanishes, and the expansion error in each averaged operator O=W,D_i before multiplying by D is O_op(λ²), since ||F||=O(λ). The new residual has the same scalar coefficient as the K term, so it cancels for signed operators. For the mean it enters with coefficient a₀/D. Here W,D_i again omit the O(δ²) selected diagonal.

## FRW1119C · PROVED · Relative residual estimate

Let ε=||A Y_B*|_B₀||. The column norm cap gives ε≤(Σ_{j>k} λ_j²)^(1/2). The Schur complement 8λI−Y_B A Y_B* is at least 6λI. Block inversion gives

    ||P_B K⁻¹|| ≤ (1+||Y_B||)/(6λ) ≤ (1+√M)/(6λ).

Consequently the residual in B factors as L(K ⊗ I), where L is exterior multiplication after applying P_B K⁻¹ and A Y_B*|_B₀ to the two factors. Thus ||L||≤√2 ε(1+√M)/(6λ)=o(1/log(2+D)). This relative comparison is the reason the weak coupling need not be smaller than the least tail eigenvalue.

Keep K₊ above b*=D³λ² as in 1118C. Interlacing loses at most D+o(M)=o(M) first-factor dimensions. The second factor lost at most k=o(D). The same Schur formula gives rank(H₁ K⁻¹)≤3 and squared Hilbert–Schmidt norm O(M). Apply the ordered prefix construction of [1115](../phase-1115-ordered-leakage-cancellation/FINAL-MEMO.md) exactly on the tensor domain before applying J. With cap √D it discards o(M) further dimensions. The retained V₁ differs from V embedded in E⊗B by o(√D) in Hilbert–Schmidt norm, by the two partial traces. With a=min spec K₊ the filter Z of 1118D satisfies

    Tr Z≤D,  0≤Z≤I,  {K ⊗ I,Z}=2a V₁V₁*,
    ||(H₁ ⊗ I)Z||₁=o(aD).

Indeed the normalized prefix cost is bounded by √(3D√D(M+D)/M²)=o(1). Also ||(K ⊗ I)Z||₁=O(a D log(2+D)) by [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md). This pays for L at cost o(aD).

## FRW1119D · PROVED · Valid physical variation

Put Z'=JZJ*/2 and Π=JV₁V₁*J*. Then Z' is a positive contraction and the estimates above yield

    ||{W,Z'}−a₀ a Π/D||₁ + Σ_i ||D_i Z'||₁ = o(a).

The absolute errors cost O(Dλ²)=o(a). This identity follows by multiplying the column equations by ZJ*/2 and adding the adjoint for W. It never inserts J*J=I. In particular Tr W Z'²≤Tr W Z'=O(a) and Tr Π≤2D.

For q=Tr ΠQ/D≤6 attenuate each effect by I−zZ' and report zero on the missing effect. As in [1112C](../phase-1112-extensive-noise-filter/FINAL-MEMO.md), the dephased improvement is at least z a₀ a q−z o(a)−O(z²a), hence at least c a q²−o(a) by taking z a small fixed multiple of q. The true coherent column J V uses only the original orthogonal tail and register inputs. Replacing it by JV₁ costs o(t) since J is bounded and the error has rank at most D. The coherent increment is therefore O(t√q)+o(t) by moment Cauchy–Schwarz and dilution. Linear contrast forces a=O(δ).

Finally a≥D³λ², and every tail eigenmode has band mass at least p. The interpolation floor of [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md) implies λ≥exp(−C max(1,R)) since F≥G. Thus R=Ω(log(1/δ)). The independent [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) yields S=Ω(M).

## Next decision · OPEN

The result removes a rank restriction while keeping an effective concentration assumption on A Y_B*. Test a broad profile with comparable register coupling in every direction, where discarding o(D) modes no longer pays for the exchange term. No universal ceiling, detector feasibility or priority conclusion follows.
