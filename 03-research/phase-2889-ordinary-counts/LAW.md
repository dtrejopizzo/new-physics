# Trading capture settings for ordinary counters
## Record check
[Design](DESIGN.md), [screen](bibliography/), [control model](../phase-2888-two-settings/LAW.md), [target effects](../phase-2887-null-routing/LAW.md). Reopen 2888-7 by requiring rank-one click effects without ancillary output ports.

## OC2889A · CONDITIONAL · Interface
Keep NR2887A and TS2888A. Let D=F_D, V₀=F₀, and F₊−F₋=dP with d=√(UV), U=.005, V=.19. P is a transverse Pauli matrix perpendicular to the sea axis. Thus tr(PD)=tr(PV₀)=0 by the effect formulas, since B*B is diagonal and B P B*=dP. Each setting is one fixed list of capture rows, followed by occupation counting only. A classical decoder receives the setting and null or click index and emits one of four words. Simulated double labels are classical outputs, not actual two-electron events. The known leakage is included.

## OC2889B · PROVED · Two settings, two ports
Choose a fair sign σ and write h for a null decoding probability. Set

    l=√det D,   T=I−D−V₀/h,   r=[d+(1−h)l]/(2−h),
    Dσ=D+σlP,   Tσ=T−σrP.

For any positive two-by-two matrix J orthogonal to P in trace, det(J+cP)=det J−c² by adj J=(tr J)I−J. The Dσ are therefore positive of rank at most one. Choose h in [.207,.2073] with det T=r² as proved in C. Then Tσ also have rank one and are positive. Factor each as one row outer product. Their sum has trace 2−tr(V₀)/h below .195, hence is a contraction.

On the first click emit D's label, on the second emit −σ. On a null emit vacuum with probability h, otherwise σ. The average double and vacuum effects are D and h(I−D−T)=V₀. The signed difference of the single effects is [−(1−h)l+(2−h)r]P=dP. Normalization recovers both single effects exactly.

## OC2889C · PROVED · Existence with leakage
Use ε=10⁻⁹. By TS2888C the operator errors of D and V₀ are at most ε and 3ε respectively. In particular l²≤ε(aV+ε), a=.79. T differs in norm by less than 16ε from the diagonal with entries 1−.205/h and .8499−.1701/h. These entries increase with h and are positive even after subtracting the error. Bound the determinant by the products after adding or subtracting that error by eigenvalue monotonicity. The [rational certificate](checks/control.py) shows det T−r² negative at .207 and positive at .2073 and verifies the trace cap throughout. Continuity supplies a root for the actual target. Bisection can specify one to arbitrary accuracy. Exact reproduction assumes exact coefficients. The fixed-capture obstruction NR2887C proves that two settings are minimal.

## OC2889D · PROVED · One counter, at most three settings
Post-design extension. Change phase so P has off-diagonal entries one. Then D₁₂=Y is purely imaginary. In order D,0,+,− the off-diagonals are Y,Y,d/2−Y,−d/2−Y. Use τ=.195. For each binary setting a weighted click matrix J of rank one is implemented with probability tr J/τ and physical click effect J divided by that probability. Use the following settings in one preselected distribution.

1. If Y≠0 set L=D₁₁ and J=2[[L,Y],[conj(Y),|Y|²/L]]. Positivity of D implies L>0. On click emit D or 0 with equal probability, on null emit + or − equally. This accounts for the four imaginary terms. Since L≥a E₂₂, |Y|²≤UV ε E₂₂ and L≤ε, the setting weight is below 11ε. Omit it when Y=0.
2. With probability g=d/(2√(uv)), u=.055,v=.14, use physical click row (√u,−√v). On click emit −, on null emit +. This accounts for the real transverse terms. The weight lies between .1756 and .1757.
3. With the remaining probability b use a click on the second orbital with intensity τ. After subtracting the first two settings' weighted effects from the target, denote the diagonal entries for label i by n_i,z_i. Decode null by probabilities n_i/b and click by [n_i+(z_i−n_i)/τ]/b.

Both probability lists sum to one by completeness. Nonnegativity is checked in E. The first row of this list for the double label has n_D=0 when the first setting is used, and n_D=L otherwise. Thus the decoder is valid even at zero leakage.

## OC2889E · NUMERICAL · Margins
Before leakage and setting 1, take the diagonal pairs (.0,.1501), (.205,.1701), and twice (.3975,.3399). Subtract the setting 2 contributions g(1−u,1−v) for + and g(u,v) for −. At both endpoints of the g bracket all nominal non-double null numerators exceed .2 and all click numerators exceed .012. Interpolation covers the interval. Each residual diagonal changes by at most 14ε by C and the setting 1 weight. Thus each click numerator changes by less than 10⁻⁶. See [output](experiments/control.txt).

## OC2889F · PROVED · Counter-setting minimum
With one ordinary counter each setting contributes only the identity and one fixed click effect to the real span of simulable effects. If Y≠0, the four target effects span dimension four: their sum gives I, the signed difference gives P, D+V₀ gives a nonscalar diagonal matrix since B*B is nonscalar, and D supplies the imaginary direction. Thus three settings are necessary and sufficient. When Y=0 the two-setting construction D (steps 2 and 3) and NR2887C give minimum two. This criterion does not infer exact nonzero leakage coherence from a norm upper bound.

## OC2889G · PROVED · Control transfer
For every setting stack the rank-one rows, padding a zero spectator coefficient as in TS2888D. The squared operator norm is bounded by the signal trace .195. Hence the smooth dual restriction and inverse pole commands of TS2888D–F apply unchanged with command peak below 3 and slew below 53 in those normalized units. For a single row the same proof uses a scalar register, or an uncoupled second slot. The random selector and calibrated classical decoder have no priced latency here. Open next: replace exact target knowledge by a finite calibration budget and bound the resulting simulation error.
