# When preparation alone attains the finite-copy minimax radius
## Record check
[Design](DESIGN.md), [screen](bibliography/), [WS1926A–D](../phase-1926-window-spectrum/LAW.md), [WM1925A–C](../phase-1925-window-mass/LAW.md). Use the ideal half-line Fourier model with x=ET/ℏ, dimensionless energy H, unit aperture K and Q=K* K. The class consists of all normalized states with energy at most x and capture at least α, 0<α≤A(x). Risk is trace distance, half trace norm. No preservation of a separate reference is required. Write m for the minimum retained mass, y=x/m, so α=m A(y).

## PR1927A · PROVED · Only one positive direction
For 0<y≤1/100 write β=A′(y), a=A(y)−βy>0 and let g_y be the unit optimizer in WS1926A. Then as quadratic forms on the finite-energy domain

    Q−βH ≤ a |g_y⟩⟨g_y|.

To see this, remove the constant time mode of the aperture by the orthogonal projection P onto constants. For e_u(t)=exp(−iut), the squared norm of (I−P)e_u is at most u²/12 by subtracting one and integrating t². On energies up to six the operator (I−P)K H^(−1/2) has squared Hilbert–Schmidt norm at most ∫₀⁶ u du/(24π)=3/(4π). Above six its squared operator norm is at most 1/6 by Plancherel. The squared norm on the whole domain is bounded by the sum by Schwarz on the two input components. The weighted kernel initially on energies away from zero therefore extends boundedly. Applying it to H^(1/2)f gives (I−P)Kf by truncation.

By concavity and the certified bounds of WS1926D,

    β ≥ (A(1)−A(y))/(1−y) ≥ 1/2−15293/10⁶ > 3/(4π)+1/6.

Thus the form is nonpositive on ker(PK), of codimension at most one. The optimizing vector solves (Q−βH)g_y=a g_y on the operator domain by WS1926A. Any positive form vector perpendicular to it would produce a two-dimensional positive subspace meeting ker(PK), impossible. Splitting along g_y proves the claim. The cutoff 1/100 is sufficient and not asserted maximal.

## PR1927B · PROVED · Exact risk before collecting data
When y≤1/100 every admissible ρ satisfies

    a ⟨g_y,ρ g_y⟩ ≥ Tr Qρ − β Tr Hρ ≥ α−βx = ma.

The pure estimate |g_y⟩⟨g_y| is therefore within √(1−m) by the projection estimate of ET1924A. It is independent of the record. By WM1925B even a collective measurement cannot lower the supremum below this. Hence for every finite N, including zero by ignoring copies,

    M_N = R_N = √(1−m)

for both the unrestricted and ideal window experiments. Here M_N measures distance to the mean output, R_N the expected distance. This equality of worst risks does not say that individual states give identical likelihoods or that the constant rule is pointwise optimal.

For 0<x≤1/100 the condition is equivalent to α≥100x A(1/100), because p A(x/p) has derivative A(x/p)−(x/p)A′(x/p)>0. In particular α≥1.5293 x suffices when feasible. Below the exact threshold m<100x, so both risks lie between √(1−100x) and one even without a matched upper construction. The unknown additive risk gap is then at most 1−√(1−100x).

## PR1927C · PROVED · The approach to maximal capture
Set L=log(1/x), γ=α/A(x), d=(1−γ)L. If γ→1 as x→0 then for γ<1

    −log m = (1+o(1)) d.

Indeed put F(L)=2π A(x)/x. WS1926B gives F(L)=L+log L+1+C+o(1). Moreover F′(L)→1. This last assertion needs a derivative argument: F′(L)=2π[A(x)−xA′(x)]/x. For fixed h>0 concavity bounds this derivative below by [F(L+h)−F(L)]/(exp(h)−1) and above by [F(L)−F(L−h)]/(1−exp(−h)). These follow by bounding A′ between the two chord slopes at x exp(±h). Taking L to infinity first and h to zero second proves the claim without differentiating the remainder.

With U=log(m/x), F(U)=γ F(L) diverges, which implies U→∞ since A≤1. Integrating F′ on [U,L] yields the displayed equivalent even when d tends to zero. Thus y tends to zero and B applies eventually. At γ=1 the radius is identically zero. For all finite sample schedules, even growing ones, the consequences are

- If d→0 through positive values, risk is asymptotic to √d.
- If d→b in (0,∞), risk tends to √(1−exp(−b)).
- If d→∞, risk tends to one. This last conclusion also holds without γ→1, since bounded −log m along any subsequence would force d bounded by the same derivative estimate.

These are statements about the preparation class as it changes with x. For example maintaining a limiting radius 1/2 requires d→log(4/3), using the same implications on subsequences. A fixed positive capture fraction below one is insufficient.

## PR1927D · NUMERICAL · Certificate checks
[Exact script](checks/control.py), [output](experiments/control.txt) check the inherited slope margin using π>3 and give a rational log enclosure for the half-radius transition. For x=1/100000 and α=2x the threshold is met. At p=1/100 the inherited upper bound on A(1/1000) gives p A(x/p)<α. At p=1/2 use the WS1926D trial with a=1/650000 and its logarithm routine to show p A(x/p)>α. Thus the exact common risk lies strictly between √(1/2) and √(99/100). This broad bracket is a feasibility control, not an experimental prediction.

The first trial a=1/600000 failed the energy check since log(600001) exceeds 13. It was replaced after inspection by a=1/650000. Both use the same trial family.
