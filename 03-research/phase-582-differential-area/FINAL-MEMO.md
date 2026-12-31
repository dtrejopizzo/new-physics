# CLOSED · Differential area and the parity alias

## Record check

[581-1](../phase-581-dispersion-slew/FINAL-MEMO.md) reopens for area drift. [SCB1](../phase-567-streaming-clock-budget/FINAL-MEMO.md) already covers absolute residuals through 5·10⁻¹⁰. [Search](bibliography/README.md). Threshold and attack selected after design. No priority claim.

## DAR1 · PROVED · Fit and taper

Let A_i=2π·2^i/B, B=2²¹, i=0,…,57. Write measured extra areas as A_i+d_i. The smallest maximum absolute residual after fitting a common fractional clock |c|≤γ=10⁻⁷ is

    max(0, max_i (|d_i|−γA_i), max_{i,j} |A_j d_i−A_i d_j|/(A_i+A_j)).

Indeed at radius h the intervals [(d_i−h)/A_i,(d_i+h)/A_i] and [−γ,γ] must intersect. Pairwise intersection suffices by comparing largest lower to smallest upper endpoint. Clearing denominators gives the formula. This is a deterministic diagnostic for known areas. Estimation error in those areas must be added separately.

Fix such a fit and write r_i=d_i−cA_i. Require a single area vector per shot independent of the within-shot bit record and energy. Consider the ideal extended [SSA](../phase-566-streaming-spectral-audit/FINAL-MEMO.md) circuit before feedback rounding. The binary path j acquires the additional phase −u Σ_i r_i x_i(j), x_i its bits. The ideal sequential Fourier rows on a fixed transcript multiply the same columns as the full transform, since the extra phase depends only on j. Hence the norm after selecting any bins is controlled by the input vector difference.

Write P_n for the coefficient of degree n(m−1)/2 in (1+…+z^(m−1))^n for even n, m=2⁵⁵. The eightfold coefficient is maximal at its center: it is a convolution of two identical fourfold sequences and Cauchy–Schwarz bounds it by their squared norm, attained by reflection symmetry there. Its squared normalization is P_16 by the same symmetry. Thus the squared taper weights are at most R=8m P_8²/P_16 times uniform. The [integer calculation](checks/area.py) expands (1−z^m)^n/(1−z)^n and gives R<5.38.

For each energy remove the common phase −u Σ r_i/2. The chord inequality bounds squared vector error by

    u² R E_uniform[(Σ r_i(x_i−1/2))²] = u² R Σ r_i²/4.

Here all 2⁵⁸ bit strings occur under the comparison measure. No independence of hardware errors was used. This rephasing is only used for the full-time upper effect.

## DAR2 · CONDITIONAL · Uniform absolute budget

Take h=5·10⁻⁸ in graph time. Keep SCB1 feedback and other isometry budgets. Compare the imperfect extended circuit to the exact Fourier circuit with the same areas by telescoping those other errors first. Outside the guarded cells below B−1, DAR1 and SCB1 bound accepted pointer amplitude by

    a + 9 |u| h,     a=134·10⁻⁶,

including shell amplitude 32·10⁻⁶. The guard also holds after SES1 erosion. For −16≤u≤0 this is below 0.001. For 0≤u≤B use terminal survival ≤4κ/(8√(16+u)), κ≤32.01. The resulting upper bound on probability is maximal at an endpoint: the derivative of (a+bu)²/√(16+u) has sign 64b+3bu−a for b=9h. At zero the survival upper bound is below 5 and at B the [check](checks/area.py) gives less than 0.012 for the product. Above B−1 the original absorption argument suffices.

For clean finite-time power retain the entire phase and use the elementary telescoping cost 58h/4096. Together with SCB2 and other errors this stays below 0.000372 in amplitude. Thus [TPC3](../phase-580-two-pulse-confinement/FINAL-MEMO.md) still applies when the confined comparison uses the actual waveforms and their matched extended counterparts, with DSR2 budgets, carrier tracking, timing, monitoring and other TPC hypotheses unchanged. In particular the error budget concerns integrated extra dispersion, not arbitrary kinetic mismatch. The [receipt](experiments/area.txt) gives a hundredfold relaxation of the sufficient absolute tolerance. It does not relax the waveform feasibility conditions or certify attainable relative precision.

## DAR3 · NO-GO · A single bad low bit can transmit an alias

In the extended SSA model take κ=32, exact feedback, no other errors, and double only A_0. This adds 2π/B<3·10⁻⁶. Translate a normalized nominal cosine packet in energy by B/2 with the same anchored phase convention. Its support lies outside the guard. At u=B/2+v the ideal translation factor is (−1)^j. The extra lowest-bit factor cancels this exactly up to exp(−i A_0 v x_0), whose distance to one is below 10⁻⁹ for |v|≤1/4096. The selected-bin failure norm is therefore ≤32·10⁻⁶+10⁻⁹ by the nominal shell bound. The full-time pass exceeds 0.015 even after subtracting 10⁻⁸ for time truncation: 8192<k<8193 and survival is 128k/(32+k)². Indeed the [AAR2](../phase-565-absorptive-alias-rejection/FINAL-MEMO.md) derivative estimate here is ≤2π·2⁵⁸/B+A_0+π/w+4<10¹² with w=2⁻²³, since the shifted packet has unchanged derivative norm and k'≤1. Divide its square by 10³² for the tail. This refutes extending the 0.012 ideal outside ceiling to that error class. It does not establish failure of the entire statistical test or of every localized implementation.

## OPEN

The interval between the sufficient radius and this obstruction is unresolved. More importantly a fixed area vector excludes feedback-dependent drift. Can adaptive phase errors be controlled with comparable tolerance, or can feedback align errors coherently?
