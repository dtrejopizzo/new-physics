# CLOSED · A microscopic reset clock and its information rate

## Record check

[658-1](../phase-658-memory-reset-law/FINAL-MEMO.md) reopens with an explicit interaction and clock. [Search limits](bibliography/README.md). The clock ratios and rounded drive were selected during analysis. [Rational check](checks/clock.py), [receipt](experiments/clock.txt). Priority open.

## CRC1 · PROVED · Charge-conserving collision model

Use a one-electron four-rail memory and one fresh four-rail auxiliary per collision. Each starts with one electron. In the sector with one in each define the exchange F=Σ_{ij} a_i† a_j b_j† b_i, where a,b label disjoint registers. Even bilinears commute across registers and act as matrix units. Thus F swaps the labels, preserves both charges and squares to identity on this sector. For resonant degenerate rails and H(t)=ℏg(t)F the propagator is cos θ I−i sin θ F with θ=∫g. No environment is inferred from a decay fit.

Initialize the memory and independently each auxiliary with diagonal law p on four labels. For label i the commutator term in the partial trace vanishes by diagonality. Discard the outgoing auxiliary without learning whether an exchange occurred. The memory evolves by

    P_ij = r δ_ij + (1−r)p_j,    r=cos² θ.

Read the label nondestructively at the level of these diagonal inputs. A continuum output realization prepares the corresponding orthogonal two-block word of CCR1 by a label-controlled number-conserving unitary: in each active block use a two-orbital rotation from h to the prescribed (h±p_orbital)/√2, acting as identity on spectators. The two compatible local occupations identify the word exactly. The diagonal memory stays in the reported label. These are ideal matched controls and a fresh sea for each emission. The emitted word is a basis state, not a general unknown coherent input. We charge a fixed duration for preparation and readout, without deriving a circuit for those rotations.

For fixed duration steps the conditional centered label projector at lag j has expectation r^j times its initial centered value by iteration. Its stationary Hilbert–Schmidt covariance therefore equals r^j(1−Σ p_i²), saturating the MRL1 envelope. The auxiliary preparation supplies an independent draw from the unknown distribution physically, without exposing its label to the observer. Direct auxiliary measurement, coherent interrogation of the collision, and bypassing the memory are outside this interface.

## CRC2 · PROVED · Local statistical price

At the uniform law use three orthonormal zero-sum coordinates p_i=1/4+h_i·v with rows h_i as in MRL2. With q=1−r the conditional information at label i is

    q² Σ_j h_j h_jᵀ / (r δ_ij + q/4).

At q=0 define it by the zero limit. Since ||h_i||²=3/4 and Σ h_i h_iᵀ=I, its trace is independent of i. Averaging over uniform i gives 4 f(r) I with

    f(r)=(1−r)(1+2r)/(1+3r).

Thus the trace is 12 f(r), including when a predictable controller chooses r based on past labels. The initial label contributes 4I. Conditional scores are centered, so traces add under adaptation and bounded stopping. For deterministic schedules the full information is 4m I with m=1+Σ f(r_j) by uniform stationarity. At this design point the score estimator vhat=score/(4m) is locally unbiased and has squared Euclidean risk 3/(4m) by differentiating the finite likelihood. It is a local coordinate estimate; no global unbiased density claim is made. For adaptive designs the same trace budget bounds performance via tr(J⁻¹)≥9/tr J for a locally unbiased estimator (score projection, with singular directions precluding full local unbiasedness).

The MRL1 incremental weight (1−r)/(1+r) is smaller for 0<r<1: the difference is 2r²(1−r)/((1+r)(1+3r)). MRL2 permits unknown transition laws, while here the dependence of P on p is specified. Marking an exchange by a separate classical renewal flag would instead supply weight 1−r. These are different observation models.

## CRC3 · PROVED · Optimal clock with peak and slew

Use time unit τ₀. Charge one unit per preparation/readout including fixed auxiliary handling, no overlap. Dimensionless exchange drive u=τ₀g has |u|≤1 and |du/d(t/τ₀)|≤4, starting and ending at zero per collision. Independent auxiliary supply and no other waiting cost are assumed. Reduce the angle to [0,π/2] by symmetry and periodicity of r; greater absolute area cannot shorten the pulse. Integrating the pointwise envelope min(4t,1,4(D−t)) over duration D, with equality by a triangular or trapezoidal pulse, gives minimum duration

    D(θ)=√θ for 0≤θ≤1/4,    D(θ)=θ+1/4 thereafter.

Write H(θ)=f(cos²θ). The optimal incremental weight per time unit is the maximum of H/(1+D). Here H′=a(r) sin(2θ), a(r)=(2+4r+6r²)/(1+3r)². Direct differentiation yields

    H″=4(18r⁴+9r³−7r²+5r−1)/(1+3r)³.

The polynomial increases strictly on [0,1] because 27r²−14r+5>0. It crosses once, giving an initial convex region containing the triangular branch (r≥1/2 there). Convexity and H(0)=0 give θH′≥H, so the ratio increases on the triangular branch. On the linear branch the derivative sign is that of (θ+5/4)H′−H, increasing then decreasing by the curvature test and negative at π/2. The unique maximum lies at its zero.

The receipt brackets the root with alternating sine and cosine series and rational bisection, and uses Machin bounds for π. It gives

    1.47700577 < θ* < 1.47700578,
    .00877090 < r* < .00877091,
    .36037988 < rate < .36037989.

Relative to always fully resetting, the rate improvement is between 1.655823% and 1.655826%. The rate bounds even history-dependent schedules by summing the trace bound per paid cycle. No scheduling improvement is possible in the long-run local trace criterion under these clock assumptions.

With 100000 **time units** (not 100000 measured copies), after the initial read, repeating θ=1.477 yields 36670 label observations with m>36037 versus 35451 under complete reset. Every schedule has expected trace divided by 12 below 36039. These bounds exclude end effects only via explicit integer cycle counts. They do not include the noisy detector or calibration budget of SMF2.

## OPEN

Determine the price when the memory label is only indirectly and noisily observed, including efficiency calibration and preparation time. A microscopic law for a noncommuting memory retaining coherences across readout is not supplied by this diagonal example.
