# CLOSED · A compact resonant converter above a lower energy edge

## Record check

[866](../phase-866-gated-timing-noise/FINAL-MEMO.md) FTNJ4 excludes exact positive support for a nontrivial compact scalar phase acting on a full-line chiral amplitude. Here momentum may reverse, the dispersion is parabolic and a local matrix vector potential mixes internal channels. This does not challenge that theorem. [865](../phase-865-arrival-phase-record/FINAL-MEMO.md) specifies the target energy-time readout. [Search limits](bibliography/), [exact inequalities](checks/switch.py), [receipt](experiments/switch.txt). The switching certificate was improved after design from four integrations by parts at T=10⁷ to ten at T=40000.

## SPCV1 · PROVED · Local generator

Use units ℏ=m=Ω=1 (time unit 1/Ω and length unit √(ℏ/(mΩ))). On each rail j=0,...,D−1 use L²(R;C²), channels lower and upper, momentum P=−i∂x on H¹ and threshold matrix B_j=diag(0,j). The free generator is P²/2+B_j. The input rail amplitude already includes the unknown factor exp(i j θ). No control uses θ.

Let h(y) be zero for y≤0, 3y²−2y³ on [0,1] and one thereafter. Put g(x)=(π/2)h((x+1)/2). Let s(t) rise as h(t+T+1), remain one on [−T,T], and fall as h(T+1−t) on and after T. With Y the Pauli y matrix put

    A_j(x,t)=s(t) g'(x) exp(−it B_j) Y exp(it B_j),
    H_j(t)=(P+A_j)²/2 + B_j.

The square includes the derivative and quadratic potential terms. A vanishes outside [−1,1] and outside [−T−1,T+1]. Its norm is at most 3π/8 and temporal derivative norm at most (3π/8)(j+3/2), using the exact off-diagonal frequency j. For D=6144 these are below 1.18 and 7250 respectively. These are coefficient bounds, not a bounded kinetic operator or strict Fourier cutoff.

In the rotating frame φ=exp(itB_j)ψ the generator is exactly R_s P² R_s*/2 with R_s=exp(−i s g Y), since R_s P R_s*=P+s g'Y. Multiplication by R_s and its inverse preserve H² by bounded weak derivatives through order two. Thus for each t the lab Hamiltonian is self-adjoint on H² by unitary equivalence and bounded addition, and nonnegative by the square and B_j≥0. In the additional frame ξ=R_s*φ the generator becomes

    P²/2 − s'(t) g(x) Y.

This bounded time-dependent perturbation gives a unitary evolution by the convergent interaction-picture Dyson series on every finite interval (nth term bounded by the nth exponential-series term of the integrated norm). The same construction on H² uses bounded multiplication there. No rotating-wave approximation is used. The frame potential extending to the right half-line is not a lab control.

## SPCV2 · PROVED · Finite switching accuracy

Take a right-moving incident packet with free backward and forward evolution χ_t. In energy normalization let f be the normalized FTNJ2 sine power on [1/2,1]. In momentum normalization its amplitude is

    a(p)=√p f(p²/2),   1≤p≤√2,

zero otherwise, since dE=p dp. The freely evolving integrand has phase px−tp²/2, with Fourier factor 1/√(2π). In the ξ frame compare with the free lower packet on the rise and plateau. On the fall compare instead with the solution for g replaced by π/2, starting from that same free packet. This final comparison rotates the lower state by exp(−iπY/2) into the upper state. By the unitary variation-of-constants formula the final vector difference from the ideal freely propagated upper packet, including the restored threshold phase, is at most

    (π/2) sup_(t≤−T) ‖1_(x≥−1) χ_t‖ + (π/2) sup_(t≥T) ‖1_(x≤1) χ_t‖.

Indeed g vanishes on the incoming far side, g−π/2 vanishes on the outgoing far side, and each ramp has integral of |s'| equal to one. This argument includes reflected and wrong-channel amplitudes. It holds uniformly for any normalized rail superposition by orthogonality. For asymptotic data identify states in the free interaction picture at the common time origin, undoing free propagation on the exterior. The energy translation is then f(E−j) on the upper right-moving port. The drive supplies the threshold energy. The reverse process is allowed by unitarity.

For the first tail put u=|t|, λ=u+x≥T−1 and Q(p)=up+x. On the real band Q≥λ. On its complex 1/32-neighborhood |Q|≥λ−u/32≥λ/2 since u≤2λ. For the other tail replace x by −x and reverse the phase sign. The analytic continuation of the amplitude formula from inside the band has modulus below 120 there. Indeed the sine-power normalization is √(2·4^10/binom(20,10))<4 by the constant Fourier coefficient, |p|<3/2, |√p|<5/4, and the sine-power growth is at most exp(20π·(3/2)/32)<exp(3). The positive square-root branch is regular there.

Integrate by parts ten times. All boundary terms vanish since a has zeros of order ten at both endpoints. Each operation after extracting 1/λ differentiates the current amplitude times λ/Q, up to unit factors. Cauchy's derivative estimate on successively smaller neighborhoods with radius decrement 1/320 costs at most 640 per step. Hence |χ_t(x)|≤120·640^10/λ^10, even dropping the band length and Fourier normalization. Integrating the square bounds each tail norm squared by

    (120·640^10)² / [19(T−1)^19].

At T=40000 the vector error is strictly below 10^−12. This is a sufficient duration, not an optimal response time. The lab drive lasts 80002/Ω, much longer than the 640/Ω timing gate. The packet is not assumed compact in time.

## SPCV3 · CONDITIONAL · Transfer of the label threshold

Consider the outgoing scattering measurement, not a detector operating inside the driven region. Identify the upper right-moving rail j by its total energy E≥j with the usual energy normalization, embed into a common positive-energy coordinate by zero extension, then use the Fourier time POVM and rail decoding of FTNJ1. Map all other outgoing sectors to null. This defines a normalized POVM by isometric compression and the complementary projection. Timing is referred to the free scattering origin. A finite gate in that coordinate does not prove that a spatial detector implements it without storage.

For every allowed readout, jitter law and phase, pure-state trace distance is bounded by vector distance (square both sides using the overlap). Loss in [0,4] thus changes in expectation by less than 4·10^−12. The same uniform bound passes through infima and suprema. Conversely any allowed readout restricted to the ideal upper sector remains in the FTNJ1 class. Consequently the scaled perturbation is below 0.0000004, preserving both sides of the 293/294 threshold for the specified packet, d=0.001 and no extra erasure. Free and instantaneous spectra have no negative part. This is a local conversion result under a stipulated output POVM, not a local realization of the complete detector.

## SPCV4 · PROVED · A readout control

If instead the apparatus identifies outgoing modes by kinetic energy E−j and interferes rails coherently in that coordinate, the ideal output factors into a common packet and the phased rail vector. No timing label is needed for the SPB1 ideal alignment risk. Such interference mixes total energies and requires a suitable driven reference. Conversely tracing total energy without timing or mixing disjoint bands eliminates rail phase in the ideal output by orthogonality. The distinction shows why locality of the converter by itself cannot establish a universal timing cost.

## OPEN

Obtain an explicit downstream instrument with finite delay and controls that realizes or approximates total-energy timing without an implicit free phase reference. Account for parabolic dispersion, occupied incoming modes and the large interchannel frequency span. The empty single-electron experiment does not certify the four-pillar objective. Priority remains open.
