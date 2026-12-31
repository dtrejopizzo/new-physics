# CLOSED · Streaming phase memory
## Record check
[Search](bibliography/). Reopen [1662 A](../phase-1662-pair-dual/FINAL-MEMO.md) by linking more than two uses. Pointer weights, angles and readout chosen during exploration. Priority OPEN.

## RM1663A · PROVED · Two-path limitation
Use the ideal half-power product Bell output of 1655 with central symmetric scores Lx,Ly of energy H=3/5 each. Consider k fresh copies, a Ramsey qubit controlling two paths of rotations by Lx with arbitrary predetermined real angles per use. No intervening path mixing or feedback. Read Ly locally on each departing copy. Consider specifically X information from the final qubit alone plus Y information from the departing records alone at x=y=0. This is a criterion on two marginals, not a bound on the full joint record.

Let c_i be the central characteristic function of Lx at the path difference, b_i the imaginary part of its X derivative. The symmetric law gives real c_i and purely imaginary derivative by the score equation. Cauchy gives b_i²≤H(1−c_i²) by pairing the centered exponential with Lx. The qubit coherence is multiplied by the product of characteristic functions. Its tangent is perpendicular to its Bloch vector. The optimal directional information is the squared tangent length (the tangent Pauli solves the symmetric score equation by anticommutation, then effect Cauchy bounds all measurements). Initial transverse length is at most one. Hence X information divided by H is at most
    (Σ sin α_i Π_{j≠i} cos α_j)²,  cos α_i=|c_i|,  0≤α_i≤π/2.
For k≥2 this is at most k(1−1/k)^(k−1). At an interior maximum with a_i=tan α_i, differentiating log gives Σa_j=a_i+1/a_i. Distinct roots must be reciprocal and already exhaust the sum, impossible for k>2. Equal roots give the stated value. At a right angle the value is at most one, at zero reduce dimension. For k=2 use the sine addition rule. The bound increases with k since the derivative of its log is 2/k+log(1−1/k)>0 for k≥2 by integrating 1/(1−x) on [0,1/k]. Y information is at most kH by the input sum score and effect Cauchy. Thus for k≥4 the per-use marginal criterion is at most H(1+27/64)=.853125, below the 1662 upper certificate J. This does not prove that every two-path receiver loses to the best pair measurement.

## RM1663B · PROVED · Three paths
Prepare amplitudes (1/2,1/√2,1/2) on paths +,0,−. Apply exp(i j θ Lx) for path j=1,0,−1 per use and immediately read Ly. Independently between uses dephase completely in the path basis with probability δ, otherwise do nothing. Only the qutrit remains coherent across copies. Let p=(1−δ)^(k−1). The Lx spectrum has total mass 3/8 on ±1 and 5/8 on ±3/5 split equally by the flags and Pauli weights of 1655. Define
    c(z)=(3cos z+5cos(.6z))/8, b(z)=3(sin z+sin(.6z))/8,
    a_j=c(jθ)^k, d_j=k b(jθ)c(jθ)^(k−1).
Tracing departing records multiplies off-diagonal path entries at separation j by p a_j with X derivative i p d_j in descending path order. Y derivative vanishes by π rotation about X. Let E,O denote the normalized even and odd combinations of outer paths and W=|0⟩+r|E⟩ with r=−.3. Read i(|O⟩⟨W|−|W⟩⟨O|). Its central mean is zero, slope p(d₁+r d₂/2), and variance
    V=(3−p a₂)/4+r p a₁+r²/2
by squaring. Its information lower per use Q is slope squared over kV.

Ignoring the pointer, the Y record is a mixture of three product laws, since the paths are never mixed. Each conditional mean is zero at center. By [1659 A](../phase-1659-noisy-carry/FINAL-MEMO.md) the average slope is
    h=.3+.125cos(2θ)+.2cos(1.6θ)−.025cos(.4θ).
X slope vanishes. The per-use variance of the sum is .6+.0576 sin²(.6θ) by [1656 B](../phase-1656-disk-risk/FINAL-MEMO.md) with half the mass rotated. Write Y for h² divided by this variance. The joint classical Fisher trace per use is at least Q+Y by applying scalar score Cauchy to each statistic in its own direction. No independence between the statistics is required.

## RM1663C · CONDITIONAL · Local risk
[Exact check](experiments/local.txt) uses θ=10 arctan(i/1000) with integer i and evaluates all harmonics by rational double-angle initialization and multiplication. At k=20, i=25 and δ=0 the total exceeds .867652. At k=40, i=19 and δ=.001 it exceeds .867697. Both cross J=1324273973/1536000000. At k=10 the tested design is inconclusive. At k=50 with no dephasing the total exceeds .904276.

For N=50000 and any of these lengths use equally many independent blocks in each axis order. Divide the two block statistics by their respective total slopes, then combine each coordinate across blocks with inverse variance weights. Each coordinate is locally unbiased at zero with variance 2/[N(Q+Y)]. Cross covariance is irrelevant for summed error. Every locally unbiased adaptive disjoint-pair estimator has summed variance at least 4/(NJ) by score Cauchy applied to the error vector and the trace bound of 1662. The k=40 noisy certificate saves at least .6385 percent and k=50 ideal at least 4.6577 percent against that lower bound. Assume exact Bell preparation, known rotations, transmission and dephasing. This comparison does not address uniform square risk, optimal Gaussian collective readout, finite capture imperfections or arbitrary binary feedback. Next analyze the joint record of a two-path pointer before claiming a dimension threshold. All gates OPEN.
