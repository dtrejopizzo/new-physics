# CLOSED · A single joint quadrature audit

## Record check

[Coverage](bibliography/). UR1334 used separate destructive routes. Phase 008 already treats canonical joint measurements. Here the target is an interval of free positions and the statistical test allows missed flags and false alarms. DERIVED, priority OPEN.

## JF1335A · PROVED · Optimal additive noise for a flight interval

Keep UR1334's one electron per excitation and free dispersion P² in units ℏ=1. On each audit propagate freely to t=15. Introduce an independent meter per particle in a centered pure Gaussian state with position variance one and momentum variance 1/4. Read

Y=X+Q,   Z=P−K,

where Q,K act on the meter. Use the standard multiplication domains for positions and Fourier multiplication domains for momenta. The pair is strongly commuting: in orthonormal sum and difference coordinates these are √2 times position on one coordinate and momentum on the other, with joint multiplication domains after partial Fourier transform. The construction defines a joint POVM by compression to the meter state. Identical copies act trivially on lanes and use the same instrument on each excitation, with the output order discarded. No spin or excitation label is reported.

For each s in [−1,1], Y+2sZ has the law of free position at 15+s convolved with centered Gaussian noise of variance 1+s². Indeed separate system and meter in the linear combination. Each quadrature is the self-adjoint free conjugate of position on the transported domain, with Schwartz core. The two tensor factors commute strongly and the initial meter is independent. This marginal identity requires no joint law of sharp positions at distinct times.

For a general half-duration τ>0 the worst added variance over |s|≤τ in this additive canonical model is

Var Q+4τ² Var K+4τ |Cov(Q,K)| ≥ 2τ.

Use the real centered form covariance. The weak canonical identity on the common position and momentum domain gives Var Q Var K≥1/4 by Cauchy–Schwarz (integrate by parts with expanding smooth cutoffs, then use finite moments; for mixed states apply the same argument on a purification). Equality requires zero covariance, minimum product and Var Q=4τ² Var K. These are sufficient. Equality in the vector inequality with imaginary inner product i/2 gives the centered equation (K−〈K〉)ψ=i(Q−〈Q〉)ψ/(2τ), whose square-integrable solutions are displaced Gaussians times a constant vector in the purifying factor. Thus the chosen meter attains the bound at τ=1. This is a variance optimum before binning, not an optimum over all possible certification tests.

## JF1335B · PROVED · Finite bins control a continuum of marginals

Round each of Y−2Z and Y+2Z to the nearest multiple of two. Keep codes from −178 to 178 and an overflow symbol for other rounded values. Classify an electron as left if both codes are within the left plateau [−178,−62] inset by five at both edges. Similarly use [62,178] for right. Otherwise it is unclassified. The ideal audit passes exactly one left and one right. These finite bins can equally be implemented by coarse-graining the joint spectral projections. On a pass, for each assigned particle the unrounded interpolant lies inside its plateau by at least four for all times by convexity. The word interpolant denotes a classical function of meter outputs only.

For one product input component let δ be the unlabelled ideal failure probability. If δ≤.01, take the more probable class for the first particle as its fixed assignment, with the other particle assigned oppositely. With probabilities a,b and c,d in this ordering the pass probability ad+bc≤max(a,b), so a≥.99 and b≤.01. Since δ≥c(1−b), the assigned failure δ+bc is at most δ/.99. Product independence here includes the meters. 

At each fixed science time use A's convolution for the two ideal free positions. It permits a coupling to their individually blurred versions at that time. If either sharp position is outside its assigned plateau, the probability both blurred values are inside by four is at most exp(−4) by a one-sided Gaussian tail with variance at most two. The probability of failing this inset condition is at most the assigned audit failure, by interpolation. Thus at *each* time the sharp assignment failure is at most δ/(.99·.98). Only marginal laws were coupled. Integrating in SA1333B gives win probability ≤.68+204δ. For δ>.01 this holds trivially. Linearity extends the inequality to all separable inputs.

## JF1335C · PROVED · Robust all-trial rule

Assume a trusted classical flag channel after the finite POVM, with detection probability at least .95 on any failed bin and spurious alarm probability at most 10⁻⁵ on any passing bin. These bounds hold conditionally on past history. If f is the observed audit flag probability, a separable input has science win probability ≤.68+215f. Use a private audit probability .65 after state commitment and otherwise choose the UR1334 science settings. Accept if at most six flags occur, at least 30000 science trials occur and the science win fraction is at least .82 in 96000 total trials.

For t=.006 multiply by 1/4 on observed flags, one on clean audits and exp(t win)/(1+.68(exp(t)−1)) on science. The conditional mean factor is at most

1−.65·.75 f+.35·215 f (exp(t)−1) ≤1.

At acceptance the product is at least 4^(−6) exp(30000[.82t−.68t/(1−t)]). Markov bounds false acceptance by 10⁻⁷ even with adaptive separable inputs. This uses the trusted quantum response model of UR1334B. It is not a test against arbitrary communicating devices.

For the independent UR1334 source the ideal free endpoint margins are at least 50 and the blurred variances below 51. A deviation of at most 44 at each endpoint guarantees the desired rounded codes. A union bound on four values gives ≤8 exp(−44²/102)<10⁻⁷ without independence between endpoints. Including the preparation vector error by projection in the dilation gives ideal audit failure ≤(.00032+10⁻⁷)²<1.1·10⁻⁷. Seven or more flags have probability at most [96000·.65(10⁻⁵+1.1·10⁻⁷)]⁷/7! by summing over seven specified trials and iterating conditional probabilities. At zero phase the science win mean exceeds .85. The chance of fewer than 30000 science trials is below 10⁻³⁰ and the conditional lower win tail on any sufficient schedule below 10⁻²⁰ by the bounded-variable argument of SR1332D. Total nominal rejection is below 10⁻⁵. Before selection by wins, squared chord risk is below .00054 uniformly in phase on sufficient schedules. The [check](checks/local.py) verifies numerical inequalities, not hardware.

## JF1335D · NO-GO · Marginal resolution alone is insufficient

A meter that outputs the correct noisy position law at the midpoint but reports Z=0 can miss rapid transit. At time 15 take independent unit-position-variance packets centered at ±120 with momenta ∓60. Both fictitious endpoints equal the midpoint reading, whose variance is two with the specified position blur. The intended assignment passes with probability above .99 by Gaussian tails. The true free centers coincide at zero at time 16 with variance five, so either fixed assignment fails there with probability above .99. This defeats the interpolation guarantee without the calibrated joint law.

## OPEN

The finite-bin POVM specifies an instrument effect, not detector dynamics. Price the independent meter states, two-coordinate coupling and overflow response. The assumed noise tolerances need physical validation. The source and fixed-charge assumptions persist.
