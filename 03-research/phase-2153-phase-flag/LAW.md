# A collision flag and a two-copy reconstruction test
## Record check
[Design](DESIGN.md), [screen](bibliography/), [aperture](../phase-2101-state-budget/LAW.md), [plateaus](../phase-2099-chiral-return/LAW.md), [weak comparison](../phase-2152-sphere-transfer/LAW.md). The budget was tightened after exploratory calculations. No novelty claim for flag correction, two-copy tomography or their combination.

## PF2153A · CONDITIONAL · Changed apparatus
Use SB2101B's continuous positive-band two-mode family with identical independent incident qubits of unknown Bloch vector |s|≤R=.15. Score squared Euclidean error. Keep its ideal finite-window loader of power .99 and coherent reload, but replace the downstream splitters, the old correlated bath pair and the additional output sign noise. Route both signal rails directly to equal capture and a third spectator rail to counting. All have known efficiency e. Loss is independent erasure with vacuum detectable, no false clicks. Assume nondestructive signal charge heralds, calibrated orbital rotations, two-copy storage and charge-preserving controlled phases. Costs of building these devices remain open.

Use DR2099D's driven finite-range chiral model, with integrated phase π on both second-rail lobe rectangles when the spectator packet is occupied. Explicitly use πℏ times a nonnegative smooth temporal pulse of integral one times the two smooth comoving cutoffs, each one on the corresponding packet support and zero outside bounded neighborhoods. The two disjoint second-rail cutoffs are summed. Along each doubly occupied characteristic integration gives phase −1, with no shape distortion there. All other words are free. Thus a fresh spectator occupation D implements Z^D on the two-rail qubit. Use independent Bernoulli occupations of arbitrary unknown probability p, including 1/2. This is a prescribed interaction before access. Neither side may deactivate it, encode across different inputs before it or access the flag producer. The physical embedding assumes the same ideal transfer to compact comoving modes as SB2101. It does not postulate compact temporal support of the original bandlimited state.

## PF2153B · PROVED · Strong reference within this interface
Permit classical adaptation between unrestricted raw individual POVMs (including the original marginal choices), individual flag-assisted measurements, and quantum storage of any number of postcollision signal-only outputs without their flags. At p=1/2 each unflagged output has been completely dephased in the chosen rail basis. Its channel measures one input then prepares a known diagonal state. Hence even arbitrary later quantum processing of such states can be simulated by storing the classical outcomes and preparing the states as needed. The individual paths must output only classical data before the next quantum processing stage. This excludes coupling a fresh raw coherent input to a memory. Settings can depend on all previous classical results. Grant the reference ideal detection for the converse.

Each single-copy outcome law is its central law times 1+v·s, with |v|≤1 and mean v zero. Its Fisher trace is at most 1/(1−|s|²): replace |v|² by one and bound 1/(1+v·s) by the chord on [−|s|,|s|]. Conditional information adds. With prior proportional to (1−|s|²/R²)² on the ball the prior Fisher trace is 42/R² by radial integration. Integration by parts gives inner product three between error and joint score in expectation, then Cauchy gives the normalized minimax lower bound

    N risk ≥ 9 / (1/(1−R²)+42/(N R²)).

This also covers raw individual controls with arbitrary auxiliary states independent of s. Coherent pre-collision bypass followed by collective measurement would invalidate this comparison.

## PF2153C · PROVED · Calibration without knowing p
Write q=.99 e for signal survival. On a spectator click apply Z to the surviving signal. On no click apply a random phase sign of mean r=e/(2−e), independently each trial. For D=0 the corrected transverse multiplier averages to r. For D=1 it is e−(1−e)r=r. Conditional on survival the corrected state therefore has vector t=M s with M=diag(r,r,1), independently of p. This rule sacrifices some contrast to avoid a calibrated bath. Discard the spectator record after correction. No information is assigned to a lost signal.

