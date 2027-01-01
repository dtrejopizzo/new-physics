# Finite-aperture equalization by one chiral memory
## Record check
[Design](DESIGN.md), [screen](bibliography/), [unrestricted law](../phase-2209-mode-equalization/LAW.md), [positive-band construction](../phase-2192-local-number/LAW.md). Internal derivation, independent priority open.

## LE2210A · CONDITIONAL · Accessible row
Use an empty, unidirectional, full-line Markov field in a rotating frame and an initially empty memory per rail. Both rails use the same calibrated complex coupling u on [0,D], |u|≤U. For a one-particle temporal amplitude h the stored amplitude z satisfies

    z' = −|u|² z/2 + conjugate(u) h,   z(0)=0.

This is the passive input-output model: with outgoing amplitude h−uz one obtains |z|²′=|h|²−|h−uz|². Integration gives z(D)=<k,h> with inner product linear in h and k(t)=u(t) exp(−∫_t^D |u|²/2). All rejected field and earlier losses are private. Only the final memory occupation and rail are released, using the same release for every role. A role of survival amplitude x and packet f yields probability x²|<k,f>|². This is a single deterministic capture row, with no incoherent recycling. Incoming packets can have strictly positive spectral support. The underlying bath still has full-line CAR and vacuum occupancy. A filled lead or a strictly semibounded reservoir needs a separate dynamical derivation.

## LE2210B · PROVED · Reachable set
In complex L²[0,D] the exact peak-limited set is

    K = {k : |k(t)|² + U² ∫_t^D |k(s)|² ds ≤ U² a.e.}.

Indeed R(t)=1−∫_t^D |k|² equals exp(−∫_t^D |u|²) for a physical row. Conversely the displayed bound gives R′≤U²R and R(D)=1, hence R(t)≥exp(−U²(D−t)). Then u=k/√R is bounded and integrating R′/R yields the row formula. The set is convex and balanced by squared-norm convexity. It is norm closed by taking an almost everywhere convergent subsequence and using uniform convergence of the integrals. It is weakly compact by closed convexity and boundedness in Hilbert space. In particular ||k||²≤1−exp(−U²D). Scaling any such row to unit norm gives the unrestricted passive upper bound times this factor for equalized transmission.

## LE2210C · PROVED · Support from a scalar initial value problem
For h in L²[0,D], let H(0)=0 and

    H′(t)=max_{0≤a≤U} [a |h(t)| − a² H(t)/2].

The right side is measurable, integrable at zero and uniformly Lipschitz in H with constant U²/2. Successive integral iteration converges by the exponential-series bound on the finite interval and Gronwall gives uniqueness. H is nonnegative since a=0 is available. For any control, the real part of z obeys the corresponding inequality with a=|u|, so an integrating factor gives Re z(D)≤H(D). Equality uses the phase of h and a=min(U,|h|/H) when H>0, taking U when H=0 and h≠0 and zero when h=0. This measurable control gives z=H. Thus S(h)=H(D) is the exact real support function of K. The optimum here need not meet a slew bound.

## LE2210D · PROVED · Exact common transmission frontier
Put F=xf and G=yg restricted to the aperture. For one row the maximum q satisfies

    √q = max_{|ζ|=1} inf_{λ complex} S(F + λ(F−ζG)).

Equal magnitudes are equivalent to <k,F−ζG>=0 for some unit ζ, including zero output. The feasible pairs of phase and row form a compact set in the circle times weak K, so the outer maximum exists. Global row phase makes the common amplitude real nonnegative. For fixed ζ form the compact convex image of K under the real and imaginary parts of <k,F−ζG> and Re<k,F>. If the constrained optimum is b, strictly separate (0,0,b+ε) from this image. Comparison with (0,0,b) makes the last coefficient positive. Normalizing it to one gives a complex multiplier with support at most b+ε. Conversely every support dominates b on feasible rows. Let ε decrease to zero. No exchange of the two optimizations or finite multiplier attainment is needed. This reduces the continuum peak problem to a phase, two real multipliers and C. It does not assert that a phase chosen for the infinite aperture stays optimal.

