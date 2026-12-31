# A causal use of rare sea entanglement for two continuous coordinates

## Record check

[Design](DESIGN.md), routes 249–250 and 268, [IN–IO](SEA-PAIR.md), [II–IJ](CAUSAL-DRAIN.md), [JG](SINGLE-BATH.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [screen](bibliography/). Reopen IN by using the first local success as a decision point, without waiting for the joint herald. The signal branch, measurement and margins were selected after analysis. Priority OPEN.

## AP1827JJ · PROVED · High conditional delivery with rare initiation

Use two independent identical sharp spectator lines, two unit windows at any fixed separation P≥12, and common .8 transmission. Collect the same normalized row on both lines within each slot. Use IN's notation p,q,z,d,e,W,t. The first local charge-one probability is H=2p(1−p). The chance of later charge one given this event is R=W/H. On joint success the state is the Werner pair of IN.

First fix a later row v with q>.78 whose projected image lies in the closure of the earlier constrained negative-frequency range. This is possible even with finitely many linear constraints per window as in IN: the extra orthogonality to the finite-dimensional complement imposes finitely many more constraints on v. Take a smooth interior bump modulated toward increasingly negative frequencies. Its negative projection norm tends to one by translation, and it converges weakly to zero, so projecting off all those constraints and normalizing preserves the limit.

Approximate Pv by images of earlier constrained inputs as in IN. Their norms must diverge: a bounded subsequence would have a weak limit on the first window with the same negative projection as v. The difference has compact support and Fourier transform zero on a half-line, hence vanishes by analytic continuation, impossible for disjoint supports. After normalizing the earlier rows, p tends to zero and z/(pq) tends to one. Consequently d=o(p), W/(2p) tends to q, R tends to q and t tends to one. Thus finite rows exist with H>0, R≥.76 and t≥.99 simultaneously. This is an existence argument, with no constructive lower bound on H. IO implies H<2·10⁻¹³/.76. Occupied negative-energy modes are being sampled, not injected as extra signal electrons.

## AP1827JK · CONDITIONAL · Strict online Fisher advantage over separable side information

### Resource ledger and baseline

Use one independent two-electron logical disk input per slot. For this test allocate distinct four-rail signal banks to the two slots and the two common spectator lines above (ten chiral lines total, each with a sharp sea). Each slot retains three matched signal modes and two spectator modes. The signal banks ensure exact independence across slots and from the spectators. Use II's causal source and matched loader with residual 10⁻⁷ and no drains, the balanced rank-three plane of 1819, ideal local even POVMs and classical messages only between slots. Spectator row selection is unrestricted in the aperture, without a finite slew certificate. No quantum system is stored by the receiver across slots.

Fix these signal outputs. Compare against any separable parameter-independent ancillary state across the windows, independent of the signals, allowing arbitrary local measurements and classical feedforward. The metric is the trace of the classical Fisher matrix at the disk center for the two common coordinates. This comparison does not optimize the signal planes or compare against reallocating the spectator ports to signals.

Read flag occupation and private charge. For the balanced plane only private charge one carries information. Conditional thereon the two flag branches give equatorial qubits with slopes of opposite signs, aligned by a known phase flip. To see this including loader noise, each matched output mixes a signal with an independent identical gauge-invariant one-mode bath and vacuum. The resulting channel commutes with private rotations and flag phase. Before this channel the flag blocks have fixed masses and private one-electron matrices proportional to I±(xX+yY). Vacuum and double private sectors transform as scalars. Thus after the channel there are no inter-sector coherences, scalar masses remain constant and the Bloch slopes remain isotropic. This also follows by propagating the private off-diagonal and using linearity in the disk state.

Write τ=.8(1−10⁻⁷). Relative to vacuum residuals at τ, IJ bounds the nonempty normalized environment weight by 3·.8·10⁻⁷/(1−τ). The vacuum masses of the two informative sectors are τ²/2 and τ−τ²/2, and both absolute unnormalized slopes are τ²/2. Each mass and signed slope changes by at most twice the residual weight by the trace norm bound applied at the center and the opposite unit inputs. The [check](checks/online_pair.py) gives slopes in [.99,1.01] and [.66,.67], respectively, and total informative probability above .79. The upper endpoint 1.01 is a loose enclosure.

For a sector of slope k the single-record trace ceiling k² is attained by a random recorded equatorial axis, by 1819. Take k=0 for other sectors. The separable ceiling for the pair is the sum of the two mean squared slopes: grant the mixture label and sector labels, then use conditional score addition. It is attained with isotropic Fisher matrix by local readouts.

### Online measurement

Trigger only on the first weak informative branch (slope l in [.66,.67]) and first spectator charge one. Otherwise use the optimal local baseline at both times. On trigger Bell-measure the private qubit and local spectator dual rail, sending the two classical bits forward. At the second slot measure spectator charge. On failure use the ordinary second signal measurement and assign zero first information. On success correct the received spectator qubit using the Bell bits. All operations are within fixed local charge sectors. The later charge measurement commutes with the earlier operation, so the conditional channel on success can be computed using the normalized Werner pair. For a singlet the four Bell contractions leave the input up to the four Pauli corrections with equal probabilities (contracting a maximally entangled bra with a maximally entangled ket gives half the corresponding unitary). For the maximally mixed component the corrected state is maximally mixed. Thus the received slope is L=t l. No first action depends on the future charge.

If the second signal is uninformative measure the received qubit alone. Otherwise apply the following joint POVM to it and the second qubit of aligned slope k. In the symmetric basis 00, (01+10)/√2, 11 use three orthonormal vectors (1,exp(iφ),exp(2iφ))/√3 at φ=0,2π/3,4π/3, and complete by the antisymmetric projector. At the center each probability is 1/4. The triplet score vectors are (2√2/3)(L+k)(cos φ,sin φ) up to a common coordinate reflection, by the adjacent matrix elements of the two Pauli operators. The singlet has zero score. Thus the trace is 2(L+k)²/3, isotropically distributed.

### All trials counted

Relative to the second local baseline, success gains g(k)=2(L+k)²/3−k² on an informative second input and L² otherwise. The concave quadratic has its minimum on the stated interval at an endpoint. Charge and flag masses are parameter independent. With L₀=.99·.66 the gain per trigger, including the entire sacrificed first local score and all failures, is bounded below by

    .76 [.79 min_{k=.66,1.01} (2(L₀+k)²/3−k²) + .21 L₀²] − .67² > .04.

See the [exact receipt](experiments/online_pair.txt). The unconditional trace improvement exceeds .04 times the positive trigger probability, with both coordinates improved by isotropy. No success-only renormalization enters this conclusion. Even if extra labels carry information, ignoring them gives this achievable lower bound.

This is a strict local two-coordinate witness for the fixed signal experiment. It does not beat every five-port architecture. IO makes the trigger exceptionally rare, with expected triggers below 1.4·10⁻⁸ in 50000 repetitions of this fixed test. The existence proof supplies no experimentally useful effect size. OPEN. Determine whether sequential information improvement survives a finite response budget and a non-negligible trigger-rate constraint, or prove a rate ceiling for this mechanism.
