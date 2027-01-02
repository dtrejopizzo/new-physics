# A static readout with randomized rail controls

## Record check
[Design](DESIGN.md), [screen](bibliography/), [direct twirl](../phase-2932-direct-twirl/LAW.md), [setting audit](../phase-3007-setting-audit/LAW.md), [issuance](../phase-3006-issuance-power/LAW.md), [risk](../phase-3005-observable-gain/LAW.md). Reopen 3007-7 by removing the physical switch at the noisy output. Trust moves to earlier passive controls. The reference allocation and pass cut are post-design choices.

## AS3008A · CONDITIONAL · Channel split
Keep the stable graph experiment and sorter with ideal flags, unknown constant parameters and faithful zero detection. Require a trusted one-per-station gate. On other occupations the signed output is zero. On the active sector allow a fixed memoryless binary product readout with expectation operator D on the two rail qubits, −I≤D≤I. Require identity action on unresolved labels, the same D for standards and signals, and no classical access to control choices. This includes arbitrary static coherent mixing and biased reports in that sector. Locality is a separate assumption for a local explanation. The signed receiver uses only the averaged output, discarding auxiliary randomization after sign correction.

For example a static number-preserving interferometer per station followed by occupation difference gives D=(U_A* Z U_A)⊗(U_B* Z U_B). More generally the effects (I±D)/2 admit the isometry mapping ψ to the direct sum of their positive square roots applied to ψ. The norm identity follows by summing the effects. This latter representation need not be a passive local device.

## AS3008B · PROVED · Programmable effects
Write X_θ=cos θ X+sin θ Y, R_θ=diag(1,exp(iθ)), and B±=(Z±X)/√2. Target the fixed product P=Z⊗B+. Apply W_A=B+ R_α* for x=0 and I for x=1, and W_B=Z^y R_β*. Then W* P W is precisely A_x⊗B_y of RW2633C by B+ Z B+=X. The fair bits x,y are recorded at this trusted input, not inferred from a noisy output branch.

After W choose independent uniform local unitaries from (I,Z,X,Y) and (I,B+,Y,B−), respectively. Multiply the measured product by the two conjugation signs of Z and B+, then by (−1)^(xy). For each local frame, conjugation fixes the identity and its own axis and reverses the two perpendicular axes. Orthogonality of the four sign columns leaves only the target tensor in the signed average. Hence before the last setting sign the effective operator is

    γ W* P W,    γ=Tr(D P)/4,    |γ|≤1.

The bound follows by evaluating the diagonal in the eigenbasis of P. A ternary signed law with trusted zeros and binary active outcomes is fixed by this mean on the active sector. Four fresh private random bits per active pair suffice for the averaging. The unitaries are two-mode rotations and phase shifters. Each station needs at most one balanced mixing operation per trial in these frames, in addition to phases and permutations. For instance B+ is the real balanced matrix with rows (1,1) and (1,−1) divided by √2. Extend all gates by identity on unused orbitals. No bandwidth or control fidelity is inferred.

## AS3008C · PROVED · Which comparisons survive
For γ>0 the signed cells are exactly IF3000A with k=γ(p²+(1−p)²)μ/√2, including the y-dependent term. The overlap inequality √2 k≤μ still holds. An ideal static Z measurement on A and a B axis tilted from B+ by θ give γ=cos θ. A common scalar error need not be inverted. The pre-control graph sees only the user settings, and auxiliary frames are discarded by both receivers. The compressed comparator receives the resulting signed experiment with all true constants known, but no y proxy or auxiliary frame bits. Its ceiling need not apply if it can bypass the averaging circuit.

For a Gaussian null on the analyzed modes the signed mean is bounded by |γ|/(2√2) using HM2996C and true total gating, even when D is joint. For a local null require that the physical responses be local after independent settings. The ordinary signed ceiling is then 1/2 by deterministic tables. A joint readout is not a locality test without that extra condition. Neither statement infers locality from the standard data.

## AS3008D · PROVED · Pay for orientation
Use 20 trusted two-electron product standards |0,0⟩ directly at the rail interface, W=I and no final setting sign. Count a reference pass if at least 15 corrected products are positive. Their mean is γ/√2. If γ≤0 this passes with probability ≤21700/2²⁰. If γ=1 it passes with probability above .938857. The standard is a check of the sign, not tomography of D.

Use 49990 graph rounds costing two pairs each, for 100000 pairs including the standards. Always compute the OG3005 estimator. Require the reference pass and IP3006 count and sign gates for issuance. For γ≤0 the standard alone controls false issuance. For γ>0 outside the sufficient regime η≥.95 and k≥.655 use IP3006 with the adjusted count tail in E. The uniform false certificate bound remains below .05, without a union bound across mutually exclusive parameter cases. At γ=1 and the original nominal source the pass probability exceeds .59 by independent standard preparation and the .638 lower bound with the updated count tails. This last number is for the ideal alignment example only.

## AS3008E · NUMERICAL · Resource comparison
[Exact replay](checks/control.py), [output](experiments/control.txt). Use N=49990η⁴/4 for signal counts in the reciprocal and shortage bounds but retain the original score requirement gk·12500η⁴. The standards earn zero score. The minimum normalized score slack over the 2650 rectangles exceeds .000097. The compressed lower bound still grants 50000 graph rounds. Thus the full risk remains below .931 times the oracle lower bound in the stated regime. The count exponents at η=.95 and .97 still exceed 4 and 11, with the shortage exponent above 55. The conditional binomial bounds do not change. The calculation counts injected pairs only, excluding the engineering cost of the trusted controls and standards.

## AS3008F · NO-GO · Errors before the trusted frame
Insert an unknown fixed phase R_δ on the first signal just before W, with the reference |0⟩ unchanged. The relative target phase shifts by δ, while the standard law is identical. Opposite changes of target and offset preserve every conditional outcome including the stored setting. Thus even a perfect orientation pass cannot certify absolute phase alignment of the preceding gates. The proof in B also fails if D depends on the chosen frame.

## AS3008G · OPEN · Physical reference
Determine what phase-sensitive standards, interleaving and shot allocation can control pre-frame phase shifts. This construction does not validate an existing switch, or certify common-mode drift from duplicated logs.
