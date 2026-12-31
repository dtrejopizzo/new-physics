# CLOSED · A realized energy budget for setting leakage

## Record check

[344-1](../phase-344-matched-leakage/FINAL-MEMO.md) reopens under an explicit source model. [Search](bibliography/). Priority OPEN. The noisy tap extension and its parameters were chosen after deriving the exact monitor result. No equipment data. All energies below are dimensionless, in units set by the noise seen by the potential classical simulator.

## SEN1 · PROVED · Paying for the actual input

Condition on the complete past, including hidden memory before generating a fresh setting Z with law μ. A source draws an input X given Z. A classical simulator sees a channel output Y with law P_x given X=x, then uses a local response table determined by Y and the past. Independent private coins may be included in Y. Each side also sees its own setting. There is a reference output law P₀ independent of Z such that

    D(P_x || P₀) ≤ e(x).

All common information about the fresh setting reaching the local tables must pass through this channel. The later processor may see both settings and both committed records. Use MLG2 audit timing and denote the unnormalized positive factor by F. Its conditional audit mean is at most 1+f(Z,Y), where f takes A=.018 on designated wins, B=.011 on opposite wins and zero otherwise. This holds for every reply rule.

More generally suppose φ_z=E₀ exp(t f(z,Y)) satisfies Σ μ_z φ_z ≤ exp(tg−k) and λ=1/[t(1+g)] lies in (0,1]. Here t=16, g=.01161, k=.005622. The hypothesis follows by integrating the independent local table bound of [MLG2](../phase-344-matched-leakage/FINAL-MEMO.md) against P₀, with its [rational certificate](../phase-344-matched-leakage/checks/matched.py).

**Claim.** The following factor has conditional mean at most one even when the channel input depends on the realized setting:

    F exp(λ(k−e(X))) / (1+g).

Indeed nonnegative divergence to the probability with density exp(t f(z,Y))/φ_z relative to P₀ gives t E_x f(z,Y) ≤ e(x)+log φ_z. Hence

    E[F | z,x]/(1+g) ≤ 1+λ(e(x)+log φ_z−tg)
                       ≤ exp(λ(e(x)+log φ_z−tg)).

After multiplication by the energy correction the bound is independent of x. Averaging and using concavity of the λ power gives exp(λ(k−tg)) (Σ μ_z φ_z)^λ ≤ 1. This argument does not need a bound on unselected waveforms.

Conditional iteration and Markov imply size ≤10⁻⁹ for the original MLG2 capital threshold with the additional requirement Σ e(X_i) ≤ nk. Apply the implication on accepted paths, without conditioning the null on passing the monitor. Missing monitor readings preclude rejection. There is no per-shot peak limit. Replacing the realized gate by a bound on average mutual information is invalid by MLG3.

## SEN2 · PROVED · Independent noisy monitoring

Take Y=x+G with G standard normal in d whitened coordinates, independent of the source and past. P₀ corresponds to x=0. Integrating the log density ratio x·Y−||x||²/2 gives e(x)=||x||²/2. In physical coordinates this is half the squared amplitude weighted by the inverse positive noise covariance. For a waveform in a known d-dimensional orthonormal mode span, additional independent output modes carrying no setting signal can be included in P₀ unchanged. An unknown out-of-span component is not covered.

Suppose the trusted tap observes V=x+√v H with H an independent standard Gaussian vector. Its fresh noise must be unavailable to the processor and independent of the current channel and audit coins. Put r=1−λv>0. By completing the square in the Gaussian density,

    E[r^(−d/2) exp(−λ ||V||²/(2r)) | x] = exp(−λ e(x)).

Thus this observed multiplier replaces exp(−λ e(x)) in SEN1 exactly. Independence conditional on the input and current setting is essential. It suffices for rejection that the ordinary MLG2 test rejects and

    Σ ||V_i||²/2 ≤ n r [k − d log(r)/(2λ)].

This is a sufficient gate for size, not a confidence statement that the unknown true energy was below nk.

## SEN3 · CONDITIONAL · Concrete sensitivity and bursts

Choose d=1, v=.01, n=50000. The [check](checks/monitor.py) uses −log r ≥ λv to certify a conservative observed cap of 530. Suppose under the MLG2 honest alternative the actual total energy never exceeds 250. For example 500 unit-amplitude pulses and silence elsewhere meet it. Their locations may depend on settings. This allows individual energies far above k. Assume the honest detector and setting law still give the independent MLG2 outcomes.

For s=2 and u=sv, completing the square in the positive exponential gives conditional moment (1−u)^(−d/2) exp(s e(x)/(1−u)) for exp(s||V||²/2). Dividing each exponential by its conditional moment and iterating works for adaptive inputs chosen before the current tap noise. The overflow probability is at most

    exp(−530s − nd log(1−u)/2 + 250s/(1−u)).

The series bound −log(1−u) ≤ u+u²/[2(1−u)] gives negative log at least 2190/49. The [receipt](experiments/monitor.txt) certifies overflow below 10⁻¹⁷. By a union bound power exceeds .626432 at size 10⁻⁹. The 3350 trusted local reads and 50000 binary replies now require **50000 additional trusted analog tap observations**, reducible to a running sum. This is not an equal-total-cost comparison. Neither a Gaussian realization of the MLG1 hit simulator nor a separation from all yes-only tests under this narrower source class has been proved.

## SEN4 · NO-GO · The tap alone cannot certify isolation

Set x identically zero and give both classical sites a separate unmonitored copy of Z before commitment. Using common random numbers they sample a word from the honest conditional law and each reports its assigned sign. A truthful central response and identical independent tap and audit noise give exactly the honest zero-input transcript including the monitor. Any test controlling size against this expanded class has power at most size there. Even a noiseless tap on the declared path would fail.

A physical deployment therefore needs an independent argument for fresh settings, channel completeness, a noise floor conditional on the simulator's side information, and tap calibration and isolation. No such hardware certification is asserted.

## OPEN

Can bounded calibration errors or a noisy channel with memory be accommodated without assuming exact whitening and independent Gaussian tap noise?
