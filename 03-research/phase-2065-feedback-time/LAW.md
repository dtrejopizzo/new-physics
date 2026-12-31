# Paying for a measurement choice with a decaying electronic memory
## Record check
[Design](DESIGN.md), [screen](bibliography/), [score messages](../phase-2064-score-messages/LAW.md), [hybrid state](../phase-2063-diffuse-tail/LAW.md), [control](../phase-2036-slew-frontier/LAW.md), [packet](../phase-2035-programmable-risk/LAW.md). The choice of split, example lifetimes and two rounded slopes were selected during design exploration before the final interval check. Priority and independent hardware review open.

## FT2065A · PROVED · Matched experiment
Fix the SM2064D single-electron packet and clean path. Keep both equal-clock register modes at clock zero and just the late output at clock one of the positive staggered pair, discarding its partner. Divide that output equally among n thermal ports before capture. Use s for register excess, d=0 for its path derivative, a>0 for the rephased bright-dark tangent, u>0 and w≠0 for total remote excess and derivative. The path holds b fixed. All remote counts reach the final estimator in both experiments.
The immediate receiver performs any register POVM before obtaining those counts. The waiting receiver holds both modes unmeasured for Δ=T/2 plus processing time, denoted together by W>0. One classical bit then selects a passive pulse with the SF2036B peak and slew bounds, followed by counts. Equal independent vacuum loss over duration l has power survival exp(−l/τ). Passive static routing before the identical register gates sets their immediate X basis in SM2064 notation. Both receivers have access to that same basis change. Fixed calibration and phase compensation are assumed, with no storage of the remote bits in quantum form. Compare local Fisher information at fixed capture, not the global optimum over capture networks.

## FT2065B · PROVED · Exact loss transformation
For common survival η independent of record the register thermal parameter is p=ηb, while its excess and tangent become ηs and ηa. The remote background remains b. Indeed vacuum attenuation scales the register amplitude by √η and its thermal covariance by η. Equivalently, for each remote record the unnormalized register state is the marginal plus U times its thermal state, times the remote background probability by DT2063A. Attenuate these terms separately. The resulting thermal state has parameter p and the marginal is the quasifree state of the attenuated covariance by the vacuum dilation and the determinant moment rule.
Use C=p(1−p), t=ηs/(2C), A₀=1+(1−2p)t. For L remote clicks put z=(L/n−b)/(b(1−b)), U=uz, V=wz, A=A₀+U, D=A²−t². Expectations below use L binomial(n,b) under the background measure. With h=ηa/(CA), g=−tV/D the unrestricted feedback information is
    J(η)=E[(1−p)V²/(A−t)+pV²/(A+t)+2CA h²].
This follows by summing the squared diagonal scores and the single-sector cross term of DT2063B. The exact deficit for measuring antipodes with slope r (Z component divided by X component) is
    E[2C A D (h r−g)²/(A²+D r²)].
This is the mean of the two SM2064B effects and permits r selected by a message. For the immediate receiver use η=1. With K=E[(A−t)(−g,h)ᵀ(−g,h)], all immediate POVMs are bounded above by J(1)−2C det(K)/tr(K) since the larger eigenvalue is at most the trace. A specific immediate lower bound uses r=0.

## FT2065C · PROVED · Control cost and time ordering
An antipodal slope r needs a port mixing angle |arctan r|/2 from the static X basis by the two-level rotation formula. A triangular pulse of duration l realizes any angle up to J_s l²/4 if J_s l/2≤A_s, where A_s,J_s are peak and slew caps. Scale the pulse and choose its phase according to the bit. Equal loss commutes with these rotations by SF2036B. At a longer lifetime one may add common vacuum attenuation to reproduce any lower survival. An upper bound for any waiting strategy with at most k messages is the optimal k-message information immediately after W, since subsequent processing depends only on the message and can be included in the register POVM. In particular J(exp(−W/τ)) bounds even unrestricted feedback without control time. These claims exclude bypass or a measurement before the mandatory wait.

## FT2065D · PROVED · Leading lifetime frontier
Let F_imm be the best immediate value and F_wait the best one-bit value in A. For fixed W and fixed positive control caps, let n grow with τ=τ_n and nW/τ_n→c finite. Define
    B=s²w²/[2C² A₀(A₀²−t²)] at η=1,
    P=2b+s,    K_loss=4a²P/[P−2b(b+s)]².
Then
    lim n(F_wait−F_imm) = 2B/π − c K_loss.
