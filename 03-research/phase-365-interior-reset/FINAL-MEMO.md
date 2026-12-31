# CLOSED · Accumulation requires recurrent amplitude contact

## Record check

[364-1](../phase-364-switch-curvature/FINAL-MEMO.md) leaves an output tail at internal times. [Search](bibliography/). Priority OPEN. We use its weighted notation, global optimum and 0<D≤4. The separated scales below were selected to avoid any spacing hypothesis.

## IRS1 · PROVED · Four slope exchanges with exact reset

Fix a point τ and an available side t=τ+e x with e=±1, x>0. Let I be the commands having no finite affine partition on any sufficiently small interval on this side ending at τ. Call an index in I free if on some such **punctured** interval it has no rail contact. Fix a free i. Write U(x)=u_i(τ+ex), p(x)=p_i(τ+ex), Q(x)=∫₀ˣ p. By SWJ1 p through order four vanishes at zero, so p=O(x⁵). Both derivative signs of U occur with positive measure arbitrarily near zero by FSA2 and nonfiniteness.

On compact subintervals a zero-integral slope variation has price ∫ Q δU′ by integration by parts. Hence Q on U′=+S is essentially at most Q on U′=−S in the pairwise ordering sense. Otherwise exchange equal small amounts of slope on two separated value sets, preserving endpoints and staying inside the rails by compact slack. Since both signs approach zero, the common separating threshold is zero. Thus Q≤0 on the plus set and Q≥0 on the minus set almost everywhere.

For either required sign of slope change there are arbitrarily small locations x with Q(x)=0 admitting a flip of any sufficiently small length l of that sign, within distance O(l) of x, at price at most

    S |p(x)| l² + o(l²).

Indeed if the desired original slope occurs on the zero set in positive measure arbitrarily near zero, choose a density point and take the nearest length l on its right in that set (zero price). Otherwise the corresponding strict sign of Q occurs arbitrarily near zero. Its open components have endpoints tending to zero since the opposite slope also recurs. At an endpoint use a length l inside that component. Integrating 2S times the absolute linear expansion of Q gives the stated price. Each family can be chosen nested and continuous in measure.

Choose four such locations L=x₀>x₁>x₂>x₃>0 with successive ratios at most 1/2 and alternating flip signs. Let

    F(x)=(1, exp(e x/a), exp(e x/b))ᵀ.

Impose ∫ F δU′=0. The first constraint restores the command. Integration by parts converts the others to vanishing exponential moments of the command change. Since the impulse of K is a linear combination of the two decaying exponentials, both pole states reset exactly after the support in physical time.

For small L, each ordered three-column determinant of F equals its Vandermonde times a factor bounded above and away from zero with common sign. Indeed successive divided differences give columns tending uniformly to F(0), F′(0), F″(0)/2 as all nodes shrink (scalar mean value theorem componentwise), with nonzero determinant since a≠b. Thus the null vector α of the four columns normalized by |α₀|=1 alternates by cofactors. Choose its orientation to match the flips. Cancelling common differences in the minors and using the ratio condition gives

    |α₁| ≤ C L²/x₁²,     |α₂|+|α₃| ≤ C L²/(x₁ x₂).

For fixed nodes one can realize exact moments by flip lengths l₀=h and l_j=h(|α_j|+o(1)). To see this, divide the moments by 2Sh and set l_j=h y_j for j>0. On a small closed ball about the positive solution y=|α| (last three coordinates), the map is the invertible affine linearization plus a continuous uniformly O(h) error by localization. Subtract the inverse linear part applied to the error from the center. This continuous map takes the ball into itself and has a fixed point by Brouwer. Changes are O(h) for fixed nodes, hence feasible by compact slack. All limits below take h↓0 first.

## IRS2 · PROVED · A concentrated transverse test

Let x₁/L tend to zero, keeping x₂,x₃ at most half their respective predecessors. The last three price coefficients after division by S h² are bounded in total by

    C Σ_{j>0} x_j⁵ α_j² ≤ C′ L⁴ x₁.

Thus arbitrarily poor conditioning of the resets costs o(L⁵). On the physical segment between x₁ and L, the filtered change divided by h tends in magnitude to 2S times a step response measured from L towards x₁. For e=−1 this is the causal step response. For e=+1 solve backwards from the reset state beyond L, where the command change is zero. Each pole then integrates backwards with kernel −exp(z/τ_p)/τ_p at distance z for time constant τ_p. In both directions the cascaded step is z²/(2ab)+O(z³). These limits follow by integration of the bounded (for fixed nodes) scaled command, converging off the nodes to the primitive of the four signed masses. Consequently

    liminf_{h↓0} ||Kδu||²/h² ≥ S² (L−x₁)⁵/(5a²b²) (1−O(L)).

The output is supported on a shrinking interval by IRS1. Hence SCV1 applies unchanged by absolute continuity of the finite span basis integrals. The upper price O(h²L⁵) in the iterated limit bounds the rotation quadratic uniformly over fixed test vectors, so g_i belongs to ran T. Also g_i≠0 by PAC2 (a property of the whole code). With A,r as in SCV1 this yields

    |p(L)| ≥ (r_i²/10−o(1)) S L⁵/(a² b²).

## IRS3 · PROVED · Recurrent rail necessity

The SCV2 expansion holds on either side by the same even differential equation and zero jets. For free i the representation w_i=Σ A_ij u_j holds by IRS2. At the selected L, Q(L)=0. As in SCV3 integrate normalized slopes d_j(x)=e u′_j(τ+ex)/S to obtain

    120a²b² [p(L)−6Q(L)/L]/(S L⁵)
      = ∫₀¹ [5(1−z)⁴−6(1−z)⁵] Σ A_ij d_j(Lz) dz + O(L²).

Indices outside I have constant slope sufficiently close on this side and cancel. The absolute kernel integral is below 1/7. Thus r_i≤R/84 for R=Σ_{j in I} r_j. All r_j are defined via the same positive semidefinite pseudoinverse Gram matrix, even where the representation for w_j is unavailable.

If I is nonempty and all its members free, then 0<R≤12R/84, impossible. In fact, if any free member exists, at least 6/7 of R must come from members with recurrent rail contact. Thus every one-sided accumulation requires some accumulating command touching a rail arbitrarily near τ on that side. This also applies at the initial time with fixed starting values because every perturbation avoids τ.

## OPEN

Simultaneous rail contacts can invalidate the compact slack between flip sites. The argument does not exclude accumulation of a free command in the presence of such a neighbor. Test inward variations across contacts compensated inside intervening excursions. No global finite partition is asserted.
