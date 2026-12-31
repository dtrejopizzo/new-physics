# CLOSED · Drift of aggregate directions

## Record check

[Training](../phase-163-adaptive-masks/FINAL-MEMO.md), [exogenous design](../phase-087-blind-interleaving/FINAL-MEMO.md), [sources](bibliography/), [exact bounds](checks/). Route 163-1 reopens under nonstationarity. Priority OPEN.

## DAM1 · CONDITIONAL · Two windows

Condition on a sequence of independent trial laws fixed before all current-run outcomes and randomizations. Allow arbitrary variation within each segment. Maintain G_B≥0.98 in each trial and source-order invariance. Let u and v be the three-component averages of g C χ over the first 4000 and remaining N=46000 pairs respectively, using conditional expectations for noise. Both vectors have mean modulus at least 0.96 across their three coordinates. Corresponding arguments differ by at most 0.05 radians modulo 2π. This is an aggregate assumption, imposing no local speed bound.

Train exactly as in AMK1, with means now estimating u. Write p_l for the fitted unit phases. The post-training real gain in slot i is a_i, the mean over labels of the real parts after compensation and fair order reversal. Its population average a equals mean Re(conj(p_l)v_l). Put d=E(1−a). For a single training coordinate the parallel and perpendicular errors have variance at most 9.28/4000 and one-sided projection tail

    T(t)=exp(−4000 t²/[2(9.28+3t)])

by AMK2 applied to independent nonidentical increments centered at each slot mean. If parallel error is at least −0.23 the fitted parallel component is at least 0.65, hence one minus the angular cosine is at most squared perpendicular error divided by 2·0.65². Otherwise bound by two. Expected angular loss is below 0.0028. The squared chord triangle bound gives post-training angular loss at most twice the training angular loss plus 0.05². Thus d<0.049.

For angle deviation from the training direction above x the wedge bound is 2T(0.88 sin x). Use sin x≥x−x³/6. At x=0.21 and 0.32, including drift adds at most 0.05 radians, giving post-training angular losses below 0.035 and 0.070 respectively when the angle stays within the cutoff. Consequently

    E[(0.925−a)₊²] ≤ J = 0.035²·2T(0.88(0.21−0.21³/6)) + 4·2T(0.88(0.32−0.32³/6))

by convexity over labels and |v_l|≤1.

## DAM2 · PROVED · Sampling the calibration period

Choose a uniform subset of m=6500 of the N future slots for BPC calibration. Use the other L=39500 for data, each with an independent fair axis and independent fair order reversal. Let c and b be the respective averages of a_i. Conditional on training the difference has zero mean and

    E[(c−b)²] ≤ V = 2d N/(N−1) (1/m+1/L)

after averaging training. Indeed calibration inclusion indicators have mean m/N and pair product m(m−1)/(N(N−1)). Expanding their centered sum gives Var(c)=(L/m)/(N−1) times the population variance with divisor N. Use c−b=N(c−a)/L and population variance ≤mean(1−a_i)²≤2(1−a). Also E[(b−a)²]≤(m/N)²V.

The unclipped calibration estimate A₀ has conditional mean c and expected noise variance ≤12d/m by BPC2. Clip to A in [0.925,1]. As in ACM1,

    E[(A−b)²] ≤12d/m+V+2J+2(m/N)²V.

Indeed the unclipped noise is centered given assignment and training, and the floor violation for b is bounded using a and b−a.

On each data trial score 12 times the sign in the selected coordinate, negating the imaginary score on reversal. Their average has mean b h given assignment and training, variance trace ≤24/L by BPC2, and independent noise from calibration. Divide by A and project to the disk. The squared risk is at most

    [24/L+12d/m+V+2J+2(m/N)²V]/0.925² < 0.00085.

This remains below the classical FMG1 floor in the stated model. It does not cover drift responding to hidden assignments or errors that depend on the source order.

## DAM3 · NO-GO · Amplitude alone

For this estimator take perfect channels and h=1 with all character means +1 during training and −1 afterward, realized by a π step on the first differential rail. Both mean moduli are one. The expected real data coordinate before division is below −0.997 by the training loss bound. The chance the mean conditional on training exceeds −1/2 is below 0.0056 by Markov applied to the training loss. Otherwise the chance of a positive sample average is at most 4·24/L by Chebyshev. The positive denominator and disk projection preserve a nonpositive sign. Hence squared risk exceeds 0.99. This falsifies a modulus-only extension of this fixed compensation scheme. It does not preclude a second phase fit.
