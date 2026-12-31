# Rare population changes and stationary decoding
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1843C–E](../phase-1843-modular-bands/BANDS.md), [1840A,H](../phase-1840-modular-obstruction/MODULAR.md). Reopen 1843-4 by changing the reference populations instead of erasing the off-diagonal entries. All returns below are normal unital CP in adjoint notation. The lower bounds require exact stationarity.

## RP1844A · PROVED · Full curvature budget
Use a diffuse probability base and a qubit field with reference densities diag(q,r), q=1−r, 0<r≤1/8 measurable. Include an independent fair label, leaving r and the active region S independent of that label. Write p for the mass of S. On S take Schrödinger storage Kraus operators

    diag(√(q'/q),1),     √(r/q) |1⟩⟨0|,     q'=1−2r.

Their squared effects sum to identity. The output density is diag(q',2r). Outside S use identity. Denote the storage adjoint by Φ. Then exactly

    Δ(Φ)=2∫_S r.

Indeed by [1843D](../phase-1843-modular-bands/BANDS.md) every tested tangent has density √ρ H √ρ with H a Hermitian contraction field, diagonal entries u,v and upper off-diagonal k. Only the global mean must vanish. Its output on S has diagonal entries q'u,r(u+v) and upper off-diagonal √(q'r) k. The diagonal curvature drop is

    q u²+r v²−q' u²−r(u+v)²/2 = r(u−v)²/2.

The off-diagonal drop is 2r |k|² times

    q log(q/r)/(1−2r) − q' log(q'/(2r))/(1−4r).

Since q/(1−2r) ≤ q'/(1−4r), this coefficient inside the display is at most [q/(1−2r)] log(2q/q') ≤ (7/6) log(7/3) < 1. The strict inequality follows by summing terms through degree four of exp(6/7). As (u−v)²/4+|k|²≤1 by the eigenvalue spread of H, the total drop is ≤2r. Equality after integration is realized by H equal to the fair sign times Z on S and zero elsewhere. The auxiliary sign can equivalently be a balanced partition at each r. This checks all mixed directions, not only a signal tangent.

## RP1844B · PROVED · A lower bound immune to label mixing
Let R be any stationary decoder (sΦR=s), w=1_S |1⟩⟨0| and y=R(w). Schwarz gives

    ∫_S 2r |y₁₀|² ≤ (sΦ)(yy*) ≤ s(ww*)=∫_S r.

No preservation of fibers by R is assumed. Put r_min and r_max for essential bounds on S, with r_min>0. As Φ multiplies the 10 entry by √(q'/q), the reverse triangle inequality in unweighted L² gives

    ||w−ΦR(w)||_s ≥ √((1−r_max)p) [1−√(r_max/(2r_min))]_+.

For constant r the stronger bound is √(qp)(1−√(q'/(2q))). It is attained on w by damping the rare level back with probability 1/2, using Schrödinger return Kraus diag(1,1/√2) and |0⟩⟨1|/√2 on S. This restores the reference and attenuates coherence by 1/√2. No optimality for the full ball follows from attainment on w.

For the two self-adjoint contractions w+w* and i(w−w*) the same lower bound applies to their maximum error for one common R. Indeed w is half the complex combination of these targets. By contrast, for constant r identity decoding without stationarity has error √(qp)(1−√(q'/q)) on w, vanishing relative to the stationary lower bound as r→0. The obstruction does not transfer automatically to free decoders.

## RP1844C · PROVED · Matching bandwidth order
Let C_opt(Λ) be the least universal constant for the optimal stationary worst RMS on the contraction ball with log modular support in [−Λ,Λ], divided by √Δ at positive budget, as in 1843C. Take Λ≥log 7 and constant r=1/(1+exp Λ). The two quadratures have frequencies ±Λ. By A and B,

    C_opt(Λ) ≥ exp(Λ/2) [1−√((1−exp(−Λ))/2)] /√2.

This holds even if only self-adjoint targets are required. The active mass p cancels and can be arbitrarily small, so the obstruction persists at arbitrarily small budgets with Λ fixed. Together with 1843C this gives C_opt(Λ)=Θ(exp(Λ/2)) as Λ→∞. The previous factor √Λ is removed. The exact leading constant remains open.

For absolutely continuous rather than atomic spectral measures, vary log(q/r) linearly in [Λ−a,Λ] on an independent uniform coordinate with 0<a<log 2 and Λ−a≥log 7. Then r_max/r_min≤exp a<2, and A and B give the same growth order. As in 1843D the column measures of the two quadratures are absolutely continuous. The sharper constant-r expression is not needed here.

## RP1844D · PROVED · Sharp tail exponent on one continuous field
Fix β>0. On one diffuse base let the variable ω have density 2β exp(−2βω) for ω≥log 7 with the remaining probability placed at log 7. Keep the independent fair sign and set r=(1+exp ω)⁻¹. Fix 0<a<log 2. For every Λ>log 7 include both quadratures of B supported on S_Λ={Λ≤ω≤Λ+a} in one fixed target family. Each log modular column has an absolutely continuous spectral measure away from the atom, supported at the reflected frequencies ±ω. For all N≥0 its tail norm is ≤exp(−βN) by integrating the density over ω>N. This includes the range below log 7 since the targets vanish at the atom.

Apply A with S=S_Λ. Then p=(1−exp(−2βa)) exp(−2βΛ), and

    p exp(−Λ−a) ≤ Δ ≤ 2p exp(−Λ).

The ratio r_max/r_min≤exp a ensures B forces worst RMS ≥c_a √p with c_a=√(7/8)(1−√(exp(a)/2))>0. For every sufficiently small budget t choose Λ=log(2(1−exp(−2βa))/t)/(2β+1) so Δ≤t. The error is bounded below by a positive β,a-dependent constant times t^(β/(2β+1)). By 1843E the opposite bound holds with the same exponent. Thus the universal stationary exponent for this tail class is optimal, even for centered self-adjoint targets on one fixed infinite algebra with fixed state and target family. The storage varies with the budget.

## RP1844E · PROVED · Post-design intrinsic criterion
For any faithful normal reference and contraction family X, uniform stationary RMS recovery under the 1840 budget is equivalent to uniform tightness of the log modular spectral measures of xΩ, x∈X. Sufficiency follows from 1843E by fixing N first. For necessity use 1840H to approximate xΩ at any precision ε by b'Ω with a common finite operator norm bound B_ε for b' in the commutant. The high positive tail above N has norm ≤exp(−N/2), since ||Δ_M^(1/2)xΩ||=||x*Ω||≤1 by Tomita theory. For the negative tail below −N the commutant Tomita identity gives ||Δ_M^(−1/2)b'Ω||=||b'*Ω||≤B_ε, so the tail norm of xΩ is at most ε+B_ε exp(−N/2). This is uniform. Thus only escape toward negative log frequencies can obstruct this criterion for contractions. It concerns the entire family, not pointwise spectral decay.
