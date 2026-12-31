# CLOSED · A strict copy-budget separation for a continuous odd moment

## Record check

[306-1](../phase-306-drifting-modes/FINAL-MEMO.md) reopens for same-copy reading. [Search](bibliography/). Priority OPEN. We change the estimand from an entire Lipschitz profile to a scalar in a continuous subfamily. This tests the value of a second output at equal copy cost. Detector channels are an extra resource.

## JSL1 · PROVED · Joint law and comparison within the plane

Take the RES4 stationary gauge-invariant quasifree field on I=[−1/2,1/2] with occupation mθ(u)=1/2+θu on [−1,1], zero elsewhere, −1/2≤θ≤1/2. The mean time density is constant across θ. Use DMO1 with the variable split √r i o+√(1−r) v, its orthogonal partner √(1−r) i o−√r v, and the same balanced ± outputs against e. In the e,i o plane the covariance has diagonal a,b independent of θ by parity and off-diagonal cθ, where

    a+b ≤ (A+B/3)/(2π),    c=√(AB)/(2π) ∫u² CS du ≥ √(AB)(1−.064·3/5)/(3π).

Here A=65/66, B=67/840 by DMO1 integrals. With positive-frequency Fourier convention for the covariance kernel the plus output has mean (a+rb)/2+√r cθ. Reverse the sign of the estimator if interchanging the labels.

The third mean is (1−r)b. Write D=ab−c²θ². The three true pair probabilities are rD for +,− and (1−r)D/2 for each bright port with the third. Indeed each Wick determinant multiplies D by the squared two-row minor of the mode transformation. Triple probability is zero by rank. Subtracting pairs from means gives singles and normalization gives vacuum. In particular only the two bright singleton probabilities have nonzero derivative at zero. With ideal full counting the local Fisher information is

    4r c²/[a+rb−(1+r)ab],

strictly increasing in r since a(1−b)>0. Thus the half split used to learn curvature in DMO2 costs slope information. At r=1 the complete plane Fisher optimum over all POVMs at zero is 4c²/(a+b−2ab). In the Fock basis the derivative vanishes off the one-charge block, where it equals the covariance derivative because D'=0. The symmetric logarithmic derivative is zero elsewhere and has off-diagonals 2c/(a+b−2ab) there. For any effect E, the derivative of its probability is Re tr(ρ E L) with this logarithmic derivative L. Hilbert-Schmidt Cauchy bounds its square by tr(ρE) tr(ρ L E L). Summation proves the optimum, attained by the balanced eigenbasis. The same bound extends to general outcome spaces by finite partitions.

Independent Bernoulli draws matching the two marginal means would instead give 2r c²/[P(1−P)] at zero, P=(a+rb)/2. They need not give the true joint information. This discrepancy alone does not exclude correlated classical simulation.

## JSL2 · PROVED · All single-port adaptive lower bound

Restrict each fresh field copy to one occupation report of any normalized aperture mode, with optional vacuum extension. Allow history-dependent choices and arbitrary estimators. Grant known response d=.1,G=.8, independent binary reports conditional on settings and inputs, and all N=100000 copies for signals. This is a submodel of the nuisance class below. No energy-resolved external channel, joint records or collective measurements are included.

For the chosen mode write its true probability pθ=p₀+θx and z the squared norm of its even aperture part. The derivative operator T has kernel i∫₀¹ u sin(u(t−s))du/π and only even-odd blocks. For |l|≤1, the sine Taylor bound gives kernel magnitude ≤|l|(1−.09l²)/(3π) at lag l, since sin y≤y−.15y³ on [0,1]. Square using (1−.09l²)²≤1−.17l². The second and fourth lag integrals on I² are 1/6 and 1/15. Hence each off-diagonal block has squared operator norm at most half the full squared Hilbert-Schmidt norm, bounded by

    M=(1−.17·2/5)/(108·3.14²),    x²≤4Mz(1−z).

For a second restriction let F_e,F_o be the even and odd packet transforms with no normalization factor. Then ∫|F_e|²du/(2π) on the band is at most 2p₀ by parity. Also |F_o(u)|²≤u²(1−z)/12 by sine and Cauchy, so ∫u²|F_o|²du/(2π)≤(1−z)/(60π). Taking the cross term yields x²≤2p₀(1−z)/(15π).

