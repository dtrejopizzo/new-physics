# Pauli frames with a charged register

## Record check
[Design](DESIGN.md), [coverage](bibliography/), [3014 A–E](../phase-3014-exchange-fold/LAW.md), [1189](../phase-1189-randomized-bank-controls/FINAL-MEMO.md). Reopen 3014-7 under a specified addressing model.

## ER3015A · CONDITIONAL · Error family
Keep 3014 and its fixed one-electron groups. In each central exchange pulse allow an additive laboratory angular Hamiltonian

    E(u)=A_x(u)⊗X + A_y(u)⊗Y + A_z(u)⊗Z

on register and active bit, with Hermitian A matrices. Condition on any classical schedule of such errors independent of fresh frame choices. Require integral ||E|| du ≤ a per pulse in operator norm. A_z=δ I/2 models bit detuning. A spurious transition L⊗|0><1| plus adjoint has norm ||L|| and fits this form. For nearest unwanted exchange links L=sum l_i |i+1><i|, L†L is diagonal so max |l_i| suffices. More generally d entries per row and column bounded by g imply ||L||≤dg by row Cauchy followed by column summation. The sum of the integrated detuning half-magnitude and this hopping bound is a sufficient a. Additional angular Hamiltonian errors, including frame-dependent terms and wrapper imperfections, have summed integrated norm ≤b per entire fold. Exclude loss outside the fixed groups. Errors may vary across folds, with no dependence on future choices.

## ER3015B · PROVED · Timed controls
Independently draw P uniformly from I,X,Y,Z each fold. Apply P to the active bit, drive P H P† for the exchange of 3014, then undo P. Each wrapper uses h=T(π/2;G,S) with the scaled 3014 envelope along the chosen Pauli axis, up to global phase. Pad I with idle time. Conjugating the exchange swaps active rails or reverses signs, leaving the norm and slew budgets unchanged if both orientations and signs are available. This availability is a hardware assumption. In the ideal moving frame the control is idle, exchange, idle. The central perturbation becomes P† E P. The Fourier interval still costs h under doubled effective caps. Worst duration is 1498h after routing with at most 998 independent fair bits per station.

## ER3015C · PROVED · Cost of moving the noise
Write ad_A for the commutator superoperator. In the ideal moving frame the register noise is unchanged. The common generator uses Q′ with the active occupation unitarily rotated by the wrapper currently accumulated. The difference Q′−Q has norm ≤1 by the difference of two projections. Both charges have diameter at most 511+499=1010. Centering at spectral midpoints gives induced trace norms ||ad_Q||,||ad_Q′||≤1010 and ||ad_(Q′−Q)||≤2. Factoring the difference of squares as A(A−B)+(A−B)B costs at most 4040, without commutativity. Duhamel with contractive channels as in 3014A thus costs ≤4040 D_c 3h per fold in trace norm to replace moving diffusion by fixed diffusion. Removing the residual Hamiltonian costs ≤2b by the commutator bound. Both estimates hold conditional on the choices. The reference channel with fixed diffusion now has no frame dependence except the central perturbation.

## ER3015D · PROVED · Quadratic error bound
Let U_P be the resulting propagator and U_0 the unperturbed one including fixed diffusion. Set L_P=−i ad_(P† E P) on the central interval and zero elsewhere. Duhamel expansion with ideal propagators around one insertion yields a first term integrating U_0(end,u)L_P(u)U_0(u,start). Its average vanishes since conjugation gives two positive and two negative signs on each Pauli component. The exact remainder integrates over v<u with integrand

    U_P(end,u) L_P(u) U_0(u,v) L_P(v) U_0(v,start).

Its induced trace norm is at most (2a)²/2 by contraction and triangular integration. This needs no truncation. Independence lets sequential frame averages compose conditional on the fixed error schedule. Include the classical failure register with its uniform output and telescope the channels. Disk risk in [0,4] costs at most twice trace norm on normalized outputs. The resulting extra risk is bounded by

    2 × 499 × (4040 D_c 3h + 2b + 2a²).

The ideal comparison uses 3014D with 3h because idle periods preserve the processed subtotal and the register still differs from it by at most one. Counting occurs after undo. The comparator and graph remain independent of the fresh choices.

## ER3015E · NUMERICAL · Joint test
With five percent independent erasure, D_c h=10⁻¹³, D_r h=4×10⁻¹², D_F h=(D_c+D_r)h, a=10⁻⁴ and b=10⁻⁹ radians, the [rational replay](checks/control.py) gives [risk below .001599387](experiments/control.txt) against .001604 at the original nominal 100000-pair budget. These are post-design sufficient budgets. The extra wrapper time requires a new diffusion budget. No measured device accuracy is inferred. The claim is averaged over local random choices.

## ER3015F · NO-GO · Escaping errors
Suppose instead the laboratory perturbation follows the command as P F P†. The moving-frame perturbation is exactly F. For a relative amplitude error on an exchange rotation of angle π/4 the first basis input has first-output probability cos²((1+ε)π/4) with derivative −π/4 at zero, unchanged by the averaging in the diffusion-free case. A register-only term also commutes with every frame. Neither admits general first-order channel cancellation here. Static detuning present during wrappers must be charged to b unless separately compensated.

## ER3015G · OPEN · Physical discriminator
Test a quasi-static detuning present throughout the wrappers and conditional exchange without assigning the wrappers a five-order tighter error tolerance. Separate the frame-independent component from command-dependent calibration by changing signs and orientations at fixed intended angle. Device feasibility and priority remain open.
