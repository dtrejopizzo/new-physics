# Simultaneous localization of two adaptive axes
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FE2621](../phase-2621-feedback-envelope/LAW.md). Reopen 2621-3 and 2621-6 by charging oracle regret. Constants below were selected after exploration. A degree-64 Bernstein certificate for weight .844 failed. We use degree 512 and .842. Priority open.

## JL2622A · CONDITIONAL · Access
Keep FE2621A and the history mixture of [FA2619C](../phase-2619-finite-alignment/LAW.md). Condition on current reverse flags and forward sign but not on the first reverse sign. The latter is summed with its likelihood explicitly. Axes at fixed histories are constants in differentiation. Information units are v⁴ per forward hit.

## JL2622B · PROVED · Regret
For each possible signed first reverse axis e, let u be the forward peak, T its positive quarter turn, x=e·u, y=e·T. Write a=.08, D=1+ax, B=a(e+u), E=D²−|B|², r=B/D, H=Id−rrᵀ. Differentiate in d so u'=2T. For second axis f the oracle deficit in FE2621C including sign probability D/2 is

    D/(2v⁴) min_c (H⁻¹r'−cf)ᵀH(H⁻¹r'−cf).

Indeed the maximum directional information is r'ᵀH⁻¹r' and projecting in this metric yields the chosen binary information. Put L=D H⁻¹r'/(2a)=T−a(e+u)y(D−a)/E by multiplication. As the minimum eigenvalue of H is E/D², the deficit is at least

    (1/2) W sin²δ,   W=E|L|²/D³,   δ=arg L−arg f.

The factor one half now represents an artificial fair average over the two possible branches. Each branch may program a different f. The law of the earlier history remains unchanged.

## JL2622C · PROVED · Angular speed
Let t=1−x², b=a(D−a), h=−b(1+x), R=E−bt. In the rotating frame EL=(hy,R). Set M=h²t+R² and G=M+h R_x t−R(h_x t−hx), where subscripts denote polynomial derivatives and hx in the last term means h times x. Since x'=2y and y'=−2x, W=M/(ED³) and δ'=2G/M. On the full interval M>0, W≥.842, 0<G/M≤1.093 and the fair mean of G/M at x and −x is at least .928. For a reproducible polynomial certificate clear positive denominators and put x=2z−1. For each resulting polynomial Σp_j z^j all degree-512 Bernstein coefficients Σ_{j≤i}p_j choose(i,j)/choose(512,j) are positive by [control](checks/control.py). The identity follows by expanding z^j times (z+1−z)^(512−j). Local angular lifts suffice.

## JL2622D · NUMERICAL · Score certificates
Let z=sin²δ and g=δ'/2. For lower weight w, upper speed g₀, use F=B₀ sin(2δ)(1+z/2). The same rational certificate proves on [0,1]

    w−8B₀g₀(.5+2z)−4B₀²(1−z)(1+z/2)²/λ ≥ 0

for (w,g₀,B₀,λ)=(1,1,.011,.000513) and (.842,1.093,.009,.000413). Thus Wz+2F'−F²/λ ≥ 8B₀g. For the first axis take W=1 and δ chosen so sin²δ=x² and g=1. [Output](experiments/control.txt) uses rounded upper entries from [FE2621](../phase-2621-feedback-envelope/experiments/control.txt) for three through five hits and its two-hit ceiling.

## JL2622E · NO-GO · Joint charge
For earlier-history score S, periodic integration gives E F'=−E FS. Therefore E(2F'−F²/λ)≤λ E S² by completing the square. Write J for the binomial average of the normalized oracle ceilings and A=(N+12)max(q/196,qv⁴J/[2(1+5q)]) as in FE2621E. The two tests yield E x²≥.088−.000513 A and fair-branch E Wz≥.072(.928)−.000413 A. These are separate inequalities on the same history law. Adding their weighted losses needs no independence and does not partition the available information.

With binomial weights w_n subtract from J

    (w₁(1−a²)+.849 w₂)(.088−.000513 A)+w₂(.072×.928−.000413 A).

Multiply by 98v⁴/(1+5q) to obtain a price ratio upper bound. It is increasing and below one through 88599 preparations.

## JL2622F · PROVED · Scope
At 100000 this particular enclosure is between 1.004267 and 1.004268. It permits unrestricted collective measurements after three or more reverse hits and does not certify attainability. Finite minimax risk remains separate. Next charge the collective relaxation on those branches.
