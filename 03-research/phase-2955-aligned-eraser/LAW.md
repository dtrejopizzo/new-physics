# Unknown auxiliary axis and a signed angle
## Record check
[Design](DESIGN.md), [screen](bibliography/), [eraser](../phase-2954-drift-eraser/LAW.md), [source](../phase-2953-capacitive-spill/LAW.md). Reopen 2954-7 with a new probe setting and paid frame alignment. Operating constants selected analytically before data.

## AE2955A · CONDITIONAL · Access and price
Keep DE2954 local access with one fixed target angle modulo 2π. Assume an unknown stationary memoryless binary dot observable D=bI+d·σ with |b|+|d|≤1 and |d|≥.999, arbitrary orientation. Effects are (I±D)/2. Trust the dot input states, handed Pauli axes and controllable unitaries before detection. The detector interacts only with the auxiliary system, discarded after readout. Assume the same response on standards and entangled inputs. Reserve 21000 isolated dot standards and 6000 known logical Z=+1 interaction probes with the same angle as the targets, without load failures on these prepared standards. They carry no disk signal. Keep 10000 pilot, 32000 target and 30500 validation shots. Total 99500 attempts, 69000 auxiliary bit measurements. Include the previous alarm price, thermal and dark budgets conservatively on all attempts. Additional trusted preparation, rotation and reset must fit the schedule. No laboratory throughput is inferred.

## AE2955B · PROVED · Orientation
For each axis j choose independent fair signs on 7000 eigenstates and average sign times output, giving unbiased d̂_j despite b. Conditional on the ideal supplies, Hoeffding and a union bound give failure probability ≤6 exp(−7000·.06²/2) for simultaneous coordinate errors at most .06. Put n=d̂/|d̂| with arbitrary default at zero. On the good event d·n>0 since the error norm is smaller than |d|. The perpendicular component has norm ≤√3·.06 because d̂ is parallel to n. Thus w=d·n≥√(.999²−3·.06²)>.993.

## AE2955C · PROVED · Effective instrument
For desired Pauli axis A=X or Y, rotate A to n by a trusted unitary. Before that rotation apply an independent uniform Pauli P and multiply the reported sign by the conjugation sign of A under P. Forget P after relabeling. In the signed average the bias cancels and every orthogonal Pauli coefficient cancels by orthogonality of the four sign columns. The surviving observable is wA with the same w for both axes. The resulting effects equal ideal A measurement followed by symmetric bit flips of probability (1−w)/2. This identity holds for the unnormalized conditional signal states too, since tracing out the dot replaces each local instrument by its effect. It would not justify reusing the measured dot. Hide the auxiliary output until answer lock. Use X on the original pilots and targets. On the good event raw pre-wait modulus ≥.998 ensures corrected modulus ≥.99. This is a stronger raw visibility assumption than in 2954. Conditional on the calibration, DE2954D applies with common unknown w, so pilot division cancels it.

## AE2955D · PROVED · Signed recovery
On the added probes a known +1 rail prepares exp(−iχZ/2)|+⟩ on the auxiliary dot. Its Y mean is sin χ. Form V from the mean corrected X bit on successful targets and the mean corrected Y bit on the 6000 probes, where corrected means Pauli sign relabeling only. Conditional on positive target success count k and calibration, the expected vector is w(cos χ,sin χ) by DE2954C and branch-independent survival. Its trace variance is ≤1/k+1/6000. The direction identifies χ modulo 2π without dividing by the pilot estimate. Return a fixed direction on zero count or zero vector.

Write Δ∈[0,π] for circular error. Normalizing V changes direction from the true unit vector by chord at most 2‖V−E V‖/w by the triangle inequality, including the zero default. Since Δ≤π/2 times chord, with s=.225, m=32000 and f the orientation failure bound,

    E Δ² ≤ π²[(inv(m)+1/6000)/.993² + exp(−ms)+f+ε].

Here inv(m) is the LA2941D reciprocal-count allowance and ε the full supply TV. No target bit independence from the disk estimator is required.

## AE2955E · PROVED · Risk transfer
Condition on the ideal comparison calibration first. Add 4R² f to stored disk risk by projection, f to validation miss, and transfer bounded losses once using ε. Validation size is unaffected by standards independent of the fresh challenges. For the immediate lower bound fix χ=0 and a stationary detector, where all extra observations are parameter independent. Adaptive use as random seeds cannot enlarge the class of arbitrary immediate POVMs with classical histories. Thus the weaker CT2952D invariant floor still applies with increased transfer range. Both classes have identical resources. For example with combined loss equal to priced disk error plus .01 times circular squared error, the immediate lower persists by positivity and the stored upper increases by less than .00003374.

## AE2955F · NUMERICAL · Certificate
[Rational replay](checks/control.py), [output](experiments/control.txt). Orientation failure below 21 ppm in the comparison. Actual circular MSE <.003374 rad², stored priced disk error <.000675, immediate priced disk minimax floor >.000738. Consequently combined stored risk <.000709 at the illustrative weight in E. Size <.010012 and miss <.006246. These are bounds under A and C. They do not demonstrate macroscopic gain.

## AE2955G · NO-GO · Handedness
If the extra probe Y convention has unknown sign h=±1 relative to the source, the probe law depends on h sin χ. Replacing (χ,h) by (−χ,−h) preserves that law and the DE2954 X instrument since its negative branch changes only by global phase. Dot standards in the detector frame cannot resolve a missing relative sign on the probe path. At χ=π/2 the two possible angles are antipodal. Their average circular squared loss at any reported direction is at least π²/4 by triangle inequality. This obstruction requires an untrusted link between frames and does not apply under A.
