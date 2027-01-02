# A full-radius paid guarantee from joint pilot moments
## Record check
[Screen](bibliography/), [mass control](../phase-2841-mass-control/LAW.md), [threshold obstruction](../phase-2840-pilot-exchange/LAW.md), [physical witness](../phase-2831-loss-planes/LAW.md), [transfer](../phase-2810-selective-storage/LAW.md), [contract](../phase-2778-paid-visibility/LAW.md). Reopen 2841-7 with nonlinear pilot shrinkage. An exploratory unseeded random coefficient search using a Gaussian approximation suggested a cubic. Its rounded parameters, interval subdivision and pads are post-inspection. No search outputs or Gaussian approximation enter the proof. A pilot-only polynomial suffices, so a target-dependent adjustment was unnecessary.

## PG2842A · CONDITIONAL · Experiment
Keep MC2841A with the LP2831 fixed terminal contraction, independent .8 intensity transmission, sharp through θ=.01, static y=z+vu, |z|≤.16, .8≤v≤1, |x|≤.35. Use n=43000 targets, m=47000 balanced standards at ±L with L=.8, and 10000 monitors. Attempts are independent and failure scores zero. The [replay](checks/control.py) starts by recomputing the LP2831 certificate. The physical intervals are Q=.060400 to P=.060504 for all second moments, command slope b=.03513≤β≤.04413, and incident slope below .04413. Mean signed score is affine with the same intercept. Pilot nonzero masses differ by at most .000008 by the common ideal mass and the physical transfer.

## PG2842B · PROVED · Implementable statistic
Use the paired notation X,Y of MC2841D (negative pilot sign reversed), q=.46, target mean T and

    A=Σ[X−Y−q(X²−Y²)]/m,    S=Σ(X+Y)/(mL),
    g(t)=28.02−.135t−.0895t²+.005t³.

Project (T−A)g(1000(S−b)) to [−.35,.35]. Only five totals enter the replay function estimate, which takes the raw negative-group sum without sign reversal. Since E S=β, put W=1000(S−β), N=1000(T−A−E[T−A]), t=1000(β−b) in [0,9]. Then 1000 E[T−A]=1000βx+e with |e|≤.00184 by the mass bound. This is not a ratio with a tuned threshold.

## PG2842C · PROVED · Joint second moments
The oriented pilot means μ,ν are positive with μ+ν=2βL<.071, |μ−ν|≤.0141, βL<.0353 by the physical replay. Write V=P−(bL)². As in MC2841D,

    Var N ≤ 10⁶[P/n+(V−2qbL(1−P)+q²P(1−P))/m],
    (Q−.0353²−.0071²)10⁶/(mL²) ≤ Var W ≤ 10⁶ V/(mL²).

For the lower endpoint average the two squared means as (βL)²+((μ−ν)/2)². For pilot mean u and mass p the covariance of its corrected and raw scores is p−u²−qu(1−p). The two groups enter with opposite covariance signs. Taking the difference gives

    |Cov(N,W)| ≤ 10⁶[.0141(.071+q)+.000008(1+q)]/(2mL).

## PG2842D · PROVED · Higher orders without a normal approximation
For all products needed below the N degree is at most two and total degree at most eight. In a joint cumulant of order above two at least one W occurs, hence only pilots contribute. For clarity define cumulants by the formal logarithm of the exponential moment series. Independence makes these coefficients additive. Exponentiating back and collecting distinct labelled derivatives gives the sum over partitions of the labels into cumulant blocks (the factorial cancels block order). Singletons vanish by centering.

Each individual centered pilot contribution in either coordinate has modulus ≤M=.034 and variance ≤V₀=.00005 by C's individual bounds in the replay. For the corrected coordinate use positive mean and Var(X−qX²)≤P(1+q²). By Cauchy on two factors a product moment of order j≥2 has modulus ≤V₀ M^(j−2). Set K₂=V₀. Isolate the one-block term in the partition identity. Choosing the block of the first label, bounding its cumulant by induction and regrouping all remaining blocks as the remaining moment gives

    K_j=V₀ M^(j−2)+Σ_{l=2}^{j−2} choose(j−1,l−1) K_l V₀ M^(j−l−2).

Thus ±m K_j encloses every required higher cumulant. The function moment(i,j) reverses the recursion with intervals for i labels N and j labels W. It fixes the first available label and chooses its block companions of each type by binomial factors. This includes mixed moments of the random gain and intercept.

## PG2842E · PROVED · Risk envelope
Put G=g(t+W), H=βG−1. The unclipped error times 1000 is NG+1000xH+eG. Projection only reduces squared error. Young's inequality bounds the scaled mean square by

    1.002 [E N²G² + 700 |E NGH| + 350² E H²] + 501·.00184² E G².

Expand G and H in powers of W and use D. Coefficients use the interval for t, including β=b+t/1000. No division by a noisy slope and no assumption on the sign of the polynomial are needed.

## PG2842F · NUMERICAL · All radii
The [output](experiments/control.txt) first reports inherited LP2831 quantities, including its old estimator risk. Rows 0 through 8 then give strict upper bounds in billionths for t in each closed unit interval beginning at that integer. Rational arithmetic covers 288 leaves of width 1/32 and 567 nodes including their ancestors. The largest reported bound is .001995435, below .002028031. The check also tests zero, sign reversal and output clipping. No simulated records enter the risk calculation.

## PG2842G · CONDITIONAL · Scope
Under A this answers the fixed-record feasibility question positively and narrows the MC2841 signed minimax bracket to (.001678,.001995435). The prior lower bound covers arbitrary processing of the same signed records. The ceiling is a worst-risk guarantee, not an observed risk. It bypasses the PE2840 floor family by changing both intercept and slope processing. The comparison to a target is not yet the macroscopic frontier verdict. Next audit the physical cost and benchmark contract, including independent loss, clock, terminal control, calibration and all competing records, before attributing a platform advantage.