## PF2153D · PROVED · Pair instrument
Form N/2 disjoint pairs. If both survive use the six projectors onto parallel spinors along the signed Cartesian axes u, each weighted by 1/2, and the singlet projector. Indeed expanding (I+u·σ)⊗²/8 and summing gives (3I+Σ σ_i⊗σ_i)/4, the symmetric projector. Here spinors refer to the orbital qubit. Parallel outcome probabilities are (1+u·t)²/8. Report vector W=2u on those outcomes and zero on the singlet. With one survivor measure a uniformly random Cartesian axis, reporting the signed unit vector. With none report zero.

Set m=q²+2q(1−q)/3. The mean of W is m t by summing opposite signs. The estimator averages M⁻¹W/m over pairs then projects onto the ball. In the double-survival case the second moment of M⁻¹W is Σ_i (1+t_i²)/M_ii² = 2/r²+1+|s|². In the single case it is (2/r²+1)/3. Thus a conservative bound, relaxing |s|² to R²/r², is

    N risk ≤ 2[(2/r²+1)m+q² R²/r²]/m².

No asymptotic approximation or conditioning on a favorable survival count enters.

## PF2153E · CONDITIONAL · Resource and noise contract
The seven rank-one effects define an isometry from four amplitudes into eight by stacking their weighted bras and a zero row. Extend its columns to a unitary on three dual-rail bits with one fresh ancillary electron. This is charge preserving. To see finite synthesis, eliminate with two-level row rotations. Map any two words to adjacent bit strings by transposing along a simple cube path up to the penultimate vertex, apply a doubly controlled one-bit rotation, then undo the path. Such a rotation with target U and controls a,b uses controlled V from b, XOR a into b, controlled V* from b, undo XOR, controlled V from a with V²=U. The net exponent is b−(a xor b)+a=2ab. Negative controls use bit flips. Diagonalizing a one-bit unitary reduces each controlled gate to orbital rotations and occupation phases. This establishes ideal finite gate access only.

At N=40000 the budget includes at most 40000 spectator electrons and 20000 readout ancillas. These count explicit packet electrons, excluding reservoirs, heralding hardware and control energy. Only two signals must be stored at a time. Grant total variation error ε≤.0001 on each reported pair conditional on every history and s, relative to D, including signaling, storage and readout errors. Map invalid records to zero. The vector norm is bounded by A=2/(rm), so conditional drift is at most 2Aε. The conditional centered second moment is bounded by the ideal raw second moment plus 4A²ε, by comparison of bounded expectations. Orthogonal martingale increments and triangle inequality give a bound on √(N risk) of

    √(upper_D + 8A²ε) + 2√N A ε.

This tolerance has not been established for a laboratory device. The reference bound assumes exact dephasing at the adversarial bath. A systematic phase offset that leaves coherent information in its memory requires a separate converse.

## PF2153F · NUMERICAL · Finite comparison
[Code](checks/control.py), [output](experiments/control.txt). Rational upper and lower comparisons, square root rounded up on a 10⁻¹² mesh. The normalized reference lower bound exceeds 8.413695.

| Capture | Ideal normalized risk upper | Guaranteed saving | With conditional variation |
|---|---:|---:|---:|
| .90 | 9.360831 | inconclusive | inconclusive |
| .95 | 7.527471 | 10.5331% | 4.1116% |
| .98 | 6.642945 | 21.0460% | 15.5997% |
| 1 | 6.126178 | 27.1880% | 22.2992% |

A negative certificate at .90 is not an impossibility theorem.

## PF2153G · PROVED · Attribution control
The joint state after the ideal collision is exactly a mixture of the two signal states ρ and ZρZ with orthogonal classical flag values. A classical random phase switch with the same lossy side record reproduces the entire preparation and therefore all later probabilities. The result needs no entangled spectator or failure of a classical noise model. The gain over individual measurements uses a collective pair POVM. A raw coherent bypass with memory could simulate the entire channel by attaching the independent flag itself. The result does not establish dominance over such a bypass or isolate non-Gaussian many-body leverage.

## PF2153H · OPEN · Gate
This is a finite conditional benchmark for a changed chiral architecture. Next test shared phase errors in the reference and receiver and price the two-copy implementation including charge heralding. Independent priority, feasibility, bandwidth and the broader macroscopic gate remain open.
