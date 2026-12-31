# CLOSED · Exact two-electron decision filter

## Record check

Reopen [1126-2](../phase-1126-averaged-register-odds/FINAL-MEMO.md) at strong exchange. Replace the approximate generator of [1122](../phase-1122-broken-level-orientations/FINAL-MEMO.md) by the exact mean on the entire two-electron sector. [Search](bibliography/) incomplete. [Checks](checks/) test scalar identities.

## ESF1127A · PROVED · Exact signed support

Take the matched coherent versus dephased comparison of [1109A](../phase-1109-false-tail-floor/FINAL-MEMO.md) with K=D²+D+3 ports, M=D², p=1/4 and general compressed sea G with Tr G=o(1). For odds F=G(I−G)⁻¹ require only scalar compression cI on the three head modes H and zero head-register block. Tail and register blocks may be non-scalar with arbitrary exchange consistent with positivity. Use the known design signs of 1122A, chosen after G. Remove the selected diagonal of mass O(δ²) from both payoffs as there. Let W and D_i be the resulting dephased mean and signed moments restricted to the two-electron sector. Number conservation makes this a reducing sector.

For each register basis vector b and optional unit head h put u'=(I+F)u, t_u=1−p⟨u,u'⟩. By the determinant lemma and rank-one inversion as in [1125B](../phase-1125-relative-exterior-remainder/FINAL-MEMO.md), the density here is

    det(I−G) t_b t_h ∧²(F + p b'b'*/t_b + p h'h'*/t_h),

omitting h terms and taking t_h=1 when absent. The update directions decouple in the inverse since ⟨b,h'⟩=0. Each vacuum factor is uniformly bounded below since Tr G=o(1). The h-independent exterior term has identical coefficient across labels for each b since t_h is constant across head directions and the register mixture and head weight are label independent. It cancels in every signed moment. Every remaining output contains a factor in (I+F)H. Hence all signed ranges lie in a single space U=((I+F)H) wedge C^K of dimension ≤3K. Also W≥c₀ g² I with g=min spec G and c₀>0 absolute, by tensor monotonicity of the positive exterior square and retained mass tending to one.

## ESF1127B · PROVED · From support to aperture

Let b now count occupied dyadic scales of W. Assume b l=o(D), l=log(2+D). Set e=√(b/(Dl)). Divide each occupied interval into ceil(1/e) equal subintervals. Round W down to the left endpoints W₀. In each piece keep its spectral subspace intersected with U perpendicular, with sum projection P. Thus

    D_i P=0,   [W₀,P]=0,   ||(W−W₀)W₀⁻¹||≤e,
    rank(I−P)≤3K b ceil(1/e).

For the tail-register isometry V of 1122C embedded by exterior multiplication, E VV* equals the tail-register projection divided by M. W and U are independent of the signs. Therefore the expected squared loss ||(I−P)V||_HS²/D is at most z=3K b ceil(1/e)/(MD)=o(1). Outside a fraction ≤√z it is at most √z. Conditional expectation as in 1122C also gives a deterministic design of loss ≤z. Any fixed design of loss o(1) suffices.

Put V₁=PV, a=min spec W₀≥c₀ g²/2 and

    Z=2a ∫₀^∞ exp(−sW₀)V₁V₁*exp(−sW₀) ds.

Extend by zero outside this sector. Then 0≤Z≤I, D_i Z=0, and {W₀,Z}=2a V₁V₁*. The threshold multiplier estimate [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md) gives ||W₀ Z||₁=O(aDl) since the sector dimension is polynomial in D. Hence ||{W,Z}−2aV₁V₁*||₁=O(eaDl)=o(aD).

For any decision with second moment Q put q=Tr(V₁V₁*Q)/D. Attenuating by I−sZ and assigning zero on failure improves dephased payoff by at least 2saDq−s o(aD)−O(s²aD), using Tr WZ²≤Tr WZ=O(aD) and bounded reports. Taking s a small multiple of q yields deficit ≥c₁aDq²−o(aD). As in [1119D](../phase-1119-full-register-wedge/FINAL-MEMO.md), dilution and the rank-D replacement error give coherent increment O(δ√q)+o(δ). Thus positive optimal contrast Ω(δ) forces q bounded away from zero on near optimizers and Dg²=O(δ). Every normalized port combination retains band mass ≥p. Applying 1109B to a minimum eigenvector gives R=Ω(log(1/δ)). [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) independently gives S=Ω(M).

## ESF1127C · PROVED · Stress family

Take D≥4, λ=1/(D√l). Pair D distinct tails with the D register modes by odds blocks λ times [[1,1/2],[1/2,4+i/D]] for i=1,...,D. Give remaining tails odds λ/D² and heads 4λI. Couple one head to one remaining tail by λ/(2D). After diagonal scaling the latter pair has correlation 1/4, and the register pairs have correlation ≤1/4. Thus F dominates three quarters of its diagonal, Tr F=O(Dλ)=o(1), g is at least inverse polynomial and b=O(log D) since W≤I. Every register exchange singular value is λ/2, so the 1126 logarithmic budget diverges. The interval construction of [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) applies since the minimum exceeds the initial exponentially small leakage and the maximum vanishes. This example tests hypotheses only.

## Next decision · OPEN

Can one control the lost mass for adversarial source phases by using the one-particle structure of U under spectral projection? The rank estimate alone allows alignment. Dense scales, general head-register mixing, finite temperature, hardware and independent priority remain open. This decision bound concerns matched preparations and gives no universal ceiling.
