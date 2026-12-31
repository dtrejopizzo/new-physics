# Phase memory, finite risk and the cost of learning a visibility

## Record check

[Design](DESIGN.md), [HF–HI](SWITCHED-COUNTS.md), [HJ–HL](LATENCY.md), [GZ](FIVE-RISK.md), [screen](bibliography/). Reopen the storage calculation by separating occupation survival from rail coherence. The pulse fault allowance and moving prior were developed after inspecting the score dependence. Constants chosen by rational screening. Priority OPEN.

Keep HI's five-mode switched record, independent pairs, common base transmission η in [.7999,.8001] and full-disk squared loss. Write s for additional partner survival. The independent competitor needs no storage. All results concern this record and that comparison class. No universal pooling or device conclusion follows.

## AP1827HM · PROVED · Identifiable quantities with no calibration trials

After attenuation and before the conditional rotation, apply the channel (1−L)Δ+L id to the three partners, where Δ deletes all off-diagonal occupation entries and 0≤L≤1. It is a random phase channel: with probability 1−L apply independent uniform phases to the three rails. This definition does not identify arbitrary environmental noise with one scalar. Assume independent draws and a common L. Denote by x,y the coordinates after the recorded signed permutation O.

In HJ put f=η/2 and u=ηs/2. The flag means are f. The total partner count mean given coefficients v,t is u[3−(v+t)x/2], hence 3u averaged over O. This identifies η and s. On two detected flags, the conditional difference of the plus and minus counts is 2u L y. Indeed the shared orbital has one-body off-diagonal u y/√2 to each private rail before dephasing and the plus/minus switch reads twice the real coherence with their normalized sum. The total count on this same leaf has mean u(3−x). Thus for positive η,s, the recorded settings identify both original coordinates through the longitudinal means and their products with L through the differences. Only the center leaves L undetermined. At zero the entire stored density given either flag pair is diagonal by the HC sector calculation, proving exact blindness even before the final rotation. The statement is identifiability in the probability law, not uniform stability of division by the phase vector.

In the [sector replay](checks/phase_memory.py), multiply the off-diagonal terms proportional to y, xy and the private-rail interference y² by L. The y² term comes from the exchange product, not two independent dephasing events. All diagonal terms stay fixed. Equal-flag switching uses the private symmetric/antisymmetric populations, hence their y² correction is attenuated too. This implements precisely the channel above.

## AP1827HN · PROVED · Finite-sample robust separation

At n=50000 pairs use HG's rotated nominal score estimator with a table evaluated at the midpoint of each interval below and η=.8. No pilot or fitted value enters the report. Each row is a separate design guarantee. Uniformly over the indicated parameters and the full disk,

| Additional survival s | Visibility L | Upper bound on n times worst risk |
|---|---|---|
| [.979,.981] | [.990,1] | 3.967 |
| [.969,.971] | [.992,1] | 3.940 |
| [.979,.981] | [.991,1] | 3.897 |

Each is strictly below the independent lower bound 10125/2546 from HH. One must establish the operating intervals separately. Unknown survival extending all the way to one is not covered by a fixed survival table.

For proof use HJ's risk polynomial A,B,C with T the nominal trace. Each moment has separate degrees at most 4,2,1 in η,s,L by the loss calculation and the affine dephasing channel. Interpolate in centered coordinates scaled by the respective half-widths. The replay uses forward differences for the first two variables and the difference between nominal and upper visibility for the third. Sum absolute nonconstant coefficients to bound deviations a,b,c. The scaled risk is at most

    4(T+a)/T² + max(0, 4(B_nom+b)/T² − (1−c/T)² + n(c/T)²).

Here c/T<1, as also follows directly by inspection of the rational bounds. This uses the worst radius on the entire disk. [Exact transcript](experiments/phase_memory.txt).

## AP1827HO · CONDITIONAL · Dephasing during the switch

Assume HL's uniform vacuum attenuation, and independent Poisson events of rate γ that completely dephase the partners in the storage basis. For a wait τ before the pulse the effective visibility is exp(−γτ), by idempotence of Δ and commutation with phase-covariant attenuation. During the pulse of duration D dephasing need not commute with the rotation. Treat every shot with one or more such events as an arbitrary corrupted report. Assume independent shot histories, a fixed slot across settings, and no corruption outside the modeled interval.

Use the last HN row. It suffices that

    γτ ≤ −log(.991),    1−exp(−γD) ≤ 1/25000,

and that effective survival, including the pulse, is in [.979,.981]. These are sufficient joint conditions only. For example HL's bounded-slew control provides D, and calibrated excess survival can be thinned as in HJ.

