# One passive setting with separately paid gain calibration
## Record check
[GS source](bibliography/), [prior risk](../phase-2657-offset-stability/LAW.md), [packet](../../04-papers/02-optimal-capture-modes/main.tex), [two-setting calibration](../phase-2651-balanced-repair/LAW.md). Reopen 2657-4 under passive access and unknown response. Priority open.

## PC2658A · CONDITIONAL · Contract
Independent trials, X fixed at zero, v=(Y,Z) in the unit disk of the Paper 02 packet span. Use the same two aperture modes and passive rotation for every trial. Read two bits and retain T=(n₊−n₋, n₊+n₋−1), so ||T||²=1. Assume mean c_i+A v with unknown fixed real response A and arbitrary affine-in-time offset c_i within each of three blocks, subject to physical laws. Require sym A ≥ 0.30 I in the chosen sign convention. This is a class assumption, not a confidence statement inferred from the standards. Absolute signed standards must be available. Only signal slots have extra offset u in packet coordinates, ||u||≤d≤1, with θ and θ+u physical. No memory, varying slopes or unpriced settings. Preparation and control hardware costs outside trial counts remain open.

## PC2658B · PROVED · Why one basis suffices
Let L send the incident orthonormal pair to its window restrictions. In the real Gram-Schmidt basis of its range write L as upper triangular with positive diagonal, and G=L*L real. The one-body matrix equals the compressed sea plus L(I+Yσ_y+Zσ_z)L*/2 before common attenuation η. This follows by linearity from the pure endpoints. Count in the eigenbasis of σ_y on that range. The difference measures its expectation and the sum measures trace. Since Lσ_yL*=(det L)σ_y and the Z term is real symmetric, the response is diagonal with entries

    η sqrt(det G),   η (G₁₁−G₂₂)/2.

F verifies the assumed floor at η=0.8. This uses the original packet span, not the globally optimized binary modes. If G₁₁=G₂₂ the sum carries neither coordinate and these two first moments have rank at most one for any rotation. Coincidences might still help. No impossibility for the full word law is inferred.

## PC2658C · PROVED · Gain and offset removal
Use m signed standards per coordinate j, in separate blocks repeating +−−+ on ±e_j. Average sign times T in each block for a raw column estimate. The signs cancel both offset moments, so the raw matrix is unbiased and expected squared Frobenius error is ≤2/m by independence. Project it in Frobenius norm onto the closed convex set sym A≥aI, a=0.30. This clips the symmetric eigenvalues below a and retains the skew part. Projection cannot increase distance to the true matrix. Call it B. Cauchy–Schwarz gives ||Bx||≥a||x||.

Use n further trials repeating reference, signal, signal, reference with references at zero. Take weights −2/n on references and 2/n on signals. Their temporal moments vanish through degree one and signal weights sum to one. Thus the contrast D has mean A(θ+u) and expected squared noise ≤4/n. More generally use OS2657 residual weights and replace 4/n by 1/R when the offset lies in the regressor span.

## PC2658D · PROVED · Finite risk
Project B⁻¹D onto the unit disk. Conditional on B the contrast noise has zero mean and is independent of calibration. Squared error about θ+u before projection has expectation at most (4/n+2/m)/a² by C and ||θ+u||≤1. Disk projection contracts and the triangle inequality in mean square gives RMS Euclidean error about θ at most

    d + sqrt(4/n+2/m)/a.

The zero estimator gives the alternative bound 1. With N=n+2m this certificate is minimized at n=N/2, m=N/4 when divisible by eight, by Cauchy–Schwarz. Weighted loss of OS2657 is bounded by Euclidean loss. No claim of optimal allocation over other receivers.

## PC2658E · PROVED · Rate and scope
The admissible class includes the ideal receiver in B. Standards have identical laws under opposite target alternatives with the same instrument. Choosing θ=±d e_Y and u=∓θ gives risk at least d². With u=0 use θ=±e_Y/(2√N). Even granting N incident signal copies the squared affinity of the commuting labels is (1−1/(4N))^N ≥3/4. As in OS2657E total variation ≤1/2 and the Bayes squared loss is ≥1/(8N). References and standards cannot improve this comparison as they carry no target information. Thus the calibrated passive minimax rate is min(1,d²+1/N) up to universal constants. This concerns estimation over the entire disk without a binary promise. It does not establish a four-mode advantage over this receiver.

## PC2658F · NUMERICAL · Certificate
[Replay](checks/), [results](experiments/control.txt). Unit-throughput slopes exceed 0.37799 and 0.41032. At 80 percent efficiency both exceed 0.30. With 50000 contrast trials and 25000 absolute standards per coordinate, zero differential bias gives squared risk ≤2/1125 and RMS below 0.0422. The numerical guarantee is a model bound, not observed performance.
