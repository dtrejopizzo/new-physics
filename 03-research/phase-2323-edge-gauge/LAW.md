# Common Fermi edge and the laboratory reference
## Record check
[2307 A](../phase-2307-sea-phase-calibration/LAW.md) fixed the edge. [029](../phase-029-finite-collection/PASSIVE.md) treated a different phase ramp under stationary mixing. Project and context search for unknown Fermi edge, energy-origin gauge and phase ramps found no transfer of [2322](../phase-2322-blind-thermometry/LAW.md) to this experiment. [Screen](bibliography/). The shrinking interval and single reference comparison sharpen the design.

## EG2323A · CONDITIONAL · Two targets
Keep 2322A and [2309 A](../phase-2309-heralded-pair/LAW.md). On each line U_m f(x)=exp(imx)f(x), with dimensionless time x and shift m in angular frequency units (physical energy shift ℏm/T). Write V_m=U_m⊗U_m also on the gated space by restriction. The common unknown stationary edge has |m|≤w≤W for known finite W. Use laboratory occupation C_m=U_m C U_m* with symbol C(ω−m), and incident density V_m ρ V_m*. The positive support and second moment bounds apply to ρ relative to the edge. This translates the preparation class, and does not impose a second laboratory cutoff. The relative target is D=QρQ*/Tr(QρQ*), the laboratory target D_m=V_m D V_m*. Use expected half trace loss. All command caps admit reduction by fixed factors depending on W. Bounds suppress log powers. Let β equal min(1/10,α/2) for known separate shape classes and min(1/10,2α/5) for the complex class with slack on both rails, α=arctan(θ)/π.

## EG2323B · PROVED · Exact experiment reduction
The centered experiment has the same record law with effective profiles

    E_j(x)=exp(imx) F_j(x).

Indeed the physical capture row v is the conjugate drive times the real survival envelope. U_m* v conjugates precisely the effective drive since its modulus is unchanged. Each rail CAR change a(f)→a(U_m f) preserves the relations and all quasifree contractions under the simultaneous state shift. Applied to the absolutely convergent creation sums of 2309A it transports the success operators and the failure square root by functional calculus. Thus the flags, the independent blanks and all retained clicks have the same probabilities. This argument uses the one-particle automorphism and needs no global Fock implementer for the sea. Equality conditional on each common prefix proves equality for adaptive schedules with the same predictable nuisance rules. The sign is fixed by the positive synthesis convention.

The relative density retains, for example, every time-bin probability and the full distribution of relative frequency after zero extension of the gated pair to the two lines and Fourier measurement. Indeed the joint Fourier distribution translates by (m,m), which cancels in the difference. This statement uses bounded spectral events and asserts no derivative domain for a sharply gated state.

## EG2323C · PROVED · No external phase reference
Suppose both rails allow phase ramps near unity, either both phase-only or both complex with slack. The centered profiles have the same type with Lipschitz caps enlarged by W times the modulus ceiling. Hence 2322 gives relative risk at most n^(−β) up to logs. Restriction to m=0 supplies the matching power. Reporting the same estimate in the laboratory costs at most another O(w), since ||V_m−1||≤2|m| on the unit aperture. Conversely take two worlds with m=0 and m=d=min(w,d₀), F_j=exp(−imx) on both rails, identical relative pure source and nominal gains. Choose fixed d₀>0 small enough for the slope caps and d₀≤1. The entire adaptive experiments coincide by B.