The observed Fisher information is .64 x²/[.09+.64pθ(1−pθ)]. For z≤.32 use x²≤4M·.32·.68. Otherwise pθ≥max(0,Hx²−.015), H=15·3.14/(2·.68), since √M<.03. Always pθ≤1/π<1/2 by aperture Cauchy. Substituting the lower bound for pθ gives an increasing function of y=x² up to M: on the active branch denominator minus y times its derivative equals .09+.64[(Hy)²−.015−.015²]>0. The [rational check](checks/joint.py) takes the larger information bound I₀.

Use prior density 2 cos²(πθ) on the parameter interval. Its score has second moment 4π². Conditional report scores have zero mean and second moment at most I₀. Private strategy seeds are independent and can be conditioned on. Thus the joint score has second moment ≤NI₀+4π² by orthogonality. Integration by parts with vanishing endpoint prior gives expectation one for estimation error times joint score (clip estimates first). Cauchy bounds worst mean squared error below by 1/(NI₀+4π²) > .001662. This is a global finite bound without an unbiasedness assumption.

## JSL3 · CONDITIONAL · Calibrated joint upper bound

Use r=.97, read the two bright outputs simultaneously and ignore the third. The split is a design choice retaining a weak third port, not an optimum. Assume a constant unknown gain G in [.8,.82] and predictable common offset d in [.09,.10] that can change between copies. Conditional on both true bits and history each reported bit has mean d+G times its own bit (that is, d+G n_j). Allow conditional covariance at least −.001. Use fresh copies and the same response for trusted controls. These are engineering assumptions, not inferred from the controls.

First use 4000 calibration slots. To allow arbitrary offset drift, **in each slot read one filled and one empty reference simultaneously**, with the common d of that slot. Use the average of all 4000 within-slot differences clipped to [.8,.82] as Ghat. The two means differ by G and the difference has conditional variance at most .09+.11·.89+.002 by the covariance floor and marginal ranges. Thus E(Ghat−G)² ≤ (.09+.11·.89+.002)/4000 ≤ (.09+.11·.89)/2000, the looser bound in the certificate. This requires two trusted reference inputs per slot and no extra copy of the unknown field.

For the remaining 96000 copies let X be the reported plus bit minus the reported minus bit. Its conditional mean is 2G√r cθ. Its conditional variance is bounded by its second moment, at most

    2d(1−d)+G(1−2d)(a+rb)−2G²rD+.002
    ≤ .18+.82·.8·(A+B/3)/(2π)+.002.

Indeed expand the squared difference using the conditional covariance floor, drop the nonpositive term and maximize the resulting expression first in G then in d (the derivative in d is positive throughout). Divide the mean X by 2 Ghat √r c and clip to the parameter interval. Conditional on calibration the centered signal errors are martingale differences with that variance bound. Their cross term with gain error vanishes before clipping. Since Ghat≥.8 and θ²≤1/4, the resulting worst MSE is below .001514 by the [receipt](experiments/joint.txt). Thus the joint upper bound is less than .912 times the lower bound for any adaptive single-port strategy. The calibration stage uses 4000 paired readouts, and the signal stage uses 96000 paired readouts. The comparison holds per slot, not per reported bit.

## JSL4 · NO-GO · Differential offsets

If both ports can instead acquire unknown setting-dependent offsets, arbitrary electronics can destroy the inference. For example let the electronics generate independent reports directly from the two marginal probabilities with gain .8. At θ=0 and θ=.05 the marginal shifts times gain have magnitude below .005 by √M<.03 applied separately to each mode. Starting at .095, compensate these shifts by opposite changes of the offsets only during signals. Leave controls unchanged. The full artificial report laws then coincide. This example drops the conditional true-bit channel assumption as well as offset matching. It does not refute JSL3 under its stated model.

## OPEN

Determine whether a separation survives equal total bit cost or comparison with general single-output POVMs, multiple unknown spectral coefficients and interactions. The stationary mean changes in frequency with θ, so this is not a Pauli pair or an advantage over an ideal energy spectrometer. The ratio concerns slope MSE, not full-profile L² loss or a universal uncertainty principle.
