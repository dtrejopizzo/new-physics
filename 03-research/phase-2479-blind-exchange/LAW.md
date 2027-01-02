# Blind reconstruction by complementary column estimates
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [DC2478A](../phase-2478-diffuse-calibration/LAW.md) without shapes. Retain [OB2477](../phase-2477-occupation-blocks/LAW.md)'s three batches. Both candidate lifts are measured. Only the proof splits into cases.

## BE2479A · CONDITIONAL · Class
Keep DC2478A for 1/4<s<1/2, dropping the representation by known shapes and the separation condition. Assume only T=S+E+F positive summands, rank S≤q fixed, tr E≤Cε, ‖F‖≤Cε and h*Fh≤C/m² on all unit decomposable wedges. Use the same cap, continuum shell, fixed informative flag, known visibility floor and unit efficiency. Then m ε log²(2D) tends to zero and m³/N≤C ε². We prove expected squared orbit risk O(ε). Constants may depend on fixed class bounds.
Use OB2477B's first batch and its orthogonal blocks. Locally write T=S+U with U the compression of E+F. By the global vacuum minor decompose x=x₀+z with x₀x₀*≤S locally and Σ‖z‖²≤Cε, by projecting the two square-root terms from the global decomposition as in DC2478C. Put t=d/m, w=t^(1/4), b=εw, β=1/d. Thus Σb=O(ε). Neither decomposition nor z is used by the design.

## BE2479B · PROVED · Two row fits
Use the h centers and independent groups j≤ceil(log²(2D)) of OB2477C–D, with B_i=√d J_u Z as there. On its good frame V=ran S, C_i=projection_V B_i, G_i=C_i C_i*, we have
    I/2≤Gbar≤2I,    ‖√S(G_i−I)‖≤C√β,
    ‖B_i*U B_i‖≤Cβ,   ‖B_i*z‖²≤C‖z‖².
Indeed the E trace event costs O(ε)≤O(β), F costs O(d/m²) by decomposability, and the last event can be added by Markov with large constant since E B_i B_i*=I. The joint probability stays bounded below.
In batch two fit H_i=B_i*T B_i and X_i=B_i*xx*B_i separately by unrestricted positive median net fits to operator error ≤C j b on this event. For H_i use OB2477D without the rank approximation. For X_i use RR2465C exchange on the same center with independent sign partners, conjugating by Z and multiplying by d. Unscaled quadratic second moment is O(m/d) by center occupation ≤3/d and total partner trace ≤2. Thus both use O(md) scaled variance and order Nw/(h j²) trials each, giving the asserted error by OB2477D with exponentially small failure. Skip empty partner spaces. In particular j b=o(β) uniformly. Retain the top q axes of Hhat_i (or all if fewer), projector P_i. Then
    ‖√S C_i(I−P_i)‖²≤Cβ
by rank of S and the U bound. Additionally select a unit maximizer p_i of p*Xhat_i p / (p*Hhat_i p+β).

## BE2479C · PROVED · Exchange branch
For each selected p_i in batch three use the OB2477E uniform oriented edge c and the reference wedge J_u Z p_i on the other copy. Normalize the latter before mixing and restore its norm in the score. By RR2465D with the local edge ensemble the mean after multiplying by √d is x conjugate(p_i*B_i*x). The second moment is ≤C l²(p_i*H_i p_i+β) where l≤dm counts local edges. Indeed the random pair population averages ≤1/l, each split occupation product averages ≤C/d² by the endpoint bound of OB2477E and reference occupation ≤3/d, and the reference population before normalization is p_i*H_i p_i/d. This uses only parity, the matched replica exchange filter and the stated visibility.
Write κ=j b/β. If any selected true quotient with X_i,H_i is ≥κ, projection onto that estimated column misses expected squared mass at most
    C j² (dm)²/(Nw κ) ≤ C j ε t/w² ≤ C j b
conditional on training, by projection perpendicular to the estimated column and the trial allocation in B. The last inequality uses t≤w³. No decision based on the true quotient is needed.

## BE2479D · PROVED · What weak exchange implies
Otherwise every true row satisfies X_i≤Cκ(H_i+βI). Indeed the numerator error is O(κβ), and the fitted and true denominators are comparable since j b=o(β). Apply this first to the chosen maximizer then to all directions. Removing z by squared triangle and using B gives
    C_i* x₀ x₀* C_i ≤ C K (C_i* S C_i+βI),   K=κ+‖z‖²/β.
For y in V put v=Gbar^(−1)y. Then y*x₀ is the average of (C_i*v)* C_i*x₀. By Jensen its squared magnitude is bounded by
    C K average_i (‖√S G_i v‖² + β ‖C_i*v‖²)
    ≤ C' K (‖√S y‖²+β‖y‖²).
The last step subtracts Gbar inside the first norm and uses B and ‖v‖≤2‖y‖. Therefore x₀=√S f+g with ‖f‖²≤C K and ‖g‖²≤C K β, by applying the support inverse to S+βI on V. This smaller coefficient budget pays for uncorrected diffuse bias. If V is zero retain only z.

## BE2479E · PROVED · Blind neutral lift
Use OB2477D's L with blocks √S C_i P_i/√h. Then LL*≥S/2−CβI by B. Repeat its inverse construction on eigenvalues above 4Cβ with the f from D. Linearity and the bound on f give coefficients v_i in P_i satisfying
    Σ‖v_i‖²≤C K/β,    Σ v_i*H_i v_i≤C K,
    ‖x−Σ T B_i v_i/√h‖²≤C K β.
Explicitly, the low spectrum costs O(Kβ), the weighted frame deviations cost O(β Σ‖v_i‖²) in summed S row energy, and B bounds the remaining U energy by the same order. The squared bias from U B_i v_i is ≤‖U‖ C K≤C ε K≤C β K. Both g and z fit the same tolerance.
Collect independent neutral columns for all retained axes as in OB2477E concurrently with C. With fixed trial fractions of order Nw/(h q j²) per axis, their conditional synthesis noise is
    ≤ C j² (dm)² K/(Nw) ≤ C K β,
since j² (dm)² d/(Nw) is bounded by a constant times j²(m ε)² t³/w up to constants, uniformly bounded. Here replacing H_i by its diagonal in the fitted basis costs O(j b Σ‖v_i‖²)≤O(K). Thus the union span misses O(j b+‖z‖²) in either branch. Summability of w and j^(−2) pays for both lifts and both row fits. The independent groups have uniformly positive success probability conditional on the first fit. Charging the first good group geometrically and clipping on total failure gives O(ε) after summing blocks. OB2477E's independent concurrent validation applies to the enlarged O_q(log³ D) span with unchanged rate, including star alignment. This proves A. Together with DC2478 the blind guarantee now covers 0<s<1/2 under the stated diffuse bounds. Sequential optimality above 1/4 remains open.

## BE2479F · NO-GO · Diffuseness does not follow from the cap
At smooth s let T put equal total mass 1/2 over floor(m/2) disjoint clique determinants, with remaining vacuum and x=0. Any rank-q subtraction has a kernel vector in that span for large m, on which T has expectation at least 1/m. Since ε=o(1/m), even the combined operator requirement ‖E+F‖=O(ε) fails. This excludes automatic class membership only, not successful recovery on this zero target.

## BE2479G · NUMERICAL · Controls
[Exact checks](checks/control.py) test scale absorption and the regularized quotient comparison. Full priority remains open.
