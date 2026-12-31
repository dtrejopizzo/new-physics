# CLOSED · How much of a phase disk reaches protected memory?

## Record check

[801 RCH1](../phase-801-residual-coherence/FINAL-MEMO.md) supplies the input after undriven exposure. [795](../phase-795-protected-capture/FINAL-MEMO.md) keeps exposed outputs. [803](../phase-803-quantum-record-recovery/FINAL-MEMO.md) tests uniform full norm error. Here only transferred modes are available. [Search limits](bibliography/README.md), [checks](checks/transfer.py), [receipt](experiments/transfer.txt). Late disclosure was added during analysis. Priority OPEN.

## PHT1 · PROVED · Transfer law

Use the four distinguishable packet slots of [778](../phase-778-drift-quotient/FINAL-MEMO.md) in fixed fermionic order. Each occupied slot holds one electron in two rails. In the code u=0011, v=1100 let X,Y be Pauli matrices. The input is a direct sum of

    w(I+c(h₁X+h₂Y))/2,      |h|≤1,

and a fixed complement of mass 1−w on strings with vacancies or 0000 and 1111. For RCH1, w=s/2 and c=λp. This disk is the convex hull of the continuous phase difference experiment. The target is its state at the entrance to transfer, including its fixed background. Assume known calibration, 0≤w,c≤1.

For duration T each slot independently couples each exposed rail to its own protected vacuum mode by identical complex hopping g in angular units. Different slots may use different pulses. The local jump operators are √γ |vac〉〈exposed,j| and √ν |exposed,j〉〈exposed,j| for j=0,1. This specifies Markov loss and rail monitoring on exposed amplitudes. Memory is noiseless, no early access, rail conversion, cross-slot coupling or feedback. Independent local channels on ordered slots apply to these fixed-number inputs since hopping is even and loss on both sides of a density block has cancelling fermion signs. Discard the exposed modes at T.

Put d=(γ+ν)/2. Let x,y solve

    x' = −d x − conjugate(g)y,    y' = g x,     (x,y)(0)=(1,0).

This phase convention is a Hermitian hopping Hamiltonian divided by ℏ with lower-left entry i g. Any jump kills the single-slot cross-rail matrix unit because its two sides occupy different rails. Between jumps the anticommutator gives the indicated amplitude damping. Tracing the exposed modes therefore sends that unit to b=|y(T)|² times the memory unit. A diagonal rail input is captured with probability q≥b by including jump paths, independently of the rail. Vacancies remain vacant.

Write B=∏ b_i and Q=∏ q_i. Only the original code can populate the memory code, whose state is

    w[Q I+c B(h₁X+h₂Y)]/2.

The rest is fixed. In particular a population yield alone need not determine phase transfer.

## PHT2 · PROVED · One decoder for every phase

The minimax full state norm errors after transfer are

    quantum memory      wc(1−B)
    classical record    wc(1−B/2).

The classical class allows arbitrary POVM followed by arbitrary state preparation. For the first converse, opposite boundary inputs have distance 2wc and outputs 2wcB. Use contractivity and the triangle inequality. For attainment retain the memory code coherently. On its complement prepare the missing midpoint, namely the input midpoint minus wQ I/2 on the code, normalized by 1−wQ. Skip this branch if massless. This restores all fixed components and leaves only the stated attenuation.

For a classical converse compress each measurement effect to the code as α(I+n·σ) with |n|≤1 and total α equal to one. For general outcomes use half the code trace measure as α and matrix entry densities. Each prepared state has planar Pauli expectations v of norm ≤1 with observables extended by zero. Its reconstructed planar vector has linear part wcB ∫v n_planarᵀ dα, of trace at most wcB. Average the signed error tested by h₁X+h₂Y over the unit circle. Constants cancel and the average is at least wc(1−B/2). Equality follows by randomly measuring X or Y with equal probabilities on the code and preparing its eigenstate, with the same midpoint completion outside. This distinguishes whole-state recovery from fitting a phase across trials.

## PHT3 · PROVED · Speed and slew frontier

Require absolutely continuous g with zero endpoints, |g|≤G and |g'|≤S. Let Y* be supremal |y(T)|, so B*=Y*^8 for independent identical budgets. The supremum is attained by uniform compactness and propagator continuity. Assume positive T,G,S, otherwise transfer vanishes. Set

    f(t)=min(G,St,S(T−t)),     τ=max(1/G,1/√S).

Whenever the real envelope f keeps its polar angle at most π/2 until T, it is globally optimal even against complex pulses. A sufficient test is ∫f+dT/2≤π/2. Indeed with R²=|x|²+|y|² and θ=atan2(|y|,|x|),

    (log R)'=−d cos²θ,     θ'≤f+d sin θ cos θ.

Differentiate the moduli where positive, using the real projected hopping bounded by |g|. At zeros the same inequality holds almost everywhere by absolute continuity and R≥exp(−dT). The real envelope attains equality up to the first pole. Scalar comparison orders both θ and R, hence |y|. For d=0 arbitrary horizons give sin(min(∫f,π/2)) by scaling f to the required area.