In particular the critical dimensionless scaled delay is c*=2B/(π K_loss). Equality of the leading terms does not decide the sign at the boundary.

Proof. The register-only information is Q(η)=4ηa²/[P−2ηb(b+s)] by CC2055B, with Q'(1)=K_loss. For any η_n→1, n[J(η_n)−Q(η_n)] tends to the same limit as at one. Indeed in B, the functions of z are rational with uniformly bounded third derivatives on its compact range near η=1 by the positive floor. Their value at zero is Q, the linear term averages to zero and the quadratic coefficient is continuous. E z²=1/[nb(1−b)] and the third absolute moment is O(n^(−3/2)) by DT2063D.
The proof of SM2064E applies to the same convergent sequence: the record law under the background is unchanged, h tends to the same positive constant and √n g has the same limiting linear coefficient on bounded standardized click deviations. The global domination uses the same uniform floor. In the lower bound the compactness and Fatou argument for three effects per message is unchanged. Thus for k=1,2 the leading deficits from J remain B and B(1−2/π). This gives the upper bound by C since n(1−exp(−W/τ_n))→c.
For attainment use the sign of L−nb and the two SM2064E slopes for the normal centers ±√(2/π), each of order n^(−1/2). The corresponding triangular pulse durations are O(n^(−1/4)) by C and obey the peak cap eventually. Pad to a common duration. Its extra loss is o(1/n) since n/τ_n is bounded. The same limiting upper construction for the deficit applies, proving the formula. This assumes the time to collect the bit remains fixed as port count grows.

## FT2065E · NO-GO · Fixed lifetime
For fixed finite τ and W>0, the waiting ceiling tends to Q(exp(−W/τ)) strictly below Q(1) by B and the positive derivative in D. The immediate X basis reaches Q(1) in the limit. Even if nW/τ_n diverges without a limit for τ_n, eventual loss follows by comparison with a longer lifetime nW/c' for any fixed c'>c*, using the one-bit upper bound. Hence a fixed physical lifetime cannot retain the one-bit advantage under unlimited splitting in this experiment.

## FT2065F · PROVED · Finite packet certificate
Set n=1, θ=0, b=.054 and send half the input to each bank. Then s=.9(A_packet+C_packet)/2, u=s/2, w=a=.9 S_packet/4 by CC2027A and SM2064D. The determinant equality for a uses the vanishing of H,G at zero in PR2035A. Use W=.60T including .10T processing, A_s T=4 and J_s T²=16. A pulse of length .25T permits angle .25 with peak 2/T. The two fixed slopes .04 for no remote click and −.37 for a click both require less than .20 radians. For τ≥425T the .85T elapsed time gives survival at least .998 by exp(−x)≥1−x. Equalize down to .998. At τ≤80T even the mandatory wait gives survival below .993 by exp(−x)≤1/(1+x).
Section H gives these outward bounds in billionths of inverse radians squared.

| Quantity | Bound |
|---|---:|
| Immediate X information | ≥597855 |
| All immediate POVMs | ≤598697 |
| One-bit paid design at long lifetime | ≥599132 |
| Waiting ceiling at short lifetime | ≤597126 |

The long-lifetime gain over all immediate strategies on these same modes is at least 435 billionths, over 0.072 percent. At short lifetime even free choice after waiting loses. Since the fixed strategies and the score upper bound vary continuously with phase at full rank and nonzero transverse tangent, strict separation persists locally at this design point. No neighborhood width is certified.

## FT2065G · CONDITIONAL · Physical scope
Under the stated vacuum, timing and calibration model, c* at this split and phase lies between .010702365 and .010709397. The asymptotic crossover scale is thus about 93.4 n W in lifetime. This scale is not the n=1 threshold. The example uses dimensionless assumptions, no measured device parameters. Feedback hardware noise, finite temperature, resource-matched changes of the capture network, nuisance learning and risk at a fixed shot budget remain unpriced. In particular this local improvement does not meet the macroscopic gain gate. Next determine how unknown gain and background alter the comparison after charging calibration.

## FT2065H · NUMERICAL · Replay
[Code](checks/control.py), [output](experiments/control.txt). Rational interval operations propagate [TC2059H](../phase-2059-trine-cost/checks/control.py) enclosures. The last output line also uses billionths. The π bounds follow by alternating arctangent sums using π=16 arctan(1/5)−4 arctan(1/239), obtained by the tangent doubling rule twice and subtracting angles in the first quadrant. The selected slopes are fixed, not optimized in the certificate. No novelty claim.