## LE2210E · PROVED · Exact moment correction in two positive bands
For an explicit design let s=t/D. Use two local functions p_i=D^(−1/2) C sin²⁴(πs) exp(−iω_i t) on [0,D], zero elsewhere, with ω_i D=64π,192π. Normalize by C²=2⁴⁸/binomial(48,24)<9. They are orthonormal: the squared envelope has Fourier harmonics only through order 24 and the frequency difference is 64 cycles. Project each onto its angular band of half-width 160/D centered at ω_i and normalize to f_i. These bands are positive and disjoint. By the derivative and Plancherel argument of LN2192E, spectral loss is bounded by δ=(24π/160)⁴⁸<10⁻¹⁵: the first 23 derivatives vanish at the edges and the 24th derivative norm is bounded by (24π/D)²⁴ by the finite Fourier expansion. Hence ||p_i−f_i||²≤2δ.

Let P and A be the column isometries of p_i and f_i on the full line. For M=P* A one has ||M−I||≤2√δ<ε=10⁻⁷ by the column bound. For f=f_1 and g=r f_1+√(1−r²)f_2 take the unit coefficient vector d proportional to (y√(1−r²), x−yr) from ME2209C at x=.97, y=r=.99. Put

    c=(1−ε)(M*)^(-1)d,   k=√η P c,   η=.99.

The inverse exists by the norm estimate and ||c||≤1. The identity A* k=√η(1−ε)d matches both target overlaps exactly up to a common factor. Thus the transmission is η(1−ε)² times the unrestricted optimum. Replacing M by the identity would only approximately hide the roles. Exact pulse calibration is a model assumption, not a numerical conclusion from the small norm error.

## LE2210F · PROVED · Peak, slew and duration
In the common rotating frame at 128π/D define a(s)=√D k(Ds) after carrier removal. The residual frequencies are ±64π. By Cauchy, |a|≤√18<4.3 and |a′|≤4.3(24π+64π). Write b=a/√R in scaled time. Since R≥1−η=.01 and R′=|a|² in these units,

    |b|≤43,   |b′|≤43·88π+43³/2 < 52000.

Both vanish at the endpoints with their first derivatives. For coupling cap U in time^(−1/2) and complex-envelope slew cap S₀ in time^(−3/2), it suffices that

    D ≥ max{(43/U)², (52000/S₀)^(2/3)}.

The highest input angular frequency equals (192π+160)/D. For a fixed available upper frequency Ω also require D≥(192π+160)/Ω. These are sufficient design bounds, not a hard spectral cutoff on the time-limited drive. The carrier is separately supplied. If the prior window budget applies, D plus the trusted write, private randomization, routing and release times must fit D_phys/100. Independent parallel leads or isolated buffers are assumed because the positive-band packets have tails outside the capture window.

## LE2210G · PROVED · What finite time cannot fix
If restricted weighted inputs obey F=cG with |c|≠1, every linear row equalizing magnitudes has zero throughput. Even for independent inputs, no finite U²D can attain a strictly positive unrestricted passive optimum by B. Conversely as U increases without bound at fixed D, bounded rows of norm strictly below one become reachable by the inverse in B. For each fixed phase the bounded rows in the equality hyperplane are dense there: truncate an L² row and subtract its constraint component along a fixed bounded function with nonzero pairing against F−ζG, which exists by density unless the constraint vanishes. The correction tends to zero. Scale slightly inside the unit ball. Thus the limiting optimum is the unrestricted passive optimum on the restricted inputs, not in general the full-line optimum.

## LE2210H · NUMERICAL · Matched signal cost
[Exact replay](checks/control.py), [output](experiments/control.txt). The local design transmits at least .926644 per attempt versus full-line upper .936005. The replay checks rational envelope bounds using π<22/7. Apply ME2209G with fresh independent captures, ideal vacuum blanks and no additional release loss. The product success is q². A 30-product bank misses the margin of 18 with probability below .000100060. On 100000 pair cycles with 76800000 attempted pointers the endpoint power lower bound is .992441 versus visible upper .991808. This is an analytic design with rational checks, not a numerical solution of D or a validated device. Slew-constrained optimality, finite precision calibration and the full reconstruction objective remain open.