For all horizons put L=min(T,1/d), interpreting 1/0 as infinity, and A=min(1,GL,SL²). Then

    A/40 ≤ Y* ≤ 2A.

For T≤1/d integrate |y'|≤min(G,St). Otherwise compare with the envelope until its first pole or T. On that interval the envelope has nonnegative amplitudes with x≤exp(−dt), hence y≤min(G/d,S/d²). After a pole all competitors have norm at most the envelope's pole amplitude by comparison and norm decay. For the lower bound use a real triangular pulse of base L and area A/8 followed by zero. Its peak A/(4L) and slope A/(2L²) are allowed. Variation of constants gives x≥exp(−1)−1/8>1/5 throughout the pulse, proving the bound.

For T≥4τ one also has

    min(1/2,dτ/8) ≤ 1−B* ≤ min(1,32dτ).

If terminal squared norm exceeds 1/2 it stays above 1/2. Through τ/4 the integrated drive is at most 1/4 by the limiting cap, hence |x|²≥1/4. Integrate the squared norm loss 2d|x|² and use B*≤R(T)² for a repeated optimal pulse. Otherwise the first alternative applies. Conversely a triangle of base 4τ and area π/2 obeys both caps. Duhamel comparison with undamped rotation costs at most 4dτ in amplitude by contractivity. Storage after the pulse preserves y. Use 1−a⁸≤8(1−a) on [0,1]. Exact optimal pulse shapes beyond the first pole for d>0 remain open.

## PHT4 · PROVED · A late-choice observable

Choose a uniform axis X or Y and uniform sign at input (four boundary states). Announce the axis only after memory capture or classical readout. Best quantum and classical success probabilities are respectively

    1/2+wcB/2,       1/2+wcB/(2√2).

The first follows from opposite-state distance and direct axis measurement. For the second, optimize sign decisions outcome by outcome to obtain advantage wcB ∫(|n₁|+|n₂|)dα/4. A diagonal planar axis attains the bound. This operational test uses a different loss from PHT2.

For an initially undegraded source w=1/2,c=1 and T≥4τ, dτ≤1/400, the triangle guarantees B≥0.99⁸. Against any classical readout of the **same transferred state** the gap exceeds 0.066. This illustration does not apply unchanged after the long exposure of 801, which multiplies the gap by sλp. It assumes ideal downstream logical measurements and protected memory. No empirical feasibility, marginal benchmark victory or universal ceiling follows. Next price the logical readout itself with passive electron counters and a common transfer budget.

## PHT5 · PROVED · Passive realization with paid readout

Post-design extension of the late-choice check. Restrict to one parallel layer of independent rail rotations of common duration t, then ideal occupation counters. No cross-slot mixing. Use angular hopping limit H>0 and derivative limit J>0 with zero endpoints as in PHT3, independent of transfer. During readout only, each occupied slot is lost independently at uniform rate μ≥0 with no rail preference. The axis is supplied immediately before this layer for quantum memory, immediately after counting for classical storage. No separate waiting penalty. Define

    A(t)=Jt²/4 for t≤2H/J, and Ht−H²/J thereafter,
    F(t)=exp(−4μt) sin⁴(min(2A(t),π/2)).

Both optimal advantages in PHT4 are multiplied exactly by F(t) in this class. A removal annihilates the cross element even after local rotations since the alternatives on that slot remain orthogonal. Conditional on all four surviving, each output bit has a rank-one effect on its rail qubit. If the measured Bloch polar angle is θ_i, its off-diagonal entry has modulus sin θ_i/2 (meaning half the sine), with opposite signs for complementary bits. Thus each complete word has code off-diagonal modulus ∏ sin(θ_i)/16 and sign given by bit parity up to one common phase. Summing absolute real or imaginary parts gives the PHT4 decision contrasts times the sine product. The phase can align to either requested axis, or to their bisector before disclosure, by changing one hopping phase. No projection onto the code is required for this decision.

The transition angle from a rail basis vector is at most the integrated hopping by PHT3 at zero damping, since equal loss scales both amplitudes identically. The pointwise envelope integrates to A(t). Therefore sin θ_i≤sin(min(2A(t),π/2)), attained by a fixed-phase envelope scaled down to area π/4 if necessary. This proves optimality including all sign postprocessings and randomized settings in the stated class.

The earliest maximizer is the first t with A(t)=π/4 for μ=0. For μ>0 it is the unique earlier solution of 2A'(t) cot(2A(t))=μ by logarithmic differentiation. The left side falls continuously from infinity to zero. On the ramp its derivative has the sign of sin(z)cos(z)−2z for z=Jt²/2, negative on (0,π/2). On the plateau cotangent decreases strictly. This prices the late decision only. The coherent whole-state decoder of PHT2 and general collective passive networks remain outside this implementation.
