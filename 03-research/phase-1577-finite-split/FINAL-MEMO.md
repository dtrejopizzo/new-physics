# CLOSED · A finite disk guarantee under split-word drift
## Record check
[Screen](bibliography/). DERIVED. Reopen [1576](../phase-1576-disk-efficiency/FINAL-MEMO.md) at N=100000 supplied split slots. Same calibrated port, ideal mixer and companion, common independent destructive efficiency η in [.90,1], n=N/2 shots per coordinate. Replace the uniform bath by any exogenous sequence of split words, potentially random and correlated, conditional on which the experiments factor. The label randomization, shrinkage, prior field and cap are post-design. This is not the thermal unconditioned injection experiment.

## FS1577A · PROVED · Exact removal of split-word frequency dependence
A split bath has one site in A=12 and one in B=34. Before choosing the first physical queried rail in each slot, privately draw independent uniform permutations within A and B and run the 1576 tree on the relabelled pairs. Conditional on any bath path, each logical bath word is now independently uniform. Indeed, the diagonal source and companion word laws are invariant under these permutations, as are the balanced single-pair orientations. The signed product of four differences is permutation invariant. This is a relabelling of paired output bits, not a physical reordering of the source ket. Erase the permutation from the estimator. The joint law, including depths, is exactly the 1576 law. The procedure does not symmetrize aligned bath words into split ones. For example W=12 remains aligned under every such permutation and has a different AB probability by 1553 B.

## FS1577B · PROVED · A capped calibrated estimator
Use the notation H,m,r,p of 1576. Let E be the first-bit sample mean divided by m, V the validity indicator, X the signed score and Y the first bit. Estimate coordinate j by α r(E)/H times the mean sign among its K valid shots, α=.89. Use zero for a missing coordinate and project onto the disk. If the tree would exceed 338000 total probes abort and return zero. Depths are independent, bounded in [2,8], with mean ≤3.318732165872 by 1576 D. Hoeffding gives abort probability below exp(−20)<10⁻⁸, also an upper bound on added loss since the fallback is zero. Analyze the untruncated estimator before this correction.

Conditional on all V and Y, the valid signs are independent with coordinate mean H z_j/r(η), since Y is fair conditional on either valid sign. Thus the squared bias contribution after averaging is at most

    (1−α)² + α² L² σ²/r(η)² + 2 exp(−np/8),

where σ²=1/(4m²N), L=.094. Indeed h=E−η is centered with second moment ≤σ² and |h|≤1.1. The quadratic r satisfies E[r(E)−r(η)]=c E[h²]≥0, c its quadratic coefficient, so the cross term with α−1 is nonpositive. Its secant slope is bounded by L on the actual endpoints (E∈[0,1/m], η∈[.9,1], using b+2c·1.1). Missing coordinates cost at most their squared true values and are covered by the binomial tail.

## FS1577C · PROVED · Reusing calibration data
Put u=np and J=1/K for K>0, zero otherwise. Conditional variance per coordinate is at most α² E[J r(E)²]/H². For binomial K,

    E J ≤ 1/u + 3/u².

For positive integers use 1/K≤1/(K+1)+3/((K+1)(K+2)); the two expectations are bounded by 1/u and 1/u² before multiplication by three, by integrating the binomial generating function against 1 and 1−x on [0,1] and using (1−p+px)^n≤exp(−u(1−x)).

Given K in one half, E[h|K]=(.5−mη)(K−u)/(mN(1−p)) by conditioning that half's first bits on validity. Hence

    E[Jh] ≥ −(.5−mη) 3/(mn(1−p)u) = −B₁.

Here E[J(K−u)]=Pr(K>0)−u E J≥−exp(−u)−3/u and N=2n. Also E[J h²]≤2σ²/u+1.21 exp(−u/8) by splitting at u/2 and the binomial lower-tail inequality. Since r'≤0, direct expansion with the secant bound gives

    E[J r(E)²] ≤ r²(1/u+3/u²)+2r L B₁
                     +(2rc+L²)(2σ²/u+1.21 exp(−u/8)).

This accounts for calibration and science sharing the same electrons. No independence between E and K is assumed.

## FS1577D · NUMERICAL · Comparison with full readout
For a lower bound grant known η=.90 and use the uniform split submodel without hidden-word disclosure, as in 1576. Write t=||z||². Use prior density proportional to (1−t)^(1/2) on the disk, and matrix field W=(1+v t)I−(1+v)zzᵀ with v=−.3. Its radial and tangential eigenvalues are 1−t and 1+vt. Integration by parts with the joint density times W gives expected inner product of estimation error with W times the likelihood score minus (4+v)z equal to E tr W. Indeed the row divergence is −(3+v)z and the weighted prior score contributes −z. Boundary flux vanishes. Cauchy–Schwarz and the full diagonal Fisher bound from 1576 give risk at least

    (2+(v−1)s)² / [(4+v)² s + N I (2+2(v−1)s+(1+v²)q)/(2(1−(H/r)²))],

where I=H²η⁴/r, s=E t=2/5, q=E t²=8/35 by direct integration. This benchmark permits all eight outputs at the same preassigned axes, not arbitrary quantum readout.

[Exact certificate](experiments/local.txt). Over 1000 rational subintervals [x,y] of width .0001 use x⁴r(y)≤p≤y⁴r(x)<.02. The code uses u>184 and reserves 10⁻⁶ for both tails and abort. It verifies the capped worst risk ≤.109188, full minimax risk ≥.083174 and ratio ≤1.312749 using unrounded bounds. The cap saves 57.75 percent of full queries. This is an upper bound on possible excess, not a measured gap. Next test unknown aligned contamination and port identifiability. Priority and all four gates OPEN.
