# Signal-plane supply without prescribing a detector kernel
## Record check
[Screen](bibliography/), [port theorem](../phase-2796-port-supply/LAW.md), [statistical reduction](../phase-2788-capture-action/LAW.md), [input](../phase-2777-source-geometry/LAW.md). Reopen 2796-7. Spectral cut, prices and reported port grid selected after exploration. The physical derivative retraction in 2791 does not enter this moment calculation.

## CS2797A · CONDITIONAL · Access
Keep one passive static port of norm at most b, connected for the symmetric PS2796 clock with P=32, no extra field access. Allow arbitrary terminal contraction to any finite number of retained modes with vacuum completion, combined exterior Hilbert–Schmidt norm ≤l=.0000065, arbitrary joint readout, and independent banks per trial. Per-trial designs and commands may depend on past classical records. No within-shot switching, feedthrough, coherent feedback or label access. Allow separable static storage as in PS2796G. Drop the entire clamped-kernel approximation requirement.

Take the sharp temperature submodel of the PV2778 minimax family. Its lower bound also applies if the uncertainty set includes zero temperature, not necessarily to each positive temperature separately. On [0,1] let Q project onto the span of the two restricted profiles U,W of SG2777B. The covariance contrast Δ is their imaginary antisymmetric outer-product difference; hence |Δ|=dQ where d is the square root of their Gram determinant. This follows by writing the columns in an orthonormal basis, where the Gram is real by reflection and the antisymmetric area is the determinant of the real coefficient matrix.

## CS2797B · PROVED · Probe translations
Let R be the actual interior row operator and m=||RQ||²_HS. For each orthonormal basis vector of the plane translate its time reversal to [s,s+1] on the period P, 0≤s≤P−1. Passing each through PS2796's T and then V(1+s) yields the same output as R on the original vector, by the substitution r=1+s−t. Dropping the final contraction only increases the squared output. Integrate over s, extend the nonnegative T energy to a whole period, and apply Fourier orthogonality. Thus

    α m ≤ Σ a_k p_k,   α=31/32,

where a_k is the sum of squared normalized Fourier coefficients of the two time-reversed inputs and p_k=||T e_k||². The full-period extension is mathematical only. In particular Σ a_k=2 and a_k≤1/P by projection of the restricted Fourier mode. Time reversal permutes the frequency list. No receiver plane is fixed.

## CS2797C · PROVED · Spectral allocation
By PS2796B,G the p_k obey Σ −log(1−p_k)≤P b². Scalar maximization gives for any τ>0

    m ≤ min(2, [P b² τ + Σ Φτ(a_k)]/α),
    Φτ(a)=0 for a≤τ, otherwise a−τ−τ log(a/τ).

The relaxed allocation is tight for the scalar constraint when p_k=max(0,1−τ/a_k) with zero for zero weights and price chosen to exhaust the budget. For positive b this price exists by continuity and divergence at zero. No realizability of the diagonal allocation by a single passive generator is assumed.

## CS2797D · PROVED · Statistical consequence
The interior covariance difference after compression has trace norm ≤d m by factoring its sign on Q and applying Schatten Cauchy–Schwarz. The full-line contrast has rank at most two and norm ≤1. Each exterior cross term therefore costs ≤√2 l, and the quadratic term ≤l². CA2788C–E imply endpoint trace distance at most D=d m+2√2 l+l² and minimax squared error at least

    1 / [23800 D + π²/.35²].

This uses 100000 trials, including any pilots, visibility .8 and bias −.32x on the chosen nuisance path. Different commands are covered by the same conditional information bound. This reduction may lose information about background noise and the sign structure of Δ.

## CS2797E · NUMERICAL · Infinite frequency check
The [replay](checks/control.py) uses centered y=2t−1 and SG2777's two degree-70 profiles with uniform error below 10⁻¹⁹. For overlap vector v_k against the unnormalized exponential, a_k=v_k* Gram⁻¹ v_k /32. The common centering phase cancels. The Gram lower bound .049 follows by row sums. For |k|≤1024 expand exp(−iπky/32) through degree 400. Integrating termwise gives the code's parity signs and denominators i+j+1; odd total powers vanish. The remainder is ≤101^401/401!<10⁻²⁰. Machin arctangents give π error below 3000·10⁻⁹⁰. Rounding each scaled series recurrence contributes at most exp(101)·10⁻⁹⁰ per step before multiplication by the profile coefficient sum below 2000. The small error in the angle changes the exact exponential by at most the angle error. Hence each overlap error is below 10⁻¹⁷. Gram errors are below 10⁻¹⁷ per entry by the profile bound and unit input norms. Using the inverse difference identity with inverse norms below 21 and overlap norms below 2 gives weight error below 10⁻¹². The replay adds two grid units after truncation.

For omitted frequencies |ω|>200, integrate twice by parts. Each time profile has supremum below 1.5, first derivative below 11 and second below 110 by Cauchy–Schwarz on the incident band [.05,2.05] with multipliers (2πν)^j. Thus each overlap is at most (3+132/200)/200. The resulting weights lie below .00069, the smallest tested price, so **every omitted dual penalty is zero**. Apply PS2796E's downward logarithms to the increasing penalty at upper weights. All numerical comparisons are rational.

## CS2797F · NO-GO · Weak ports
[Bounds](experiments/control.txt) exclude risk .002035 for all b≤.43, since even at .43 risk exceeds .002080. At .44 the tested floor is only .002014007. These points do not identify a sharp transition. This is a receiver-independent exclusion within A, with no restriction on static storage dimension.

## CS2797G · OPEN · Nominal port
At b=3.5 the detector captures at most 1.7921 of the two units of projected mass, but the resulting risk floor is only .000207486. This does not exclude the requested risk or contradict the fixed-response obstruction. Next bound the information using the compressed background jointly with Δ, testing whether replacing the signed contrast by its trace norm was decisive. No claim of priority or universal closure.
