# CLOSED · A regularity obstruction for exact competitors
## Record check
[Screen](bibliography/). DERIVED. Reopen 1547-4. The measure dual, relative normalization and interaction expansion are post-design. Keep [1546](../phase-1546-band-exponent/FINAL-MEMO.md) on physical unit time with 0<a≤π/2, fixed finite positive H,D and r*<1. Denote the central limiting envelope by F, its open support by J, the open plateau by P (possibly empty), and the two open ramps by L,R. Each ramp has length l and height Dl. On a ramp use distance x from its outer foot. Write Q for Q_b with its symmetric bilinear extension.

## CD1548A · PROVED · A finite-band contact inequality
Let f minimize Q at scalar area a and q=Q(f). Write λ for any subgradient of half the scalar value at a. This finite positive number exists by convexity and strict area slack, and λ≥q/a by testing the first-order condition with zero. There are a signed finite measure μ and a real L¹ density ν such that for every idle Lipschitz h,

    ∫h − Q(f,h)/λ = ∫h dμ + ∫ν h',
    H||μ|| + D||ν||₁ = a − q/λ.

Indeed f maximizes the left functional on the actuator ball by the subgradient inequality and differentiation along feasible segments. Extend from the graph (h,h') in C×L∞ with norm max(||h||∞/H,||h'||∞/D) by norm-preserving Hahn–Banach. The first component is a measure. The second component restricted to zero-integral derivatives is integration against a bounded function: substitute h(t)=∫₀ᵗ h' into the remaining functional and interchange integrals (the Fourier residual is in L²). Any extension differs by a multiple of the integral, proving the density assertion. Equality forces f=H sign μ on its variation measure and f'=D sign ν on |ν|dt.

Write a successful drive in its mean frame as u=h e+v, ∫h=M≥0, v perpendicular to e with zero mean. For Q(u)≤q one has

    2(a−M) ≥ ∫ |v|² d|μ|/H + ∫ |v'|² |ν| dt/D
                    + [Q(v)+Q(h−f)]/λ.                         (1)

Expand the quadratic price at f and use the two contact equalities. For instance H−sign(μ)h≥H−√(H²−|v|²)≥|v|²/(2H), and likewise for derivatives. Thus nonzero transverse components require M<a. By [1545 A](../phase-1545-transverse-gap/FINAL-MEMO.md), 2(a−M)≤a||v||²₂/(1−cos a).

## CD1548B · PROVED · The dual converges to a geometric measure
The positive measures |μ| and |ν|dt converge weakly to Lebesgue measure on P and the density l−x on each ramp respectively, zero elsewhere. Also q/λ→0. To prove this take any subsequential signed and variation limits. For each smooth test g compactly supported in J, [1546 D](../phase-1546-band-exponent/FINAL-MEMO.md) gives idle C¹ approximants g_b with Q(g_b)=o(q), by choosing a projection threshold between the support radius and r* and correcting endpoints without area normalization. Hence |Q(f,g_b)|/λ≤a√(Q(g_b)/q)→0. The limiting signed measures m,n obey

    ∫g dm + ∫g' dn = ∫g dt on J.

Their weighted total variations sum to at most a. On compact subintervals of J the distributional derivative of n is m−dt, so n has a locally BV density (integrate the measure and subtract a constant distribution). Test with smooth compact approximations to F from inward dilations of the tent or trapezoid followed by mollification, preserving slopes ≤D and heights ≤H. The integrals tend to a, forcing equality of both norm budgets, q/λ→0, no variation outside J (including its endpoints), and no lost variation in the weak limits. Equality also forces m nonnegative and supported where F=H, and the density of n zero on P, nonnegative on L and nonpositive on R, by dominated convergence on J against the finite measures. On the ramps its derivative is −1. At the left plateau boundary a downward jump to zero would give a negative atom in m, and likewise at the right boundary. Thus both ramp densities reach zero at the inner ends. When the plateau has zero length, the same sign argument for the single jump forces both traces zero. This determines m and n uniquely, proving the claim.

## CD1548C · PROVED · No regular normalized transverse escape
There is no sequence b→∞ of successful drives of price ≤q with nonzero v for which w_b=v/ε, ε=||v||₂, has a convergent C¹ subsequence. This holds at arbitrary deviation scales. In particular a fixed finite-dimensional C¹ family of transverse shapes eventually permits no strict gain. The theorem concerns normalized deviations, not the regularity of the physical drive itself.

