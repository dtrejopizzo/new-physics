# CLOSED · What the win record discards
## Record check
[Coverage](bibliography/). DERIVED. Use the calibrated [SH1424](../phase-1424-shared-herald/FINAL-MEMO.md) experiment including independent phases and n=100000 slots. Distinguish local pass bits at every attempted endpoint, the win/loss/skip record without settings, the latter with settings, and the full individual signs. All comparisons retain the phase tags. The local pass bits require logging both heralds even on rejected pairs. No rejected orbital is measured for the estimator. The benchmark uses known r, response and visibility.

## OV1425A · PROVED · Local simulation of the compressed record
On accepted pairs, after averaging over the two fresh setting bits, the effect for a reported win pulled back before the gate is

    I/2 + V(20 M⊗I + 21 I⊗M)/116,

where V=0.98² and M is the [FH1423](../phase-1423-finite-herald/FINAL-MEMO.md) polarization. This follows by the two conjugation identities there. Herald projectors commute with the gate. Hence one may omit the gate, measure M separately on both accepted endpoints and centrally generate a win with probability 1/2+V(20l+21r)/116 for signs l,r. This is in [0,1]. Equality of the effects for both outcomes, and the unchanged skip effects, implies equality for the entire phase-tagged train by tensor multiplication, even for correlated inputs.

Thus every estimator based on those compressed records can be implemented without this interaction. This postprocessing does not generate two local outputs consistent with independent Bell settings. It cannot be used as a Bell test or to explain away the full conditional CHSH prediction. The simulation concerns the measurement channel with the settings erased.

## OV1425B · PROVED · A stronger herald-only estimator
Let H_i be the local pass bit, u_i the random unit quadrature, p the stationary mean of shifted acceptance and g the stationary mean of d_i/2 from SH1424A, using i also to label the hidden triple when unambiguous. Then

    estimator = Σ u_i (H_i−p)/(ng)

is unbiased on the entire disk since the conditional mean of each summand given the occupation string is d_i θ/2. The raw trace second moment is p(1−p). Let L,R be the averages of d_i/2 times respectively the first and last spin of its triple. At lag j≥1 the trace covariance is ||θ||² LR r^(3j−2) by conditional independence and the two-state transition powers. Hence uniform summed risk is at most

    [p(1−p)+0.02 |LR| |r|/(1−|r|³)]/(ng²).

At zero the directional Fisher information of the herald experiment is at least 2ng²/[p(1−p)] by projection onto the estimator. In contrast both old win estimators have exact null risks from SH1424B. The [check](checks/local.py) independently contracts the pair marginal with boundary factor 1+r⁴ times the product of endpoint spins in the correction term, i.e. weight π_i π_j (1+r⁴ s_last(i)s_first(j)). The [output](experiments/local.txt) gives

    herald uniform upper                  0.001622895
    unbiased win null lower               0.006512828
    shrunk win null lower                 0.002344618.

Thus the herald decoder beats both named win decoders in worst risk. This does not order all possible decoders of either record.

## OV1425C · PROVED · Strict additional information in individual signs
Let C contain both local heralds, capture flags, phases, settings and win labels, but no individual signs. At θ=0 each pre-gate encoded state is real even conditional on its hidden string: the selected F has no coherence with B,D. All post-gate single means in the settings vanish. Indeed Y stays Y, while A pulls back to M⊗Y or Y⊗M. For two binary signs with zero means, conditioning on their product still leaves each mean zero. Given hidden strings, pairs factor, so each sign is centered even given the whole C. Sign products are phase independent at zero.

For an accepted pair let l,r be its noisy signs, with both set to zero on skips. Write v=(sin φ,−cos φ) at the indicated endpoint. Use vector reports

    L'=1{left setting Y} l v_left,    R'=r v_right.

Both are orthogonal to every C-statistic at zero. To compute their slopes note that the pre-gate Y expectation including local acceptance is √3 y_i v·θ, where

    y_i=2s(−σγ/16+ηw/4)

on b-only and c-only rows and zero elsewhere. Indeed the D,F entry before selection is √3(−σγ/16+ηw/4)(x−iy), so taking minus twice the imaginary part of the selected bright-to-dark entry gives the expression. The left Y is invariant under the gate, and averaging the right setting removes its A component. Define P=E p_i p_j, A₀=E y_i p_j, B₀=E p_i y_j for the shifted local pass probabilities at zero. The mean Jacobians are 0.98√3 A₀ I/4 and 0.98√3 (20/29) B₀ I/2. At zero the two variances per coordinate are P/4 and P/2. Cross terms vanish by independent phases, including within a pair since the sign product law at zero is phase independent. Distinct pairs also have zero conditional means given the hidden train.

The reduced score is the conditional expectation of the full score given C by differentiating the finite law. Project the residual onto the summed reports. For N=n/2 the Fisher matrix increment over C dominates

    [3 N V (A₀²/4 + 200 B₀²/841)/P] I ≥ 0.773713 I.

This is a lower bound, not an estimate of the fraction of useful information. Herald information alone is already at least 1232 per direction. The two extra slopes are themselves accessible through local Y measurements because Y commutes with the interaction. Strict improvement upon erasure of records therefore does not prove a gain over optimized local measurements. Next compare the full setting-resolved experiment with local measurements under the same retained modes and noise. Priority, physical implementation and all gates remain OPEN.
