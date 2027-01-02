# A response deadline with a finite-slew decoder
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PD2501](../phase-2501-passive-decoder/LAW.md), [CT2500](../phase-2500-coherent-threshold/LAW.md). The new control assumption is a delayed eight-mode register. Numerical thresholds were selected during analysis.

## RB2502A · CONDITIONAL · Timed experiment
Use PD2501, η≥.95 and z≥.975 for power. After the controlled bath, store only the eight Y modes. Let L seconds include base and X processing, detection, communication and selection of a precomputed pulse. For an additional τ seconds drive the Y register. Its one-body angular-frequency generator H(t) is any Hermitian eight-mode matrix, zero at both endpoints, with operator norm ≤Ω and norm slew ≤S in radians per second and per second squared respectively. The many-body generator is its number-preserving sum over particles, bounded on the finite register. Assume uniform independent vacuum attenuation throughout T=L+τ with survival s=exp(−κT), and independent Poisson complete occupation dephasings of rate γ in the storage basis. Each event deletes coherences between distinct Y strings. Rates are in inverse seconds. Other counts and bypass are ideal after initial capture. This is a design envelope, without a measured device rate or a hard spectral cutoff.

## RB2502B · PROVED · One feedback step
Mix all eight X modes by a fixed eight-point Fourier matrix while performing the PD2501 base counts. Require one X output in total. Given a valid base record, any occupied extra belongs to the revealed species on its rail, since a rail initially has only one determinant label. Each X output has equal amplitude modulus 1/√8 on the four possible placements. Its known phases replace the four-point phases in PD2501B. Select the required complementary rank-two measurement on the four active Y modes, including the known splitter, Fourier and calibration phases. Other Y modes are empty before the drive. Require exactly one Y output. Coarse-grain two fixed output ports as the complementary event. Thus no X storage pending base results is required.

A rank-two subspace of eight modes can be rotated to the designated two ports with an angular generator K of norm at most π/2. Indeed take singular vectors of the overlap of orthonormal bases. Corresponding real nonnegative overlaps are cos θ_j. Subtract the parallel component and normalize for each nonzero angle to form orthogonal rotation planes. Rotate by θ_j in each plane and act trivially elsewhere. This extends the desired measurement to all eight modes.

## RB2502C · PROVED · Pulse cost
For a duration τ the integrated norm is at most
    A(τ)=∫ min(St,Ω,S(τ−t)) dt
over [0,τ], equal to Sτ²/4 up to 2Ω/S and Ωτ−Ω²/S thereafter. A pulse proportional to K with that envelope divided by A realizes the rotation whenever A≥π/2. Therefore use
    τ*=√(2π/S) if Ω²/S≥π/2, otherwise τ*=π/(2Ω)+Ω/S.
This worst-case time is sharp for arbitrary rank-two inputs with fixed output ports: disjoint orthogonal planes require moving a unit vector to an orthogonal one, an arc of length at least π/2 on the real unit sphere, while speed is bounded by the generator norm. The particular finite list of target settings could be faster.

## RB2502D · PROVED · Leakage and noise
Uniform vacuum loss commutes as a channel with each passive rotation by rotating vacuum auxiliaries identically. It also commutes with complete occupation dephasing, an average of diagonal sign rotations. Move all Y loss to the start, including on trajectories containing jumps. Since bath controls use X alone, tracing lost Y modes can equally precede those controls. On the classical side, retain the original order of phase draws and loss: the no-additional-loss clean strings still have the original phase mixture. Set u=1−η, v=1−ηs, x=uv. The four local diagonal weights of PD2501C in units wη² now read
    1+x, ηv, ηs u, η²s.
Hence p_acc=(4η^10/81)s R with R=(1+x)²(1+4x). The split extras alone have weight 3x(1+x)² relative to the clean mass. These are diagonal strings since partial C labels cannot exchange with B. Their complementary probability without jumps is 1/2 by the diagonal of the target. With no jumps the null therefore gives at least
    (.066+1.5x(1+x)²)/R ≥ .066
for 0≤x≤.00725 by expansion. The phase null cannot couple partial labels to the clean sector because the input has no such matrix entries. The alternative without jumps gives exactly
    1/2+(q_clean−1/2)/(1+4x).
Indeed each coherent exchange carries one Y survival factor and two spectator factors 1+x as in PD2501D. Extra Y losses on spectator C labels only add unmarked diagonal spectators.

Jump trajectories have the same total acceptance probability: after commuting loss, the Y number flag is invariant under every rotation and dephasing, and the other readouts act on separate modes. Thus conditional jump probability is ≤γT, even though a jump during rotation need not commute with the drive. Bound its complementary probability anywhere in [0,1].

## RB2502E · PROVED · Deadline and paid errors
A sufficient response condition is
    L + τ* ≤ min(0.1/κ, 0.004/γ)
with zero rates giving infinite deadlines. Then s≥.9, x≤.00725. Use 10000 bypass attempts per quadrature, first 300 accepted signs each, coordinate tolerance .2. As in CT2500D, good calibration gives cos δ≥.956 and q_clean≤.0237. Part D then guarantees conditional null probability ≥.065 and alternative probability ≤.042 on good calibration. Use 80000 signal attempts and the first 1900 accepted records. Reject the phase null for fewer than 103 complementary events with all sample sizes met. Shortages count as no rejection.

The [certificate](checks/control.py) sums rational binomial tails at these endpoints by coupling Bernoulli events to common uniforms. For miss probability add the two bypass shortage bounds at acceptance .95^6/18, the signal shortage bound at 4·.95^10·.9/81 and the calibration tail 4 exp(−300·.2²/2) from CT2500D. The shortage bound is CT2500E's exponential inequality. Both errors are below .05. This sufficient condition uses no timing estimate from the trial record.

## RB2502F · NO-GO · Treating storage loss as rejection only
At η<1 and 0<s<1 the ratio of acceptance to the pure erasure prediction s p_acc(s=1) is R(uv)/R(u²)>1 by strict monotonicity. Lost Y electrons can turn a multiple-Y pattern into an accepted one. At η=1 the ratio equals one. Neither the sufficient deadline nor the worst-case pulse time is a necessary device specification for this particular test. The analysis does not price bath preparation, finite detector fidelity or a restricted hardware coupling graph.

## RB2502G · NUMERICAL · Certificate
[Exact bounds](experiments/control.txt) use rational arithmetic. No experimental timing or priority claim.
