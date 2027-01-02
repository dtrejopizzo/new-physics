# Overlap is measured in the complementary output sector
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PI2569](../phase-2569-pair-information/LAW.md), [passive antecedent](../phase-028-orbital-readout/PASSIVE.md). Reopen perfect interference by pricing unresolved labels. The receiver is fixed, without a global optimization over arbitrary label-processing networks.

## OC2570A · CONDITIONAL · Labels
Retain PI2569A with independent identically prepared pairs and 0<t<p<1. Attach an internal Hilbert space K to each input, possibly L² of a continuous frequency band. Assign labels in source order A,B before fermionic creation. The one-electron-per-source sector is isometric to this ordered tensor product since sources are orthogonal. Assume a label state σ independent of the rail density and unknown phase, and transformations identical across labels. Counters resolve total occupation 0,1,2 in each output port, ignoring K. Let S exchange the two label factors and κ=Tr(σS). For product labels κ=Tr(σ_A σ_B) by expansion in an orthonormal basis, hence κ=|〈f,h〉|² for pure envelopes. Use 0<κ<1 for regular estimation. The separable comparator acts only on the original rails.

## OC2570B · PROVED · Distribution
For one count in each rail label ℓ=0,1, with port signs s0,s1, the probability is

    [p − s0 s1 κ t cos(β+α)]/4.

In PI2569C the 01 amplitude carries the identity on ordered labels and the 10 amplitude carries S because outputs are ordered by rail. Tracing their interference yields κ. On an equal-rail input the amplitude into distinct ports is −(I+S)/2 in port order, giving split probability (1+κ)/2. The two double-occupation probabilities are equal by balanced mixing (changing the port only changes the amplitude sign), hence each (1−κ)/4. Equal rails 00 and 11 each occur with probability (1−p)/2. These formulas extend by boundedness and trace-norm approximation from finite label sums. Thus the even-sector split sign (+1 for distinct ports, −1 otherwise) estimates κ without consuming odd records.

## OC2570C · PROVED · Threshold and calibration price
The count factors into parity, even split sign, and odd interference sign conditional on parity. At quadrature the phase score has zero covariance with every nuisance score: the odd sign is fair and nuisance derivatives of its conditional probability vanish. The per-pair local information supremum for this analyzer is therefore

    F = 4 κ² t² / p,      F/F_sep = κ²/p.

Indeed at any α the known-parameter value is multiplied by sin²(β+α)/(1−(κt/p)² cos²(β+α))≤1. Pilot settings as in AG2567C localize β modulo 2π and estimate the product κt. A vanishing radial fraction suffices. Strict advantage requires κ>√p, or pure wave amplitude overlap above p^(1/4). For fixed nonadaptive analyzers collecting both quadratures, the even records identify κ and the odd fringe identifies κt, hence t. Even calibration provides (1−p)/(1−κ²) information per pair on κ. This is also the efficient κ information when t is free, since holding κt fixed removes all odd dependence. An independent calibration using only equal rails would cost N(1−p) such pairs to match the even information in N science pairs. No independent calibration is needed under A. As p approaches one, the even information vanishes at fixed interior κ.

## OC2570D · NUMERICAL · Simultaneous confidence
For N=50000 decoded pairs let P be the odd fraction and Khat the mean split sign over M even pairs. Abstain if M<24000. Otherwise use the lower certificate

    max(0,Khat−.03)² / min(1,P+.01).

Hoeffding bounds the two-sided parity error by 2 exp(−10). Conditional on the parity list the split error is at most 2 exp(−10.8) by the same inequality with range two. Thus probability of a bad interval on reporting is bounded unconditionally by .000132 (joint event of reporting and error, not error conditional on selection). At true p=.5, κ=.9 the good parity event ensures M≥24500. On the joint good event the lower certificate is at least .84²/.52>1.35, versus true ratio 1.62. These are prospective bounds for local information ratios, not measured precision or a finite estimator risk. The certificate needs t>0 and assumes 100000 decoded electrons without missed counts.

## OC2570E · NO-GO · Hidden sector dependence
Take p=.5 and even κ=.9. Compare a factorized device with t=.30 and odd κ=.9 to one with t=.45 and odd κ=.6. For the latter tensor the normalized odd and even rail blocks separately with their respective product label states before mixing the blocks. These states exist using f and sqrt(κ) f + sqrt(1−κ) h for orthonormal f,h. Both rail states are positive and have the same even counts and κ_odd t=.27, so every analyzer phase gives exactly the same count law. The rail-only separable benchmarks differ and the actual ratios are 1.62 and .72. Hence even infinite statistics on this receiver alone cannot certify advantage without a cross-sector assumption. This example uses admissible retained density matrices, without claiming a common microscopic preparation.

## OC2570F · NUMERICAL · Replay
[Control](checks/control.py) checks rational margins, tails and matching count coefficients. No detector validation.
