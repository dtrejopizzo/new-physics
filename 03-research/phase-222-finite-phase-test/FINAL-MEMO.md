# CLOSED · A calibrated qubit-link test with no flag exchange

## Record check

[221-1](../phase-221-sea-peak-converse/FINAL-MEMO.md) reopens with an exact finite comparison. Use [CPF1](../phase-218-calibrated-phase/FINAL-MEMO.md), [LAP1](../phase-211-logarithmic-apertures/FINAL-MEMO.md) and [sources](bibliography/). This changes the single-stream embedding of 219 to independent reference leads and independently prepared code inputs. Priority OPEN.

## FPT1 · PROVED · Sharp separable score

Each fresh trial has two early logical electron copies at x=θ+α and two late pilot copies at α, as in CPF1. Use independent secret uniform θ,α per trial with trusted scoring after the estimate. The late party alone reports the phase. One fixed-charge dual-rail qubit crosses the cut. No timing, flag, vacuum or other side message is allowed. Inputs are independent of the reference. Arbitrary separable assistance may be revealed as a common classical label, including shared randomness. No quantum resources are accumulated across rounds.

For score cos(estimate−θ) the separable maximum is

    S0 = 1/(2√2).

Indeed the two-copy shift B has two equal weights 1/(2√2), and pilot factor A₂=1/√2. For the binary POVM E,I−E the pre-pilot score is 2|tr EB|. Optimizing its phase and E gives twice the positive trace of Re(exp(iφ)B), whose eigenvalues are 0,±1/4 by the three-site path determinant. Thus F₂(2)=1/2. CPF1 allows any unassisted qubit protocol and averaging over shared labels cannot help. The binary measurement for φ=0 with estimates 0,π attains it with an independent Fourier pilot estimate subtracted. Independent local losses cannot increase this optimum.

## FPT2 · PROVED · Exact lossy reference score

Use two independent identical free chiral reference leads. On each capture one reflected pair as in LAP1, with half-filled independent receiver levels. Each pair has diagonal 1/2 and cross modulus b after loss. Correct its known phase. Measure local total charge in the two rails at each station. Call charge one a pass. No outcome is discarded.

Write p11,p00 for both passing and both failing. For each pair the probabilities of 00 and 11 in early/late order are u=1/4−b² each, those of 01 and 10 are v=1/4+b² each by the two-mode determinant. Each station passes with probability 1/2. Hence

    p11=p00=2(u²+v²)=1/4+4b⁴.

On double pass the unnormalized logical state in order 00,01,10,11 has diagonal u²,v²,v²,u² and just one conjugate off-diagonal pair connecting 01 and 10 of value −b². Indeed coherences require equal total occupation within each independent lead and the exchange term has one fermionic reordering sign. Equivalently it is u² I + 2b² times the singlet projector (meaning the sum u² I + 2b² |singlet〉〈singlet|). Its trace is p11. In either mixed-flag sector the passing rail is maximally mixed by rail exchange and fixed individual lead number symmetry.

* On early pass, measure the two signals in the four-phase Fourier POVM (vectors with entries exp(ijy), j=0,1,2 and y=0,π/2,π,3π/2, effects divided by four). Encode y by the four Pauli operations on the early rail and transmit it. On early failure, use the optimal binary measurement and transmit the corresponding computational basis state.
* On late pass, use the Bell measurement with labels matched to the singlet encoding. On late failure read the computational basis and use the binary estimate. Always subtract the pilot estimate, obtained by the same four-phase Fourier POVM on the pilots. Use fixed-charge local operations, including a local electron supply for fallback.

On double pass the identity part produces uniform labels, while the singlet gives the correct label. Each four-phase POVM has first harmonic A₂ by summing fourth roots of unity (the index differences are at most two). Thus the unnormalized contribution is 2b² A₂²=b². On either mismatch the decoded phase is uniform on opposite labels or all four, giving zero score. Double failure contributes p00 S0. Consequently

    S(b)=b² + (1/4+4b⁴) S0.

At b=0 this particular decoder loses to the optimal unassisted one. The gain requires b²+4 S0 b⁴>3 S0/4, so a nonzero cross covariance alone is insufficient. Dephasing the early occupations makes the resource separable and FPT1 applies even after reoptimization.

## FPT3 · CONDITIONAL · Fresh-trial decision

Assume the reference of LAP1 with logarithmic length 64, R≤β/100 and intensity transmission 99 percent on each side into half-filled receivers. Then b>0.488. Assume independent heralded survival of each code electron with probability at least 0.999. If any early code copy is missing, randomize the early label within the chosen alphabet. If a pilot is missing, give a uniform estimate. Early randomization removes x dependence and hence the score. The link still carries exactly one electron. Assume the remaining full conditional record law differs by at most 0.001 in TV from the corresponding model on each trial under either hypothesis, uniformly in previous history. This tolerance includes control errors and is an assumption, not a calibration inferred from the test.

The null conditional mean is below 0.35556 and the specified alternative above 0.403109, by S0+0.002 and 0.999⁴ S(0.488)−0.002 respectively. Declare a separation if the average score exceeds 0.38 over 20000 trials. Each one-sided error is less than 1/200. Indeed the log moment generating function of a centered conditional score has second derivative equal to the tilted variance ≤1 by support in [−1,1]. Integration twice and iteration give the exponential bound exp(−trials × gap²/2) by Markov optimization. See [exact arithmetic](checks/) and [receipt](experiments/). The π bound used there follows by integrating x⁴(1−x)⁴/(1+x²) over [0,1], giving 22/7−π>0.

Count 40000 signal preparations, 40000 pilots and 20000 link uses. These are 20000 joint trials with two reference pairs per trial, four additional reference mode captures each trial. The 100000 count includes code preparations and transmissions only. It does not count every gate, background electron, reservoir reset or any independent apparatus characterization. If counting individual reference captures as additional preparations the total exceeds that budget. No experimental observations are asserted.

## Physical boundary · OPEN

For a=R exp(−64) the inverse passive capture needs peak ΓR≥(2η/64) exp(32) already at the logarithmic midpoint by SAP2. More strongly at x=a exp(1), ΓR≥(2η/64) exp(63) sin²(π/64). Since sin(π/64)≥1/32, η=0.99 and exp(1)>2, this exceeds 2^47. This certifies that the exhibited gate has an extreme dynamic range. It is not a lower bound on every implementation. No validated hardware, realistic shot-time estimate or universal gain over all receivers follows. Next optimize mirror coherence under a direct peak cap to decide whether this finite test can be practical.
