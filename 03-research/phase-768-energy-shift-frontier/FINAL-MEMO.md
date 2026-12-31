# CLOSED · Energy prices unbounded spectator counts

## Record check

[767](../phase-767-smooth-contact/FINAL-MEMO.md) requires a uniform sector bound. Use instead a mean incoming kinetic budget and a linear shift law without saturation. [Search limitations](bibliography/README.md), [check](checks/energy.py), [receipt](experiments/energy.txt). Numerical budgets and the concentration example are post-design. They are specifications in model units, not measured device parameters.

## ESF1 · PROVED · Energy to record stability

Use the spin-polarized Dirichlet boxes, empty dots, conserved rail-plus-dot numbers N_i and terminal count effects of [765](../phase-765-detuning-reversal/FINAL-MEMO.md). Indices include all twelve rails per slot. At the entrance to readout assume the total expected orbital kinetic energy in units of the fundamental E₁=ℏΔ/8 is at most B, including passive ancillas entering these ports. The bound can be averaged over the parameter-independent schedule at each input. On one rail with n particles the lowest kinetic sum is Σ_{k=1}^n k²≥n³/3 by exclusion in the sine basis. The quadratic form inequality therefore gives Σ_i E N_i³≤3B, including entangled inputs and coherences between number sectors.

During a pulse of duration T take a dimensionless static detuning

    λ_i(N)=T [b_i+Σ_j C_ij N_j],

where |b_i|≤b and both absolute row and column sums of C are at most κ. Interactions are within slots. Write u=bT<.08, k=κT, a=.08−u. The additional known spectral bias of SMC1 is separate. Set X_i=TΣ_j |C_ij| N_j. Convexity with row weights completed by a zero atom and summation using column sums give Σ_i X_i³≤k³Σ_j N_j³. The zero-coupling case follows directly.

For analysis only clip each λ_i to [−.08,.08]. No physical clipping or charge measurement is used. The change in its value is at most (X_i−a)_+ ≤ 4X_i³/(27a²), since (x−a)/x³ peaks at 3a/2 on x≥a. Within a fixed charge sector the generator difference is a sum of these signed changes times dot occupations. Subtracting the scalar midpoint on each dot bounds its integrated norm by half the sum of absolute changes. Duhamel and pure-state trace distance, with purification for mixed states, bound total variation of the entire terminal record by this norm. The same holds with external memory since sector dephasing does not change terminal count statistics or conditional memory states. Sector probabilities agree before the two evolutions. Averaging yields

    TV ≤ 2 B k³/(9 a²).

This is a block bound, not a single-shot allowance. It tolerates large shifts on rare sectors and does not grant the comparator their hidden charges. It does not apply to coupling through instantaneous dot occupancies that fails to conserve the stipulated static shift.

## ESF2 · CONDITIONAL · A common finite-resource interval

Let M=100000 and B=12M. Retain all MLS3 and SMC3 assumptions other than the sector cap. In particular use a fixed passive network conditional on the loss schedule, 2 percent expected raw bypass, the same twelve terminal dots, ordinary transmission .11 and iid transparent-slot probability .00001. The interaction energy unit E is the repulsion at pitch D. In time units ℏ/E let τ=TE/ℏ and set ℏΔ/E=1000. Require w/D≤.004, bℏ/E≤1/600, κℏ/E≤1/240000. Use any 10≤τ≤12. These choices do not identify a material or establish the required electrostatics in a chip.

The active arm loads six ground orbitals per slot. Its kinetic budget follows even with the preparation gates on: the static rail biases including splitting errors have total norm below 13E on the six-register sector, and the positive Coulomb potential lies between zero and 15E. The change in total energy from the six trapezoidal hopping pulses is at most 6E by integrating their derivative norms (two ramps per slot of height at most E/2). This work identity follows first for finite sine truncations by differentiating the energy expectation; convergence on the initial state follows from bounded perturbation evolution and strong convergence of the truncated bounded potentials, with lower semicontinuity of the kinetic form. Removing the static terms at the end thus gives kinetic expectation below 6E₁+50E per slot, less than 12E₁. This assumes no extra kinetic kick at handoff. For the passive arm B is a resource constraint on the actual state incident on the contacts, not a limit on the number of orbitals.

On active inputs each charge is at most one, and even the looser u+6k<.08 holds. Thus SMC3 gives active risk below .000101 unchanged. On passive inputs ESF1 allows comparison with the clipped apparatus of MLS3. The prior square of half-width .2 bounds loss of a projected estimator by .32, so the Bayes floor .000115 drops by at most .32 times the TV bound. At τ=12, a≥.06 and k≤.00005 give TV≤.000009260. The penalty is increasing with τ. The actual passive minimax floor exceeds .000112 throughout the interval. No inference about an unconstrained high-energy passive source follows.

### Drive accounting

In angular frequency units E/ℏ and slew units (E/ℏ)², the four-lobe coupling and additional dot bias have peak and slew bounded respectively by

    2A/τ, 8πA/τ², 4s²A²/(1000τ²), 32πs²A²/(1000τ³).

All decrease with τ. At τ=10 they lie below 1, 1.2, .0005 and .0012 respectively. These are per-port readout limits. Preparation separately uses hopping peak .5 and slew 1000, with static biases and preparation time below 42 as in UDR1. The combined preparation and transfer time is below 54 in these units, excluding reset, switching and final counting. Slew is not a hard spectral bandwidth guarantee.

For other budgets intersect the four inequalities above (replace 1000 by ℏΔ/E) with ΔT≥10000, u+6k≤.08 and the desired positive risk margin

    .000115 − .32·2 B k³/(9(.08−u)²) > .000101.

This gives a sufficient control window only. A separate necessary bound for any single dot pulse follows from differentiating its occupation probability p in a one-electron sector. With dot-to-rail matrix element of norm |Ω|, |p'|≤2|Ω|√(p(1−p)) by Cauchy–Schwarz. Integrating by continuity from p=0 gives arcsin√p(T)≤∫|Ω|. For a pulse starting and ending at zero with peak W and slew S this integral is at most min(WT,ST²/4) by the two endpoint cones. Hence duration cannot be decreased freely at fixed drive budgets. This does not show the four-lobe schedule is optimal.

## ESF3 · NO-GO · Mean energy does not imply a hard sector cap

At τ=12 choose one off-diagonal C entry and a baseline saturating the positive bounds. With probability 1/2000 route 1300 independent ground-state ancillary electrons into the first 1300 sine levels of a spectator rail by a one-particle isometry extended to a unitary. Leave its target occupied and arrange that the spectator starts with one of the 1300 electrons. Otherwise keep all 6M electrons in ground orbitals on separate rails. This is a randomized passive preparation with expected kinetic cost 7732709/8 in E₁ units, below B. On the concentrated branch the shift is .02+.00005·1300=.085. The old uniform hypothesis fails, while the record comparison above still applies. The example assumes access to energy for passive mode conversion, charging the incident kinetic energy only.

Next test whether geometry enforces the small differential coupling and whether rail-to-dot switching can be continuous without violating the transfer budget. An empirical feasibility claim and all grand gates remain open.
