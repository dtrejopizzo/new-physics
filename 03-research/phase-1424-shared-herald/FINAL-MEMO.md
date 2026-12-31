# CLOSED · Transverse inference and a Bell diagnostic from one record
## Record check
[Coverage](bibliography/). DERIVED. Same [FH1423](../phase-1423-finite-herald/FINAL-MEMO.md) link geometry, known r=−0.90, attenuation, gate, settings, timing and trusted herald assumptions. Use the whole disk θ=(x,y), ||θ||≤0.1 with canonical input signs, N=50000 attempts on 100000 consecutive triples, one percent independent output flips per side. No calibration samples, exact known response. Full triple access before selection. This is a modified receiver, not a transfer of the previous compression proof.

## SH1424A · PROVED · Coherent selection
In charge two let B=(√3 ab+ac)/2, D=(−ab+√3 ac)/2, F=bc. These first two vectors diagonalize the local polarization M in 1423. At each endpoint independently draw φ uniformly from 0,π/2,π,3π/2 before the gate and record u=(cos φ,sin φ). Map c B+s exp(iφ)F to B and keep D fixed by a unitary, completing on the third vector. Here c²+s²=1. This is possible with passive three-mode control: in signed hole coordinates the exterior square acts as det(U) times conjugate U, which covers every unitary by choosing its determinant phase via a square root. Apply the same gate, then herald ab,ac and choose fresh measurement settings as in 1423. Equivalently project after the rotation before the gate because the gate commutes with both local heralds.

For each original string i let p_i,m_i be the old acceptance and unnormalized M expectation. Set w=1/4 for b, 3/4 for c-only and zero otherwise. Write σ=+1 for b and −1 for c-only. The original B population is (p_i+m_i)/2 and F population ηw/2. For the two active rows the B,F entry equals (3σγ/16+ηw/4)(x−iy) by [CA1413](../phase-1413-common-attenuation/FINAL-MEMO.md). Other rows have zero entry. Thus both p_i and m_i acquire exactly the same addition

    s²[ηw/2−(p_i+m_i)/2] + d_i u·θ,
    d_i=2cs(3σγ/16+ηw/4) on active rows, zero otherwise.

Denote the two shifted constants by vector a_i and the repeated slope by b_i=(d_i,d_i). The noisy unconditional win functional on two such vectors is bilinear:

    L((p,m),(q,n))=pq/2+0.98²(20mq+21pn)/116.

The gate identity in FH1423 is valid for arbitrary encoded states. After averaging independent phases all win, loss and skip probabilities given the hidden string equal those at zero. This preserves the tilted-kernel power analysis uniformly. The phases are not Bell settings. They can be known to the devices before the herald. The two later setting bits must remain fresh and independent, with no communication between analyzers during a trial.

## SH1424B · PROVED · An identifiable decoder
Use J=1 for a win and zero for losses and skips. Report Z=(u_left+u_right)J. With fixed hidden pair i,j the uniform phases give

    E Z = g_ij θ,  g_ij=[L(b_i,a_j)+L(a_i,b_j)]/2,
    E ||Z||² = 2 L(a_i,a_j) + h_ij ||θ||²,  h_ij=L(b_i,b_j)/2.

Indeed E u=0 and E uuᵀ=I/2, and the mixed term of the squared norm is 2 u_left·u_right. Let W,G,H denote the stationary means of L(a_i,a_j),g_ij,h_ij. Divide the sum of reports by NG. This is unbiased and its mean identifies the whole disk because the [check](checks/local.py) verifies G>0. Do not condition on rejecting the Bell null. Erasing the phase labels makes the distribution of the three-valued win record independent of θ.

For successive quartets let g₁,g₂ be the two conditional slopes. Define B₀=E g₁g₂, L₀,R₀ the expectations of g₁+g₂ multiplied respectively by the spin just before and the last spin of the quartet. Given hidden strings the two trials are independent. Thus the trace variance of one quartet is 4W+2(H+B₀−2G²)||θ||². Between quartets separated by j≥1 the trace covariance is R₀L₀ r^(12(j−1))||θ||², by conditioning on those boundary spins using the two-state transition law. Summing, the uniform expected squared Euclidean error is bounded by

    [2W+0.01 max(0,H+B₀−2G²+max(0,L₀R₀)/(1−r^12))]/(NG²).

At the null each coordinate variance is W/(NG²). Multiplying the unbiased estimate by 3/5 gives a second decoder with risk at most 9/25 times the displayed bound plus 4/2500 by the radius constraint. This shrinkage uses prior knowledge of the disk.

## SH1424C · CONDITIONAL · Finite prediction
Use only the 1423 multiplicative rule, with win factor 27/25, loss 19/25, skip one and final threshold one million. Its local memory bound remains 10^(−6) by the per-trial conditional inequality. The [output](experiments/local.txt) uses the inverse square root certificate of FH1423C, grouping the four triples exactly. The initial s=7/25 gave miss ≤0.022918820894 and unbiased summed risk ≤0.008103313. After exploratory tilt comparisons, s=12/37 missed the power target (miss upper 0.055603763911). Select (s,c)=(444,1333)/1405 before any observations. The predicted accepted count is between 4123 and 4124 in expectation, noisy conditional CHSH ≥2.471179, and miss ≤0.046729189512. Uniform summed risk ≤0.006513932 before shrinkage and <0.004 after shrinkage. These are separate guarantees on one record, not a conditional reconstruction guarantee given rejection.

This excludes setting-independent local response mixtures under the timing assumptions, not arbitrary communication or a Gaussian source followed by unconstrained interacting gates. The gate can itself produce entanglement. The signal enters through phase-tagged success and outcome weights. No advantage over a matched phase-only estimator is claimed. Next compare the full record with herald labels alone to isolate the information specifically added by the Bell outcomes. All gates OPEN.