The unprojected nominal score report has norm ≤4 for every possible ideal cell and bias norm ≤.0033 by the replay. Define the report as zero on impossible cells. With probability p of corruption, second moment increases by at most 16p and bias is bounded by (1−p) times the ideal bias norm plus 5p. To bound n risk before projection one must also account for the squared mean subtraction in the variance. In fact the exact expression as a function of the report mean μ is

    E||Z||² − ||θ||² − 2 θ·(μ−θ) + (n−1)||μ−θ||².

The change in the linear term is at most 2p(4+1.0033). Thus the partial bound 3.897+16p+n(10·.0033p+25p²) must be augmented by this linear term. Even with this correction the result is below 3.967 at p=1/25000. Projection cannot increase loss. This crude fault argument does not locate the true pulse tolerance.

## AP1827HP · PROVED · A shrinking uncertainty obstruction

Let R_n be minimax risk of the prescribed HF classical counts over the disk and L in [1−Δ_n,1], 0<Δ_n≤1. Even granting exact η=.8 and no extra attenuation, if √n Δ_n tends to infinity then

    liminf n R_n ≥ 2/T_x + 2/(T_x+T_y) = 44973750/8985599 > 5,

where T_x=1198/1875 and T_y=12032/28125 are the unrotated center longitudinal and transverse Fisher contributions at perfect visibility. They are computed as the sum of squared probability derivatives divided by cell probabilities in the replay. The conclusion holds also at any fixed lesser survival since count thinning simulates it without knowing L. This is a limit for the specified record, not for all measurements on the delayed state.

### Proof by nuisance paths

Put ρ=(√n Δ_n)^(−1/2), w=ρ^(3/2) Δ_n/10 and use the product quartic prior of GY on the square of half-width w centered at (ρ,0). Set

    L(θ)=(1−Δ_n/2)ρ/θ₁.

For large n, w/ρ≤Δ_n/10, so the whole square lies inside the disk and the visibility stays in its admitted interval. Also n w²=(√n Δ_n)^(1/2)/100 diverges. A minimax bound may restrict to these joint parameter values, even though a device's visibility is constant across its trials.

For each recorded O the cell law around zero is a positive constant plus a linear longitudinal term in (Oθ)₁ and a linear transverse term in L(Oθ)₂, with a remainder quadratic in θ and affine in L. The remainder's derivatives along the path are uniformly O(ρ): the ordinary derivatives are O(ρ), and the visibility derivative costs O(ρ²)/θ₁. When the transverse axis sees θ₁, the transverse linear product has zero derivative. When it sees θ₂ the derivative in θ₁ is O(w/ρ) and that in θ₂ is ±L. The longitudinal terms are unchanged. All center cells in the replay are positive and independent of L. Consequently the per-pair diagonal information along the path is at most T_x/2+o(1) for coordinate one and (T_x+T_y)/2+o(1) for coordinate two, uniformly. This uses the equal frequencies in the randomized design law, not exact empirical balance. GY's coordinate integration by parts adds 10/w² prior information per direction. Divide by n, invert and sum to obtain the bound.

### AP1827HQ · PROVED · Sublinear visibility pilots at fixed uncertainty

For any fixed nonzero width choose an interior visibility L_* and repeat the proof with L_* in place of 1−Δ_n/2. Even granting m=o(n) additional independent visibility calibration shots with uniformly bounded per-shot Fisher information near L_*, the same lower bound holds. Take ρ=((m+1)/n)^(1/4) and w=ρ^(3/2)/10. Then w/ρ tends to zero and n w² diverges. Pilot information along the first coordinate is O(m/ρ²)=o(n), and zero along the second. This includes trusted parameter-independent probe states sent through one use each of the dephasing mixture: revealing the Bernoulli channel choice bounds information by 1/[L(1−L)] per use. No bound is claimed for a separate noiseless meter of L.

The obstruction reverses the finite comparison asymptotically. Indeed the self-normalized independent GZ estimator has uniform limsup n risk below 4.14 on the same base efficiency interval. In GZ replace the fixed denominator safety fraction .95 by 1−n^(−1/4). Its binomial lower-tail contribution times n vanishes exponentially in √n, and the moment bound tends to at most (η_hi m_max+m_max²)/η_lo⁴, checked rationally. An initial 4.10 target failed for these equal weights. The 4.14 bound suffices. Neither result implies growth of absolute risk with sample size. The penalty concerns the normalized risk and information lost to an unknown nuisance near zero.

OPEN. Can a different rail readout carry a visibility reference at the disk center while preserving most of the phase sensitivity? A positive answer needs a joint estimation and shot-cost bound.