Suppose w_b→w in C¹ after rotating mean frames to a common e. By 1546 F (or its localization proof for these prices), h→F uniformly, ε→0 and M→a. The limit w is supported in the closed central slot. Indeed (1) gives Q(w_b)≤Cλ. For any fixed small d>0 with a+d feasible, λ≤q_s(a+d)/(2d) by convexity, where q_s denotes the area-dependent scalar minimum. Apply the rate theorem at a+d and the low-mode localization argument of 1546 E at every radius larger than r*(a+d). The bounded L² norms and strong convergence suffice for this argument. Send d to zero. In particular w vanishes at both feet and has norm one and zero mean.

By B the right side of (1) divided by ε² has liminf at least

    B(w)=∫_P |w|²/H + Σ_ramps ∫₀ˡ (l−x)|w'|²/D dx ≥ W=∫_J |w|²/F > 0.

For the inequality, |w(x)|²≤x∫₀ˣ|w'|² by the foot condition. Integrate after division by Dx. The same reasoning works with a merely continuous limit on the plateau if the weighted slew term is separately controlled.

For the opposite bound factor out the longitudinal quaternion rotation as in 1545 A. In this frame the velocity is ε z_b(t), where z_b is w_b conjugated by exp(−e∫₀ᵗh). It converges in L¹ to the corresponding z for F,w. The terminal real part equals

    cos M + ε² C(F,w) + o(ε²),
    C(F,w)=Re[exp(ea) ∫_{s<t} z(t)z(s) ds dt].

The first-order term vanishes by perpendicularity. Ordered products from order three onward have norm bounded by ε³ exp(ε) since ||w_b||₁≤1. Thus displacement forces limsup 2(a−M)/ε² ≤ −2C(F,w)/sin a.

To bound this last expression use the auxiliary drive F e+t w for small positive t without imposing actuator caps. Its terminal quaternion distance is r_t=a−t² C(F,w)/sin a+o(t²). Use the clock F/a on J, ignoring idle time. The energy in this clock is a²+t² a W and the squared mean is a². Apply [1543 C](../phase-1543-sharp-geometry/FINAL-MEMO.md) with target min(r_t,π−r_t) when a<π/2 and t small, rotating axes for maximal displacement. At a=π/2 one can instead apply the same penalty directly to quaternion distance r_t: the first-branch proof of 1543 B for M<r_t<π and fixed real part cos r_t still gives V≥(r_t−M)(2π+r_t+M) only if the smaller winding branch is excluded. To see this, |v| in that proof must be congruent to |n|π±r_t modulo 2π. Starting at |M−nπ| within M of |n|π, the first allowed radius above it is |n|π+r_t, since r_t<π. The same regularity proof applies and the one-turn trajectory realizes equality. For M≥r_t the penalty is immediate. Thus in both cases

    −2C(F,w)/sin a ≤ [a/(π+a)] W.

This contradicts B(w)≥W. The endpoint estimate actually requires only weak L² convergence. The conjugating factors converge uniformly, so z_b converges weakly. Its primitives converge uniformly by pointwise weak convergence and uniform half-Hölder continuity. Pair these primitives with z_b in the second-order term. For a weak zero limit (1) therefore forces both normalized contact costs and Q(w_b)/λ to vanish. In that case, for a limit with finite positive W, any successful sequence must suppress the normalized sampled contact cost to limsup at most a/(π+a) times W. This is a necessary defect in the sampling of transverse amplitude or slope.

## CD1548D · PROVED · Why weak contact convergence is insufficient
On a unit plateau let weights be two on the first half of each of n equal cells and zero on the second. They converge weakly to one. Identical rescaled smooth bumps supported inside the second half of every cell can have total L² norm one and zero sampled cost. This abstract example does not realize the actual prolate dual. It shows the limitation of replacing varying measures by their weak limits for oscillatory tests.

## Decision
Investigate whether the low spectral tail of normalized competitors prevents the required contact defect for varying derivatives. The result excludes regular shapes even for arbitrarily small amplitudes, but leaves oscillatory deviations and the unrestricted price ratio OPEN. Priority and all gates OPEN.