For a concrete relative source use the centered [2310 E](../phase-2310-thermal-inverse/LAW.md) product g⊗g. Each line has spectral density 2a exp(−2aω) on ω>0 by the Laplace integral, a=1/10. The pair moment is 1/a²=100 and transmission is (2 arctan(5)/π)²>1/2. The Schmidt sum is one. For the normalized gated product let S=x₁+x₂ with its time density and S' an independent copy. The squared half trace distance of the pure laboratory states is

    1−|E exp(idS)|² = E[1−cos(d(S−S'))] ≥ (4/π²)d² Var(S).

The first equality follows by diagonalizing the difference on the two-vector span, and the bound by |d(S−S')|≤2 and the sine chord inequality. Variance is positive by the continuous nondegenerate density. The triangle inequality forces worst expected loss at least half this distance for any sample size. Combining both lower bounds gives laboratory minimax order

    max(n^(−β), min(w,1))

up to logs and fixed constants, including shrinking w. With a fixed nonzero interval the laboratory target is inconsistent. The statement concerns this apparatus and nuisance class only.

## EG2323D · PROVED · One phase-calibrated rail
Now take the separate shape classes with F₁ positive real and F₂ either positive real or unit modulus. The first amplitude can be unknown. On the thermometer rail choose the two anchors of 2322B ordered with x in the first strictly above y in the second, at fixed separation small enough that 2W(x−y)≤π/2 on their supports. Shrink radii further for the determinant argument with the enlarged Lipschitz bound. First estimate temperature as in 2322. For a candidate edge r in [−w,w], include exp(−ir(x−y)) in the cross kernel of that thermometer. The imaginary part before gain averaging is

    ∫ a₁(x)a₂(y) F₁(x)F₁(y) R(t,θ,x−y) sin((m−r)(x−y)) dx dy.

For every candidate temperature t the ratio R in 2322B is real and uniformly positive. Hence the sign is that of m−r and the absolute value is between positive constant multiples of |m−r| by separation, amplitude floor and the sine chord bound. The 2322C stopped monomial scores evaluate this expression uniformly without additional settings beyond increasing the polynomial degree constant. Indeed the two new phase exponentials combine with the real exponentials, still with bounded arguments and uniformly summable Taylor coefficients. Use the original diagonal stop, unchanged by this off-diagonal test. Minimize the absolute estimated imaginary part on an interval mesh of spacing ≤1/n at the fitted temperature. The same prefix concentration and lower bound on integrated gain give |m̂−m|=O(n^−1/2) up to logs, with failure O(n^−8). This relies on a common edge and the positive real first profile. A constant unknown phase on that rail cancels too.

## EG2323E · PROVED · Transfer with the residual phase
Multiply every subsequent command by exp(−im̂x), reducing its fixed scale to fit the derivative cap. In centered coordinates the remaining profiles are F_j exp(iδx), δ=m−m̂. Their modulus is exactly unchanged, so the survival exponent is unchanged for every such command. For a phase-only rail the effective profile remains in the enlarged phase class. For an amplitude rail use the unrotated G and real pilots of [2320](../phase-2320-drift-calibration/LAW.md). In low rank-one queries the kernel acquires exp(iδ(x−y)), which differs from one by O(|δ|) uniformly. All local anchor, ratio and monitor bias estimates of 2322D therefore hold with Δ+|δ|.

For clarity, in the dark high queries the relative error e of 2320C is replaced by e'=(1+e)exp(−iδx)−1. It differs by O(|δ|) in sup norm and still meets the pilot L² bound. The dark variance proof is unchanged. At zero strength the normalized cross moment changes by O(|δ|) per coefficient by contraction, since both unscaled window vectors have norm O(√ℓ), their changes O(|δ|√ℓ), and the denominator is ℓ. Thus signed reflection of coefficients may still target the unrotated real residual. The additional errors obey precisely the synthesis, slope and directional bounds in 2322D. The final signal legs retain unit phase factors differing from one by O(|δ|), costing that order per normalized entry by bounded probe height up to logs. This fits the 2321G calibration allowance. The actual inverse still acts on the centered sea.

Consequently both relative and laboratory targets have the nominal separate-shape exponent β. For the laboratory output conjugate by V_m̂, costing O(|δ|) more by the aperture bound. The m=0 slice proves sharpness. Temperature remains unknown on the compact positive interval. The result does not identify independent edges from a single reference or cover an unknown time-dependent reference phase.

## EG2323F · NUMERICAL · Checks
[Control](checks/control.py) checks the sign, relative-frequency invariance and pure-state separation in finite exact cycles only. No finite cycle establishes the line theorem. Independent proof and novelty audits remain open.
