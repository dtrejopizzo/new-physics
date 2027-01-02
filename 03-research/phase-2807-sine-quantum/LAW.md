# Quantum minimax obstruction for two sine modes
## Record check
[Screen](bibliography/), [signed law](../phase-2806-sine-sea/LAW.md), [block score](../phase-2805-carrier-envelope/LAW.md), [conditional information](../phase-2778-paid-visibility/LAW.md). Reopen 2806-7. Pilot path, spectral subinterval and risk threshold selected after exploration. The truncated matrix lost positivity near the far cutoff, so use scalar bounds there. An initial trace cap based on the smaller endpoint was invalid. Replacing it by the larger endpoint raised two rounded pilot caps by one millionth each. Only the corrected replay is retained as evidence.

## SQ2807A · CONDITIONAL · Experiment
Keep SS2806A's sharp independent preparations, shot counts, exact rows and classical adaptive choices. Allow the entire two-mode output on each informative trial. Include arbitrary joint measurements, quantum storage, and parameter-independent instruments producing feedback and residual quantum systems. Inputs and carrier settings remain classical commands. Exclude coherent queries across preparations and access to discarded ports.

## SQ2807B · PROVED · Pilot curvature
Use SS2806B notation t,d,A,M,p₁, with W the real two-by-two overlap. Put D=det M, e=.16d². The unnormalized one-particle midpoint block is B=M−(D−e)I by the two endpoint determinants. Its change is imaginary skew Hermitian with eigenvalues ±.4dy. By CE2805F's Pauli score calculation the full information is

    I(y)=(.64d²/p₁)/(1−r y²),    r=e/det B ≤1.

Positivity at the endpoints gives the inequality. Zero contrast gives zero information. For Tr M below .5, det B increases upon increasing M at fixed e, since its eigenvalue factors are λ_i(1−λ_j)+e and the product equals D det(I−M)+e(Tr M−2D)+e². Each term is nondecreasing in each eigenvalue up to .5. Also

    det B = D(1−Tr M)+D²+e p₁−e² ≥ D(1−Tr M)+e p₁

because D≥e.

## SQ2807C · PROVED · Truncated sea
Use SS2806D's carrier intervals. For right endpoints in (8,17) retain the [right endpoint,40] spectral integral A₀. This is a positive subintegral at every carrier in the cell. Full sea trace at carrier ≥8 is below .25: on u≥8 bound the two SS2806C densities by 4(kπ)²/(π u⁴(1−(kπ/8)²)²) and integrate using π<22/7. Thus Tr M≤.8·.25+.4·.25<.5. The off-diagonal density up to a fixed sign follows by multiplying centered sine transforms and is

    4π sin(u)/((π²−u²)(4π²−u²)).

Use the same midpoint bins for all three entries. Each entry has second derivative bounded by 1/(2π) by the double integral. Thus entry error is below .000003 for length ≤32, including SS2806C arithmetic (sine via shifted cosine, arguments below 40 in modulus). Subtract .00001 I from the computed integral. Row-sum control puts this matrix below A₀. The replay checks positivity. Use a,b for its diagonals and c for absolute off-diagonal, s=a+b.

## SQ2807D · PROVED · Matrix certificate
For that lower matrix the corresponding D is at least e+f, where

    f=.32 u+.64(ab−c²),
    u ≤ b||row₁ W||²+a||row₂ W||²−2c|row₁ W·row₂ W|.

Choose u as the smaller endpoint value minus .00002s with downward rounding. Indeed each cross form for a fixed sign is positive with norm ≤s. Its interpolation loss is ≤sΔ/4 and the row interpolation perturbation costs below .000007s by SS2806D. Take the minimum over both signs. One can always replace negative f by zero. Bound the truncated midpoint trace above by .8s plus .4 times the larger endpoint squared norm padded by .00001. Denote this bound by T. With m the SS2806B lower mass for the lower matrix (using l=s), B and C give

    r ≤ min(1, e/((e+f)(1−T)+em)).

The fraction increases in e, so insert the upper d. Outside this region use r≤1. Up to carrier 8 use l=.05 by the checked truncated trace at 8. Beyond the grid use CE2805D. All mass bounds use the slack in SS2806D.

## SQ2807E · NUMERICAL · Information envelope
[Integer replay](checks/control.py) gives upper information at |y|=0,.19,.64,.74 respectively of .026245,.026903,.036479,.042098. The replay uses Q=10¹⁵ for matrix entries, lower rounding for m,f, upper for T,r and final information. Since B's formula is increasing and convex in y², chords between these bounds dominate throughout their respective intervals, uniformly over carrier.

## SQ2807F · PROVED · Adaptive biased inference
Use v=.8, z=−.28x. For radius u=|x| let J(u) be 39600·.52² times the first chord at (.52u)² plus 50400·.28² times the last chord at (.64+.28u)². This bounds path information since targets and pilots have those absolute slope factors and at most those arguments. As in PV2778E, conditional on each classical history, attaching a fresh product state adds its score information (sum of centered scores). A parameter-independent instrument cannot increase the joint information. In the classical-quantum output the score splits into classical and mean conditional costs by block diagonality. Iteration with the fixed remaining shot counts gives the same bound for arbitrary feedback order and final measurement. Equivalently keep a budget equal to the sum of remaining per-shot bounds on each branch. Classical continuous outcomes use integration of the conditional costs. All output expectations of bounded estimators are differentiable by multilinearity in the finite sequence of affine input states, with bounded coefficient norms for arbitrary carrier choices.

For any clipped estimator choose the direction from zero in which its oriented initial bias is nonpositive (reflect both estimate and parameter if necessary). Under uniform risk R, negative oriented bias g obeys

    g' ≥ 1−√(J(u)(R−g²)).

Starting from lower bound zero, use J at each step's right endpoint and the previous lower g in the square root. A strictly positive resulting speed prevents any decrease below that lower g by continuity. Integrate over the step and round down. This is a one-sided comparison, independent of discretization accuracy.

## SQ2807G · NO-GO · Decision
At R=.002060, step .0001, the [output](experiments/control.txt) exceeds √R after 3362 steps, before .35. Every speed was strictly positive. Continuity of the finite unrounded comparisons with strict slack (the integer square root plus one rounds strictly upward) excludes a neighborhood above R as well. Thus even collective quantum analysis cannot meet .002028031 in A. This result concerns the specified comparison threshold. It leaves open the optimal allocation and the larger class of derivative-constrained planes.
