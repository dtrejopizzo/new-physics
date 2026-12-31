# CLOSED · Three source frames and a two-trial stability threshold
## Record check
[Screen](bibliography/). Reopen [1588 C](../phase-1588-preset-reciprocity/FINAL-MEMO.md) with different fixed frames. The two-shot randomized design, block length and shrinkage are post-design. Keep the selectable even detector of 1588, no setting errors. Condition on any exogenous trajectory of mixers, offsets and .81≤q≤1 constant within each block and independent of the schedule seed. Inputs are fresh and outputs independent given trajectory and settings. Priority OPEN.

## DT1589A · PROVED · Three rotations with a uniform inverse
Use [1581](../phase-1581-orbital-visibility/FINAL-MEMO.md) real coordinates. For a disk point z=(x,y) write Z(z)=[[x,y],[y,−x]], H=I+2Z(z). Let n_e be the three planar unit vectors at 0,120,240 degrees assigned to edges e=12,23,31. Choose three orthonormal two-frames F_i in six dimensions with

    F_iᵀ F_j = M_e = a I + b Z(n_e),    a=1/2, b=1/4.

The six-column Gram matrix is positive semidefinite: the block matrix with diagonal I and off-diagonal aI is bounded below by (1−a)I, while the perturbation has absolute quadratic form bounded by 2b times squared norm by twice-product bounds on each edge. Take its positive square root and group the columns. Each frame extends to a special orthogonal matrix and hence a passive source rotation.

For mixer O the traceless tensor accessible through parity is

    T_i = (q/8) O (F_i H F_iᵀ − I/3) Oᵀ.

The measured even mean equals an offset plus ⟨T_i,L⟩ for detector plane projector L+I/3. Put G_e=⟨T_i,T_j⟩, S=||T_i||², r=||z||, u_e=n_e·z. Expanding tr(H M_e H M_e) gives

    64 S/q² = 4/3+8r²,
    64 G_e/q² = 2(a²+b²)−2/3+16ab u_e+8(a²−b²)r²+16b² u_e².

Here tr(Z(z)Z(n)Z(z)Z(n))=4u²−2r² by the determinant and trace of the product. With bar denoting the three-edge mean and z also written as a complex number, trine summation gives

    Q=q²=(512/3)(a² S−Gbar),
    W=(2/3) Σ n_e G_e = Q (z/32 + conjugate(z)²/128).

Indeed the trine mean of u² is r²/2 and (2/3)Σ n_e u_e² equals conjugate(z)²/2. These identities persist on averaging blocks with Q replaced by mean q². The map f(z)=32W/Q is z+conjugate(z)²/4. On the closed disk |f(z)−f(w)|≥|z−w|/2 by factoring the difference of squares. Thus there is no singular circle and no need to match eigenvectors across blocks. The two-setting obstruction of 1588 B still applies since constant paths are allowed.

## DT1589B · PROVED · Two common shots suffice for consistency
For each independent block choose an ordered source pair i,j uniformly among nine possibilities. Sample a uniform detector plane from the 180 of 1588 C. With fair sign σ use the same plane again for plus and an independent uniform plane for minus. Record even bits Y,Y'. Given the source pair and trajectory,

    E[30 σ (Y−1/2)(Y'−1/2)] = ⟨T_i,T_j⟩

by centering and the I/15 frame identity. Both even offsets cancel. Multiply by nine and the indicator of the desired ordered cell. This bounded statistic estimates that block's Gram entry without requiring all nine pairs in the block. All choices can be preset privately. Over B independent blocks, each averaged entry has mean-square error ≤67.5²/B. Apply A linearly to estimate W and Q, clipping Q to [.81²,1]. Division is uniformly Lipschitz on this bounded domain. Choose a disk point minimizing distance from f to the estimated target. By the triangle inequality and A its error is at most four times the target error. Thus uniform squared risk is O(1/B), with a large constant. This is a consistency statement only.

If the mixer can change independently every trial, choose fresh Haar mixers with fixed gain and offset. The averaged density on the six-dimensional source space is I/6 by rotation invariance for every rotation and z. With invariant independent spectators the entire output sequence is indistinguishable for opposite unit disk points even under adaptive controls. Averaging their squared losses gives minimax risk at least one, attained by zero. The same lower bound applies to worst deterministic exogenous paths by averaging. The threshold concerns guaranteed common blocks with hidden schedule randomness, not general continuous drift.

## DT1589C · PROVED · 97200-shot guarantee
Use 90 exogenous blocks. In each measure every frame i against each of 180 detector planes twice, hence 1080 trials. For each i estimate T_i by the mean of 15LY over its 360 trials. The three errors are independent centered with covariance ≤vI, v=15/(4·360), by the tight frame and Bernoulli variance. Estimate W by replacing each G_e by the inner product of estimates at its distinct ends. Average these unbiased W estimates and project 36 times the result onto the disk.

The linear error terms contributed by vertex i contract its error against the two other tensors with coefficients (2/3)n_e. Since incident directions have inner product −1/2, summing their squared coefficient norms gives (4/3)(2S−Gbar). Quadratic noise terms are orthogonal to the linear ones and mutually uncorrelated by independence and centering. Each inner product of two errors has second moment ≤20v² by the trace bound in dimension 20. Hence per-block variance is at most

    (4/3)[v(2S−Gbar)+20v²] ≤ (4/3)[v(14/48+1/1536)+20v²]

using S≤7/48 and Gbar≥−1/1536. The unprojected bias norm is bounded by max(1−36·.81²·3/128,36·5/128−1) since |z|≤1. Add its square to 36² times the variance bound divided by 90. The [certificate](checks/local.py) proves risk below .30. Projection cannot increase loss. This finite shrinkage rule is separate from the consistent estimator. The design requires 48600 paired setting blocks with trusted controls and resets; elapsed time is not certified.

## DT1589D · NUMERICAL · Checks and limits
[Exact output](experiments/local.txt) verifies the trine identities over a rational grid in the quadratic field and the risk arithmetic. No finite advantage over every matched benchmark is established. Next bound the price of within-pair mismatch and test whether the two-trial invariant can be measured with fewer settings. All gates OPEN.
