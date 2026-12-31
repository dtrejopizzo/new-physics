# From a local information deficit to finite signals
## Record check
[Protocol](DESIGN.md), [screen](bibliography/), [resolvent identity](../phase-1828-entropy-curvature/CURVATURE.md), [attainment](../phase-1831-hybrid-saturation/SATURATION.md), [recovery](../phase-1832-record-recovery/RECOVERY.md). Priority OPEN.

## FE1953A · PROVED · Symmetric experiment
On any unital von Neumann inclusion N⊂M with faithful normal state s on M take finitely many centered normal Hermitian directions −s≤ℓ_i≤s. Store through N with free classical labels and d quantum levels as in 1831. After i is disclosed use a fixed classical decoder E_i (notation includes storage). No dependence on the unknown sign. For 0<u<1 let J(u) sum over i the equal-sign average of D(s±uℓ_i || s) in nats. This is the sum of binary Holevo informations, not an attainable success probability. Let H(u) be the same sum after E_i, and G=J−H. Divide all sums by the direction count for a uniform random question.

Write K for total entropy curvature and F for the actual summed Fisher information at zero. Then J(u)≥u²K/2. Indeed in EC1828A after factoring out u² each resolvent supremum is convex in signed amplitude (supremum of affine functions). Average opposite signs and integrate. Domination gives finite entropy. On each output the signed density z relative to baseline lies in [−1,1]. Integrate the even function

    j(x) = ((1+x)log(1+x)+(1−x)log(1−x))/2
         = Σ_{n≥1} x^{2n}/(2n(2n−1))

at x=uz, by integrating the geometric series for j'' twice. Since F sums the second moments,

    u²F/2 ≤ H(u) ≤ u²F/2 + u⁴F/(12(1−u²)).

## FE1953B · PROVED · Convex loss
For every fixed procedure G is convex, even and zero at zero. Here are details avoiding a trace assumption. For a mixture m=Σ p_j r_j on one affine segment, Donald's identity reads

    Σ p_j D(r_j || s) = D(m || s) + Σ p_j D(r_j || m).

For completeness use the standard Connes cocycle chain rule and relative modular definition of Araki entropy. For comparable faithful states a,b, i times the derivative at zero of a([Db:Da]_t) equals D(a||b), since the scalar function is the characteristic function of log Δ_{b,a} in the vector of a. Its positive log part is integrable by first moment of Δ equal to one, its negative part by finite entropy from domination. Thus the norm of the cocycle increment on that vector is o(√|t|) by dominated convergence on 2(1−cos(tx))/|t|, also for its adjoint. Expand [Ds:Dr_j]_t as [Ds:Dm]_t [Dm:Dr_j]_t. The product of increments in r_j is o(|t|) by Cauchy–Schwarz and r_j≤const m for the first adjoint increment. Sum before differentiating the first factor to obtain the identity. All states on a compact interior segment are comparable, also on output after restricting to baseline support. Subtract the output identity and use entropy data processing on each last term. This proves convexity of each signed loss, hence of the average. In particular G(u)≥u G(v)/v for 0<v≤u.

## FE1953C · PROVED · Uniform lower bound
Let g=K−F≥0 by data processing at zero. If g>0 choose v=u√(g/K). Then Fv²≤g(1−v²) because F+g=K. A and B imply

    G(u) ≥ (5/12) u² g √(g/K).

For g=0 take the right side zero. In particular the same lower bound holds for the infimum over procedures replacing F by its supremum, even when a different procedure is designed at each amplitude. Freeze it for the interpolation. The constant and exponent are not claimed optimal.

## FE1953D · PROVED · Exact zero
For a fixed procedure g=0 forces equality direction by direction. Apply RR1832A to each complete classical channel separately with a singleton list (equivalently store its classical posterior z, a standard Borel statistic retaining F). Its curvature loss is zero, so the reference and velocity have a common recovery for that direction. Linearity recovers both finite states, hence G=0 by data processing both ways. Coarsening to z cannot improve information. Conversely C gives g=0 from any one interior zero. For the optimized problem 1831 gives Fisher attainment, so zero infimum is attained at every amplitude by the same procedure exactly under its saturation conditions. This does not assert a common recovery from different final decoders without knowing i.

## FE1953E · NUMERICAL · Controls
[Exact checks](checks/control.py) take a fair two-point baseline with score ±1 and independent flagged erasure probability g. Then K=1, F=1−g and G=g j(u) by direct conditioning. The script tests the interpolation inequality and squared lower bound against the first positive series term, including both endpoints in g. This example has linear loss and cannot establish sharpness.
