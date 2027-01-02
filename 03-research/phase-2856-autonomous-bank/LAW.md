# Triggered harmonic synthesis and its hidden bandwidth
## Record check
[Design](DESIGN.md), [screen](bibliography/), [timing](../phase-2855-thermal-clock/LAW.md), [table](../phase-2854-uniform-clock/LAW.md), [transfer](../phase-2851-filtered-drive/LAW.md). Reopen 2855-7 by replacing sequential playback with a free rotation bank. The mode count was chosen after inspecting the variation bound.

## AB2856A · CONDITIONAL · Access
Use UC2854 without knot skew. Retain the common shift, gain, pole, other errors and CS2848 allocation. Assume synchronized preloaded classical oscillators, exact rotations and summation and a single triggered envelope. All timing below is relative to that trigger. No phase diffusion, back action or claim that the envelope and other controls have been fabricated. This replaces the command channel only.

## AB2856B · NO-GO · Exact compact output
For finite constant matrices the output C exp(tA)x is real analytic. Vanishing on any open guard forces identical zero by analytic continuation. It cannot exactly emit the nonzero compact table. Permit a slow envelope and charge an approximation instead.

## AB2856C · PROVED · Positive approximation
Extend the UC2854 rounded four-vector u periodically with period P=4 on [−1.5,2.5], zero off [−1/160,1] in that cell. Write V for total variation of its derivative including jumps. The cubic derivative lies on a quadratic Bernstein curve. Its length is at most its control polygon length by integrating the norm of the first differences weighted by twice the linear Bernstein basis. Concatenate derivative polygons with zero at both ends to include all jumps.

Set N=120000. With normalized period measure use the kernel

    K(s)=|Σ_{j=1}^N a_j exp(2πijs/P)|²,
    a_j=√(2/(N+1)) sin(πj/(N+1)).

The squared coefficients sum to one by the geometric sum of doubled angles. Their adjacent product sum is cos(π/(N+1)) by multiplying the sine recurrence with zero endpoints by a_j and summing. Hence K has mass one and that first cosine moment. For |s|≤P/2, 1−cos(2πs/P)≥8s²/P² by the sine chord. Thus its second moment is ≤P²π²/[16(N+1)²]=M. Convolution preserves both sup and Lipschitz bounds. The integrated norm of u(t+s)+u(t−s)−2u(t) is ≤Vs² since it integrates over length |s| a derivative difference whose L¹ norm is ≤V|s| by integrating the variation measure. Evenness gives ordinary period L¹ error ≤VM/2.

## AB2856D · PROVED · Gate and storage
Use unit gain on [−.5,1.5], linear ramps to zero at the two cell ends, zero elsewhere. Multiplying the approximation by this gate cannot increase its error against the isolated target. On either ramp circular distance to the support is ≥.49, so smoothed amplitude there is ≤31M/.49² by the second moment. The gate can use a single elapsed-time integrator with clipped linear output. It is not strictly bandlimited.

For each real component store DC and sine and cosine amplitudes through N−1, defined by the usual period averages of K*u against 1 and twice the corresponding trigonometric functions. Round each to the nearest multiple of 2⁻⁴⁸. Absolute coefficients ≤62 fit signed 56-bit words. Actual oscillator generation uses one unit rotation initialized at (1,0) per harmonic at the gate start, with angles measured from that start also in the coefficient integrals. The Euclidean error is ≤e=(2N−1)2⁻⁴⁸ and derivative error ≤2π(N−1)e/P. Gate slope adds at most twice the ramp amplitude including e. Integrated rounding cost ≤4e. This specifies existence by coefficient selection, not a compiled image. Ties may go either way.

## AB2856E · NUMERICAL · Replay
The [check](checks/control.py) establishes V < 30532, verifies original peak ≤30.999 and reserves the TC2855 slew slack for synthesis instead of skew. Both final caps 31 and 3515 hold. [Output](experiments/control.txt) adds 1.265(1+10⁻⁶)(VM/2+4e) to UC2854 via positive filter contraction. The result is below 359.039 ppm. At T=47 ps and 10 mK the thermal test in TC2855F still applies. Under A the [paid decision](../phase-2848-coupled-slopes/LAW.md) retains risk below .002021337 with 100000 trials.

## AB2856F · CONDITIONAL · Physical price
The coefficient memory is 53,759,776 bits plus 119999 phase pairs, summation and trigger logic. A concrete state norm price for the ideal rotations is 119999 summed squared unit amplitudes, not an energy in joules. Highest oscillator frequency is 119999/(4T), between 638 and 639 THz at 47 ps. The nominal downstream pole remains 500/(2πT). One trigger per 70.1T or longer needs at most 304 million triggers/s at that aperture, but the inherited shift tolerance is only 0.47 fs. A shared phase reference must meet this timing. A trigger rate alone says nothing about synchronization. Neither gate corners nor output spectrum have a strict frequency cutoff.

## AB2856G · OPEN · Decision
The construction removes the local external data clock while moving a large cost into the generator. This upper construction gives no necessary oscillator count. Determine a necessary internal bandwidth for tracking the paid table under a global amplitude cap, allowing cancellations and the priced gate. Distinguish failure to track a table from exclusion of every useful receiver.
