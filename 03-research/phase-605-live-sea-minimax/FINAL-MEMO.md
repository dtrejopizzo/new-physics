# CLOSED · Local occupation tomography on a live sea

## Record check

[604-1](../phase-604-vanishing-weights/FINAL-MEMO.md) reopens for unfiltered local modes. [372](../phase-372-aperture-information/FINAL-MEMO.md) treats independent incident sectors. [Search limits](bibliography/README.md). The herald protocol and lower stress point were selected after design. The first two-mode enumeration omitted the half weights for addition to singly occupied inputs and failed. Restoring the equal input mixture weights gives the [corrected check](checks/sea.py). No priority claim.

## LSM1 · PROVED · The local functional, including blocked attempts

Use the [MMR1](../phase-601-moment-minimax/FINAL-MEMO.md) band, moment and aperture notation with one-particle time projection Q and the CAR over the full line. Use inner products linear in the second argument and annihilation antilinear. A trace-one input ρ on the known signal band describes an unknown injected orbital mixture before blocking. Given a unit orbital f the success functional on the field is

    L_ff(O)=ω(a(f) O a†(f)).

Use its linear extension over ρ, with a classical failure symbol of the remaining probability, no field access on failure. This is an instrument since a†(f) is a contraction with missing effect n_f. One realization swaps an occupied source mode into an empty target f, coherently conserving total number, and tests source emptiness. Fix the swap phase convention so the success Kraus operator is a†(f) up to global phase. This specifies a source model, not a universal injection law. Copies and source-off trials have a common freshly prepared background ω.

Two cases are allowed.

* The band is empty and the complementary environment is arbitrary even, including non-Gaussian, independent of the injection. Put H=I on the band.
* The full field is gauge-invariant quasifree with covariance A and known hole operator H=I−A on the band, a reducing subspace. Assume H is a multiplier bounded below by h₀>0 there, with bounded weak derivative. A fixed positive-temperature Fermi multiplier on a compact band satisfies this condition. No knowledge of the rest of the background covariance is needed.

For f,g in band and an even aperture observable O, write L_fg with annihilation f and creation g. Then

    L_fg(O) = ⟨f,Hg⟩ ω(O) + ω([a(Hf),O] a†(g)).

In the empty case commute the annihilator through O and use that it kills the background vector in its cyclic representation. In the quasifree case Wick expansion on an odd monomial B gives ω(a(f) B)=ω({a(Hf),B}): contracting the first factor with each creator produces exactly its signed CAR deletion with coefficient ⟨f,H·⟩, and contractions with annihilators vanish. Take B=O a†(g). Norm continuity extends the formula from polynomials. For local O, the commutator uses only QHf since the complementary annihilator commutes with even local products. Its norm is ≤2‖QHf‖‖O‖ by CAR. The same reduction works with an arbitrary spectator test by taking matrix entries or slicing with spectator states.

For any normalized capture mode w supported inside the aperture the success mass is Z=Tr(Hρ) and

    L_ρ(n_w) − Z ω(n_w) = ⟨w,HρH w⟩.

Indeed [a(Hf),n_w]=⟨Hf,w⟩a(w) and ω(a(w)a†(g))=⟨w,Hg⟩. No time-local density of the infinitely filled sea is required. This is a bounded projection measurement. The transfer through H occurs twice, and absolute normalization is set by attempts, not successes.

## LSM2 · PROVED · A fixed mode shape, one counter and paid background

Fix k, rank ≤k, M>π/2, h≤π, kh<2a. Choose a smooth real even nonnegative unit-L² pulse supported in [−d,d] with 0<d<min(π/2,a−kh/2). Its translate w_t, with carrier restored, probes the envelope via a known spectral multiplier b(ω)=∫w_0(x) exp(iωx) dx in carrier-removed coordinates. This is smooth and ≥cos(d)∫w_0>0 on [−1,1]. The filtered kernel of DρD*, D=bH, evaluated at t,s equals ⟨w_t,HρH w_s⟩. This follows by Fourier transformation with the unitary convention. Both pulse supports fit inside Q on an open interval of centers for every required lag.

Measure occupations of individual modes and of normalized w_t±w_s and w_t±i w_s for s=t−jh, 1≤j≤k. Multiply estimates back by the known squared norms ≤4 and take the two polarization differences divided by four (reverse the imaginary sign for the stated convention). This directly measures complex slices of the filtered kernel. Nonzero compact translates are linearly independent in pairs. A single occupation counter is reconfigured between copies. For example a fresh empty capture level coupled by the bounded even hopping d†a(w)+a†(w)d with pulse area π/2 swaps the occupancy by the two-mode rotation. This grants access to coherent aperture modes, including delay storage. It does not prove a causal device can synthesize the required mode with unknown dispersion.

