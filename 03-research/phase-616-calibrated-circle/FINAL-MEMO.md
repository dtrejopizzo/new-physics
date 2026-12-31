# CLOSED · Calibration as projection of a phase design

## Record check

[615-1](../phase-615-joint-circle-optimum/FINAL-MEMO.md) reopens with unknown contrast and transfer. [Search and direct overlap](bibliography/README.md). Unknown-contrast qubit estimation has prior art. The reversal comparator and finite quotas were added after design. [Rational check](checks/calibration.py) and [receipt](experiments/calibration.txt) verify tail and allocation inequalities only.

## CAC1 · PROVED · Uniform efficient information on labelled blocks

Consider a fixed nonadaptive schedule of independent single-record experiments. The accessible algebra on each trial is a finite direct sum of qubit blocks and phase-independent flags, with the block label readable. Equivalently allow arbitrary POVMs on block-diagonal states since cross-block effects are invisible. Index all scheduled blocks by j. Their positive probabilities p_j sum to one per trial including flags. Conditional Bloch vectors are

    v_j (cos φ_j, sin φ_j, 0),    φ_j=d_j θ + B_j λ,

with known integer rows, each row (d_j,B_j) nonzero, θ a target angle and λ nuisance angles on a torus. Unknown 0<v_j<1 and weights are constant with respect to the angles. They may depend smoothly on additional nuisance parameters affecting only radial coordinates and labels. No apparatus information about λ is available outside this model. Define efficient scalar information as the squared L² norm of the target likelihood score after orthogonal projection off the span of all nuisance scores, also for singular nuisance models.

At every fixed set of weights and radii, the supremum over fixed records of the worst efficient information over all angles is

    min_c Σ_j w_j (d_j − B_j c)²,    w_j=p_j [1−√(1−v_j²)].

An attaining record, independent of the unknowns, reads labels and uses a uniformly random equatorial axis with recorded sign on each qubit.

Proof. Refine any POVM by the label. Every directional Fisher information increases or remains unchanged by conditional score averaging. For any fixed c use the score direction θ minus c times the nuisance directions λ, ignoring all other nuisance projections for an upper bound. Independent scores add in squared norm. Its worst information is at most its torus average. Each phase is uniform under this average since at least one integer coefficient is nonzero. Apply JCO1 separately, then minimize over c. Conversely the equatorial sign record has per-block angle information G(v)=1−√(1−v²) constant by JCO2. Its mixed radial-angle term integrates to zero by reflection and its conditional scores have zero mean given the label. Therefore radial and label scores are orthogonal to every phase direction. Least squares gives the claimed expression, simultaneously for all interior radii. The recorded rotation of JCO2 realizes this sign experiment in the informative sector of the ideal six-electron model. A parameter-independent conditional ancillary law given the label adds no angle information.

The conditional radial information is (1/√(1−v²)−1)/v² by integrating cos² t/(1−v² cos² t) using the same integral. In particular G(v)/v² plus (1−v²) times radial information is one. The absence of an additional nuisance loss for phase does not imply simultaneous attainment of separate quantum optima. Unknown positive multipliers with only their product appearing cannot be individually reconstructed.

## CAC2 · PROVED · Local projection versus global aliases

For a common transfer λ and equal per-attempt weights w (including erasures and losses), the value for N attempts is Nw times the empirical variance of the applied coefficients d. For a single sign this vanishes. For signal and bypass d in {1,0} the maximum is Nw/4 at equal allocation for even N. More generally with total positive weights W_s,W_b the value is W_s W_b/(W_s+W_b) by scalar minimization. This charges bypass shots to the same budget.

With a genuine sign-reversing control d in {−1,1} and equal allocation the local value is Nw. Yet (θ+π,λ+π) gives exactly the same state as (θ,λ). Indeed equality of the labelled sign laws is equivalent to equality of each phase modulo 2π since v>0 and the first angular moment recovers v exp(iφ). With a common offset and at least two distinct coefficients the target aliases are exactly shifts by multiples of 2π/g where g is the gcd of all coefficient differences, by subtraction and Bézout. One bypass restores global identifiability but need not suppress finite-sample branch errors. Reversal must change the physical target without reversing the nuisance. Relabelling readout signs cannot implement this channel.

## CAC3 · CONDITIONAL · Finite branch identification

Use the ideal STP1 train experiment on fresh paired preparations. Assume independent trials, controllable d, stable common λ, known axes, positive unknown v≥0.9, and probability ≥0.35 of an informative flag (all six single counts). For example η=0.95 and joint preparation success 0.99² suffice. Require the bypass and reversed settings to preserve this model. This is an ideal access protocol without dark counts or calibration of finite-aperture distortions.

Use 24000 positive, 24000 negative and 2000 bypass attempts, hence 100000 attempted triples. At equal response the full record retains 24/25 of the known-offset all-signal fixed-record optimum by CAC1. Record every attempt. For a simple confidence certificate use the first 30 percent of the scheduled number in each arm as an informative quota, abstaining if missed. For each informative event let α be its effective direction with parity sign Y, so E(Y|α)=v cos(φ−α). The uniform modulo-π grid in the continuous JCO2 construction gives E(2Y exp(iα))=v exp(iφ) by cancellation of the second harmonic. The informative flag is axis independent. The quota estimator need not be efficient.

For n scheduled attempts and m=0.3n the failure bound is exp(−n/200)+4 exp(−m e²/8) for both quota and component errors ≤e, by Hoeffding for flags and for coordinates in [−2,2], extending flags beyond quota failure if needed. At e=0.11 for each signed arm and 0.4 for bypass the union bound is below 0.001. Tangent disks give angle errors below 0.19 and 0.7 respectively. Half the signed angle difference now estimates θ modulo π within 0.19. Choose the lift nearest the positive minus bypass estimate. The correct candidate lies within 0.19+0.19+0.7<π/2 of that estimate, so the lifted circular error is below 0.19. This is an estimation guarantee alone, not a simultaneous witness confidence statement. Its full-record information fraction compares equal attempts, not equal numbers of active medium applications.

## OPEN

Does a physical electron channel supply the required coefficient differences while preserving a common transfer phase? If arbitrary arm offsets are allowed they absorb every change of θ. Determine the identifiable contrast under explicit reciprocity and finite-aperture errors.
