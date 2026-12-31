# CLOSED · The pole limit for the four-cycle receiver

## Record check

[Design](DESIGN.md), [sources](bibliography/), [RCD1–3](../phase-117-rotating-capture/FINAL-MEMO.md), [UCR1–2](../phase-116-uncertain-register/FINAL-MEMO.md). Test exact nominal capture with intensity 0.99, scalar reference damping 1/400, peak Euclidean drive 32 and dimensionless internal Hamiltonian norm cap K. The same controller can subsequently operate under UCR1 damping uncertainty. The optimality statements refer only to the nominal target.

## PLC1 · NUMERICAL · Certified feasible and excluded pole times

Let τ be the physical response time divided by aperture duration T. Each left value is feasible and each right value is excluded, as is every larger value by convexity of the peak as a function of τ and feasibility at zero. [Exact replay](checks/) and [receipt](experiments/).

| K | Feasible τ | Excluded τ | Failure point x | Minimum pole frequency at reference scale, GHz |
|---|---:|---:|---:|---:|
| 0 | 0.2252 | 0.2262 | 7/64 | 35.185–35.342 |
| 16 | 0.4614 | 0.4633 | 3/128 | 17.178–17.250 |
| 64 | 0.4672 | 0.4692 | 1/64 | 16.962–17.036 |
| unrestricted | 0.4672 | 0.4692 | 1/64 | 16.962–17.036 |

The unrestricted row is a post-design control. The code sets K=8000 because Q≤I and Q≥0.0075 I by SWR1, so |w|≤8π/0.0075<8000. No larger cap can help. The power to rotate costs an additional physical angular rate K/T. For example K=16 costs up to 16/T and already attains within two percent of the unrestricted pole-time limit. At fixed T the zero-rotation and K=64 feasible times are 225.2 and 467.2 times the previous sufficient T/1000 choice. They are not speedups of the electronic experiment.

## PLC2 · PROVED · Validation method

Put λ=0.99, γ=1/400, θ=8πx, r=2 sqrt(λ) sin(πx). For integer k define

    J_k = (exp(−γ(1−x)) − exp(2πikx))/(−γ+2πik).

This is the integral from x to 1 of exp(−γ(s−x)) exp(2πiks). In the rotating basis the half trace q of Q and its traceless components z=(A−D)/2+iB are

    q=exp(−γ(1−x))−λ(J_0−Re J_1),
    z=λ exp(−2iθ) [(J_7+J_9)/2−J_8].

Indeed the outer product of the target column has half trace λ(1−cos(2πx)) and complex traceless part equal to that half trace times exp(2iθ). Insert in SWR1 and rotate. The program evaluates these formulas at dyadic midpoints and inflates them before using RCD2.

For cell half-width h, enclose sine and cosine by midpoint values plus [−πh,πh]. The ambient matrix derivative has norm at most γ+4 sup_cell sin²(πx) by Q'=γQ+RR*. The change due to rotating the midpoint matrix is bounded by 2 θ' |z_mid| h since the scalar part is invariant. Adding these bounds times the appropriate distances encloses every entry. If positivity of D and Δ cannot yet be certified the cell is split. A feasible cell requires the interval upper bound of the squared drive to be at most 1024. Exclusion requires a midpoint lower bound strictly above 1024, including a neighborhood by continuity. Recursion covers the entire closed interval for feasibility. No sampled maximum is substituted.

The Python verifier represents closed intervals by integer endpoints scaled by 10²⁰. Products and positive reciprocals round outward by integer floor and ceiling. Square roots use integer roots with one upper unit. Machin's identity and alternating arctangent sums enclose π. Midpoint trig uses degree 40 at arguments of modulus at most π. The only exponential used has nonpositive argument. In both cases the remainder is at most 4^41/41! below one unit. Powers generate higher harmonics. The bisection is on integer ten-thousandths with endpoint certificates. Reference conversions use exact SI constants as in [TRF3](../phase-115-thermal-rate-floor/FINAL-MEMO.md), Θ=300 mK and T=h_P/(8 k_B Θ), with pole frequency 1/(2πτT).

## What is actually priced

The UCR2 drive derivative bound 7600 continues to hold for the coupling β since removing transverse velocity cannot increase its speed. The pole constrains the relation between β and command u. It does not bound command slew, digital sample rate, timing jitter or the bandwidth of H. In particular a 17 GHz pole can accompany an input command with substantial components above that frequency. The 5 GHz reference generator cannot be equated to such a pole. The earlier sufficient 7.95 THz scale was not a physical lower bound. Next test sampled control and identify whether the continuous improvement survives a finite update clock.
