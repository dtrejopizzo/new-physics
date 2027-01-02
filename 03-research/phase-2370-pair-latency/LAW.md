# Latency of a modular pair channel
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BW](../phase-2369-bandwidth-law/LAW.md), [LL](../phase-2368-log-law/LAW.md). Routes, research and context checked for causal synthesis, future inputs and reverse playback. Unlike [744](../phase-744-coherent-mode-buffer/FINAL-MEMO.md), require the whole output stream rather than two terminal counts. The spectator and constants are post-design.

## PL2370A · CONDITIONAL · Interface
On LL's scaled aperture let P project onto the g,tg plane of LL2368D. Use the unconditioned even channel Φ of LL2368E with jump probability parameter 0<p≤1, c=1−√(1−p), including p=1/n². A uniform latency dT means that the output prefix through x is determined by the input through min(1,x+d), 0≤x≤1. Compare arbitrary gauge-invariant input states and local number-conserving effects, with error the supremum of absolute probability differences. The output labels remove the delay. This tests a channel on the time CAR algebra. The probes need not be finite-energy perturbations of a filled sea. Ideal storage and instantaneous processing are allowed unless explicitly priced.

## PL2370B · PROVED · Coherence transfer
Take an early unit spectator r orthogonal to the plane, an orthogonal early unit e, and a late unit h disjoint from the early prefix. In empty-particle Fock notation use inputs (r±h)/√2 as one-particle vectors. They agree before the late support because the phase flip on h commutes with that input algebra. Let A=a*(r)a(e). Then
    ⟨r,Φ*(A)h⟩ = ⟨e,(1−cP)h⟩.
Indeed K₀=1−cJ*J acts on one particle as P+(1−c)(1−P). Its term is (1−c) times the inner product with K₀h. The jump wedges both plane modes onto the orthogonal component, adding p⟨e,(1−P)h⟩ since r is orthogonal to the plane and h. The opposite matrix element vanishes because both branches preserve spectator occupation and A raises it. Choose the phase of h and measure (1+A+A*)/2, an effect since hopping has norm one. Its two probabilities differ by c|⟨e,Ph⟩|. This calculation involves only a finite CAR subalgebra, hence also tests its abstract channel independently of Fock representation.

## PL2370C · PROVED · Signalling obstruction
For d<1 choose 0<x<1−d. A spectator as above exists by finite codimension. Any such e can be used by choosing r after e. Any causal simulator has identical probabilities on the two probes for h supported after x+d. Thus its error is at least
    (c/2) ‖1_(0,x) P 1_(x+d,1)‖,
where indicators multiply in time. Endpoints are irrelevant. This is a fixed-charge interferometric test without vacuum-to-one-particle superpositions.

## PL2370D · PROVED · Uniform quantitative bound
Set δ=min(1−d,1/2), a=δ/2, x=a and use the last a as late interval. Write w(t)=t(1−t), z(t)=exp(−in log(t/(1−t))). The kernel of P is
    30 z(t) conjugate(z(s)) w(t)w(s) [1+28(t−1/2)(s−1/2)].
Indeed w² integrates to 1/30 and its normalized central second moment is 1/28. The bracket is ≤−3/4 between the two intervals. Test with zw normalized on each. Each squared restriction norm is at least (3/4)² a³/3. Thus the cross norm is ≥135δ³/256 and error ≥135 p δ³/1024 using c≥p/2. This obstruction is independent of the carrier at fixed p. It need not be the optimal approximation rate. For LL's p=n⁻² any fixed fractional delay shortfall forces a worst-case error of order at least n⁻², exceeding the exponentially small excitation scale on the sea. This comparison does not imply large error on the sea itself.

## PL2370E · PROVED · Ideal sufficiency and storage cost
At d=1 store the interval coherently, apply the LL two-level block unitary on the stored pair and controller, discard the controller and release the interval in order. The block unitary is even and acts trivially on the orthogonal complement algebra. A controller carrying a pair can compensate charge by losing it on the jump. A continuum register means an exact copy of the input CAR modes by routing, not simultaneous cloning. At the channel level the map satisfies every prefix condition because all input is available at first release. A positive processing time τ adds τ to T. Thus T is the exact ideal threshold. A dispersionless delay on the entire line preserves the stationary sea and excitation energy because frequency phases commute with its projection and energy. This does not synthesize the stored pair rotation from bounded local tunnel couplings.

## PL2370F · NO-GO · Finite register
In a store-then-release architecture count all information across the cut, including delay lines, classical labels and any correlated resources retained for decoding. Suppose it factors through a D-dimensional quantum system. Encode one particle in any of L orthogonal spectator modes. The output occupation measurement on these spectators distinguishes the labels perfectly since the channel fixes their number projections. Use mutually exclusive single-label outcomes, assigning any invalid record to one label. For uniform labels every factorization has success ≤D/L since each encoded density matrix is ≤identity and decoder effects sum to identity. Error ε as in A therefore requires D≥(1−ε)L. Arbitrary L excludes fixed finite memory for ε<1. This counts the delayed through-stream, not just the ancillary two-level control. It does not exclude finite hardware for selected observables or a restricted input class.

## PL2370G · NUMERICAL · Controls
[Checks](checks/control.py) certify kernel moments and constants. No measured memory bandwidth or priority claim.
