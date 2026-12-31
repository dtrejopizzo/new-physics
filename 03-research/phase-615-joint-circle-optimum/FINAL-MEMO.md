# CLOSED · Joint circle optimum

## Record check

[614-1](../phase-614-storage-price/FINAL-MEMO.md) reopens for a compulsory encoded input and a shared certification record. [Search limits](bibliography/README.md). The grid and visibility point were chosen after design. The [check](checks/circle.py) uses binary strings after the local interpreter rejected int.bit_count. [Receipt](experiments/circle.txt). No priority claim for covariant qubit estimation or GHZ correlations.

## JCO1 · PROVED · Maximin information of a fixed record

Take the [614](../phase-614-storage-price/FINAL-MEMO.md) independently uniform common-offset experiment at L=3 with compulsory encoding, successful source pair and known reference transfer. Fix independent uniform attenuation η before readout. Add phase diffusion with known real first moment v in [0,1] on the relative phase, independent of θ, before measurement. The informative qubit block has weight a=η⁶/2 and Bloch vector v(cos θ,sin θ,0). No environmental access. For a single θ-independent POVM, allowing a recorded random seed, the supremum of the infimum over θ of ordinary pointwise classical Fisher information is

    a G(v),    G(v)=1−√(1−v²).

Indeed refine by the orthogonal block label, which can only increase Fisher by score averaging. In the informative block use half the trace of the POVM as probability measure. Its matrix density exists entrywise in dimension two and has form I+b·σ with |b|≤1 by positivity. Outcome densities are 1+w cos(θ−φ), w=v|b_equatorial|. Their individual Fisher integrands are

    f_w(t)=w² sin² t/(1+w cos t)
          =1−w cos t−(1−w²)/(1+w cos t).

For w<1 the reciprocal denominator has circular average 1/√(1−w²) by tangent half-angle substitution integrating 2/(1+w+(1−w)u²) over the real line. For w=1 use 1−cos t except at the isolated zero, assigned zero score. Hence averaging over θ and using nonnegative integration gives the upper bound since G increases. For v>0 average equality requires equatorial rank-one informative effects almost everywhere after refinement. Maximin equality also requires constant information almost everywhere, no dips below the value, and no score loss from combining sectors at the relevant phases. This is a single-record statement. Adaptive localization across repetitions and collective POVMs on many pairs are outside the comparison.

## JCO2 · PROVED · Simultaneous attainment and discrete cost

Use [613](../phase-613-heralded-phase-fusion/FINAL-MEMO.md) fusion. At party A rotate both X,Y axes by the same known angle β, drawn after acceptance independently of the input, then choose the three independent fair axis bits as before. Retain β, all settings, herald signs, failures and full counts. In the ideal block model the event that all six pairs have single counts selects exactly the informative sector. Its corrected product is a sign with mean v cos(θ−β−kπ/2), k the number of Y settings. The informative parity alone with its event flag therefore achieves a times the setting average of H_v defined below. Discarding failures here means assigning zero information to their phase-independent probabilities, never deleting them from the experiment. For uniform β in [0,π/2) the effective direction modulo π is uniform by the fair parity of k. Binary parity information is π-periodic since it sums both signs: explicitly it is

    H_v(t)=v² sin² t/(1−v² cos² t)=(f_v(t)+f_v(t+π))/2

away from dark points. At v=1 and t a multiple of π the ordinary pointwise information is zero. The continuous average is G(v), attaining JCO1 at every θ.

For β=jπ/(2M), j uniform from 0 through M−1, the effective directions form a uniform 2M grid modulo π. At v=1 worst information is exactly a(1−1/(2M)) since one direction can be dark. For v<1 the grid average differs from G(v) by at most 1/(2M): on a period H_v rises from zero to v² then falls, so its total variation is 2v². On each grid interval compare the integral to the average of the endpoints. The pointwise difference from the endpoint average is at most half the interval variation. Summing proves the bound. At M=128, η=19/20 and v=249/250 the ideal guaranteed information exceeds 0.33 per successful preparation pair. This value does not include aperture or analyzer errors.

## JCO3 · CONDITIONAL · Witness and finite-window transfer

Multiply the complex HPF2 score by exp(iβ). The identity X_β+iY_β=exp(−iβ)(X+iY) restores the identical operator for every β. Even if β is known to all parties before the axis bits, conditioning on it preserves the local bound since multiplication has unit modulus. The convex Gaussian bound holds with the same local rotations. The projected second moment stays ≤2 for every β by the fair parity split. The entire HPF3 concentration proof thus applies. Importantly the full counts and settings are kept for estimation, not just the compressed witness statistic.

Run all 50000 pairs and use the first 19000 acceptances for certification and a robust angle estimate. The other attempts remain in the full information record. Assume the same positive-band guards, independent erasure budget, analyzer tolerances, arbitrary common drift and differential offset at most 0.01 as HPF3, plus independent relative diffusion of first moment v=249/250 on each preparation. The ideal signed mean acquires v, with the same uniform aperture error by averaging. With h,ε from HPF3 the predictable radius is at least av/(h+24ε), bias at most (a/100+72ε)/(h−24ε)+9/2000. The receipt verifies the HPF3 rejection and 0.11 radian angle tests including e=13/250. Their joint probability exceeds 0.999 under these assumptions. This coverage uses no known phase center.

For a distinct finite-window Fisher guarantee assume exact transfer, calibrated ideal axes, stationary independent diffusion and successful preparations. Include zero on failed heralds in each attempted score. Its complex mean derivative differs from iav exp(iθ) by ≤72ε since the joint score operator changes by that norm in the two real components combined and the pre-diffusion signal derivative has trace norm one. The projection tangent to θ therefore has derivative at least av−72ε (hold the projection fixed at the test point). Its second moment is ≤2(h+24ε) by the parity split conditional on acceptance. Score Cauchy–Schwarz gives the conservative positive bound (av−72ε)²/[2(h+24ε)]. No derivative statement is inferred from the biased angle confidence interval.

## OPEN

The common record is information optimal only in the ideal fixed-measurement game. The [614 control](../phase-614-storage-price/FINAL-MEMO.md) still challenges any selectable-source advantage. Determine how much information survives when the input coherence is an unknown many-body nuisance and the channel is calibrated on the same budget.