At every setting use independent blocks for source-on success-and-click, source-off click and success frequency. The three sample means estimate the displayed difference by subtracting the product of the latter two from the first. All are bounded and the product error is at most the sum of its two factor errors. Hence for O_k(n) nodes and settings the expected maximum error is O_k(n/√N) by summing mean squares, with all blocks included in N. The settings include known relative mode phases. Background level calibration does not identify those phases.

Normalize the filtered kernel to trace one for the stability argument. Its trace is between min|D|² and max|D|², and the normalized state has rms at most (‖D‖∞ M+‖D'‖∞)/min|D| by the spectral derivative product rule. No unknown trace needs to be supplied: the uniform implication VWR1 applies directly to the unnormalized pair with traces in this compact positive interval. In its proof the diagonal mass lower bound is scaled by the lower trace endpoint, factor bounds by fixed constants, and all super-exponential comparisons are unchanged. The lattice tail estimate scales by the upper trace endpoint. Finally inversion costs at most ‖D⁻¹‖² in trace norm.

Fit over the original compact class by minimizing maximum discrepancies on n+1 equispaced nodes per lag, allowing N^(−1/8) fit slack. The expected error bound above gives simultaneous O(N^(−1/8)) accuracy off an event of probability O_k(n N^(−3/8)). The direct unblurred interpolation of FDR3 applies with the continuation exponent of [VWR1](../phase-604-vanishing-weights/FINAL-MEMO.md) and a sufficiently small continuation radius proportional to n. This gives expected trace distance O(1/n) for n of order min(B,log N/log log N), where B counts independent scalar response generators on input space as in [TMB2](../phase-603-timing-budget/FINAL-MEMO.md). The raw joint success effects and herald probability are linear in ρ; background-only effects are constant. Choose the proportionality small enough for the catalog budget. For bounded catalogs use the trivial ceiling one.

## LSM3 · PROVED · Collective lower bound at fixed background

Use u the first spectral sine mode and v a unit combination of modes 2 through n+3. Impose the n vanishing polynomial moments on Hv instead of v and the additional complex equation ⟨v,Hu⟩=0. This is feasible by dimension after conjugating the latter equation. Then ‖QHv‖≤√(2a/π) a^n/n! by the MMR1 remainder and ‖H‖≤1. Take the alternatives √(1−p)u ± √p v with (π/2)²[1+p(n+3)²]≤M². The herald probabilities coincide. On a self-adjoint local effect the two mixed terms are conjugates. By LSM1 the single-attempt difference in event probabilities is at most

    8√p ‖QHv‖.

The flag part contributes zero. Odd effects can be discarded by parity averaging because the outputs are even. For independent attempts telescope with the other states fixed: each slice of a joint effect by the other normalized states is itself an effect. In the CAR description the even product gives the same reduction by averaging each local parity first. Thus the bound multiplies by at most N even for joint readout, also granting the exact background as side information. This lower experiment gives every copy an injection attempt. An algorithm choosing calibration trials instead can simulate those trials using the known background and ignore unused outputs.

The MMR1 common-mass argument gives a lower bound √(p(1−p))(1−8N√p ‖QHv‖)₊. At a=1,M=4,n=10,p=0.03 and 100000 attempts it exceeds 0.16 by the [receipt](experiments/sea.txt). Taking n=ceil(2 log N/log log N) and p a sufficiently small constant over (n+3)² yields the statistical order. For the fixed scalar catalog lower bound the source instrument pulls every outcome back to a bounded effect on the incident band by positivity and normalization, so the TMB2 tangent proof still applies.

Consequently both background classes have minimax order Θ(max{1/(B+1),log log N/log N}) for the specified catalog model. For unrestricted collective local measurements the statistical term alone is sharp. Temperature constants in the upper bound are not uniform as h₀ tends to zero.

## LSM4 · NO-GO · Complete blocking

If H vanishes on a spectral subinterval supporting two distinct admissible packets, both have Z=0 and only return the failure symbol. Source-off data are identical. Such packets exist for a sufficiently generous moment budget by using interior smooth spectral functions. No background subtraction can recover these inputs. This does not imply a sharp threshold at isolated zeros.

## OPEN

For a non-Gaussian background occupying the signal band, Wick deletion can fail. Determine the exact response map involving connected four-point data, whether calibration can learn it, and which interaction-induced directions are invisible even at positive hole density.
