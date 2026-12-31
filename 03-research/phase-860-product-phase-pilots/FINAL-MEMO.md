# CLOSED · Separable preparation and the cost of absolute alignment

## Record check

[859](../phase-859-shared-phase-budget/FINAL-MEMO.md) SPB2 used coherent amplitudes across charge sectors without a port separability constraint. [777](../phase-777-adaptive-phase-reference/FINAL-MEMO.md) used two-level pilots for a different test. Here retain SPB3's full disk, selected faults and independent pilot readout. [Search limits](bibliography/), [certificate](checks/pilot.py), [output](experiments/pilot.txt). We selected three uniform ports after inspecting the one-through-nine scan. The planned polarization randomization was unnecessary and is not used.

## PPP1 · PROVED · A separation for alignment alone

Give the receiver the apparent point w=1 as in SPB1. Estimating the source is equivalent by conjugation to estimating e=exp(iα) under uniform α. With sixteen separable port inputs, each spanning charges 0 through 192 once, the mean squared error of any normalized always-report measurement and complex estimate g is at least

    1/(1+16·192²).

Indeed reveal the mixture index of a pure product decomposition for free. For a product component let ψ be its rotated vector and G the sum of local charges. Its variance is at most 16·192²/4 by independence and the midpoint bound. For any POVM effect density E, the absolute derivative of the probability density is at most twice the product of the norms of E^(1/2)ψ and E^(1/2)(G−〈G〉)ψ by differentiation and Cauchy–Schwarz. Integrating the squared derivative divided by density gives Fisher information at most four times the variance. Use the finite-span trace dominating measure as in SPB1, setting score S to zero at density zeros where the derivative vanishes. A fixed downstream signal gives only an induced POVM. This argument includes arbitrary joint readout and classical randomization, with no prior entanglement between ports or through auxiliary systems.

Project g to the disk without loss. By periodic integration by parts E[g conjugate(e) S]=i E[g conjugate(e)]. Since E S=0, the expectation of (g−e) conjugate(e) (1+iS) equals −1. Cauchy–Schwarz gives the stated bound componentwise and hence for mixtures. No unbiasedness is needed. This is unconditional, not a guarantee for protocols selected by pilot success.

Scaled by 100000 this exceeds 0.169, whereas SPB2's joint sine state achieves less than 0.106. Therefore matching that alignment performance requires nonseparability within this resource model. This alone says nothing decisive about beating the disk benchmark.

## PPP2 · PROVED · Product reference and joint phase measurement

Use sixteen distinct ports in fixed fermionic order, one electron each, with normalized positive equal amplitudes on bins 0,...,191 for three ports and on bins 0,192 for thirteen. Each bin is represented by the positive-energy packet of EDG2. The product in the one-particle-per-port tensor identification is a single Slater determinant. Local coherence is required. The squared masses p_j of the total charge are coefficients of

    (1+x+...+x^191)^3 (1+x^192)^13 / (192^3 2^13).

Take the unit projection of the input into each populated charge sector as its basis vector. The unknown rotation multiplies this vector by exp(i j α). Apply SPB2's discrete Fourier POVM on the span, with 3074 outcomes to prevent first-harmonic aliasing (maximum charge 3069). Its first moment is a exp(iα) for a=sum_j sqrt(p_j p_(j+1)) by discrete orthogonality. Report a exp(−it) A on independent receiver output A. The exact risk split of SPB2 holds with a. This measurement is joint across pilots. Preparation separability does not establish local implementability of the POVM.

The check convolves integer masses and rounds each unnormalized square root down on a 10^−24 grid by integer square root. Adding one grid step per term before normalization bounds the opposite endpoint. Thus 100000(1−a²) lies between 0.194779 and 0.194780. With one uniform and fifteen endpoint pilots the same decoder instead exceeds 34, ruling out that decoder at unit radius even given w exactly. This is not a converse for all decoders.

## PPP3 · CONDITIONAL · Preserving the disk advantage

Retain all assumptions and resources of SPB3 except the pilot design. In [854](../phase-854-balanced-reference-pooling/FINAL-MEMO.md) the eight conditional secondary variances for angle γ_i and secondary coordinate v equal

    1/2 + cos²(γ_i)/4 − v² cos²(γ_i)/2.

Bound only the negative term by −r²/2. The mean of cos γ_i averaged over the eight sites and paths is cλ by independence of the initial even pointer angle and kicks as in [849](../phase-849-pointer-phase-noise/FINAL-MEMO.md), with c=10/11 and λ≥l=2L−1 on the certified class. Jensen gives a mean square at least c²l². Conditional independence and nonnegative squared sum mean therefore give E[S_z²]≥4+2c²l²−4r². This lowers the BRP3 upper bound on the lowering-raising expectation by 2c²l² and hence the scaled risk constant by 2c²l²u. It changes neither primary concentration nor the secondary corruption coupling.

With C,B,u,L and extra allowances as in SPB3, use h=−B−32u−upper where upper bounds 100000(1−a²). The rational check proves h positive and

    C+(12−2c²l²)u+9u²/h+extra < 3.932270.

Thus the disk comparison below 3.94 survives at 100000 electrons including 16 pilots even though pure alignment is demonstrably worse. The selected secondary fault budget remains nine per million. Pilot losses, bandwidth synthesis and independent validation of fault rates are not included.

## OPEN

Can portwise measurements and classical feedforward replace joint pilot detection under the same cost? The result does not demonstrate a macroscopic gain or certify hardware. All four gates and priority remain open.
