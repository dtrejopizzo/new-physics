# Recovering the known-response phase score by adjoint pairing
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RG2566](../phase-2566-resolved-grid/LAW.md), [SG2565](../phase-2565-shared-grid/LAW.md). Change the pulse word, not the signs of both powers. Use the same number of decoded signals and no known-phase electrons.

## AG2567A · CONDITIONAL · Matched controls
Keep RG2566 with independent preparations, fixed finite grid and fresh identical mediator state in each orientation. Assume exact inverse blocks and common phase axes. In the marked branch replace the word C=U^a V^b U^(−a) V^(−b) on half the preparations by V^b U^a V^(−b) U^(−a)=C*. This swaps the two powered generators including which control drives them in time, retaining each generator's original occupation control. Thus cancellation on unmarked paths still holds. No coherent superposition of orders is required. Conjugate the grid correction in the second orientation. Since Tr(ρC*) is the conjugate of Tr(ρC), corrected active means are

    μ_j± = v q_j exp(i(φ ± θ_j)).

This trace notation also means evaluation in any state on the bounded operator algebra, by preservation of adjoints. No return of the mediator to its input state is assumed. There is no finite-drive inverse certificate here.

## AG2567B · PROVED · Local optimum
Write n=N/(2m²), n_j+ + n_j− = n, p as in RG2566. With locally free response angles the regular efficient equatorial information supremum is

    I = N p v² + Σ_j v² q_j² 4 n_j+ n_j− / n.

Indeed give φ unit speed, θ_j speed h_j and all moduli zero speed. Each cell contributes at most v² q_j² times n_j+(1+h_j)²+n_j−(1−h_j)² by SG2565C. Minimize at h_j=(n_j−−n_j+)/n. Quadrature attains these directional bounds simultaneously and radial nuisance has zero score there. Vanishing radial fractions suffice for regular identification. RG2566B realizes free angles with fixed common generators. Balance uniquely maximizes each positive cell and reaches the known-response upper bound even under extra restrictions on the mediator independent of φ. The normalized result is

    I/N = v² [p + Σ_j q_j²/(2m²)].

It reaches direct v² precisely when every active modulus equals one, interpreting the known-modulus case separately at the boundary. For each unitary, modulus one means its action on the state vector in the cyclic representation is scalar by equality in Cauchy–Schwarz. Phase cancellation cannot reverse entanglement-induced attenuation.

## AG2567C · PROVED · Global and adaptive recovery
Products μ_j+ μ_j− have argument 2φ, so active data alone admit the transformation φ→φ+π, θ_j→θ_j+π in the free response model. Both points are physically possible near zero responses by the unshifted Fourier construction of RG2566B. Identity records fix the lift. With fixed positive contrasts the local optimum needs no oracle asymptotically. Use floor(N^(2/3)) pilot records per nonempty stratum, split as evenly as possible across X,Y from the same quotas. Empirical complex pilot errors are O_p(N^(−1/3)) by bounded variance, hence so are their angle and modulus errors by smoothness away from zero. In each stratum of limiting fraction f>0 measure the remaining signals perpendicular to its pilot angle α, with mean q sin(β−α) for true angle β and total modulus q. Estimate β by α plus sample mean divided by pilot modulus (clip below N^(−1/8)). The pilot remainder is O_p(N^(−2/3)) by Taylor expansion and the clipping event vanishes. Conditional independent bounded centered fluctuations have limiting variance 1/(f q²) after scaling by √N by the bounded triangular-array CLT (conditional variances converge and each scaled summand vanishes). Different strata have independent limiting errors. Average opposite angle estimates after choosing the half-sum lift nearest the identity pilot, correct with probability tending to one. Combine with identity by inverse asymptotic variance using consistent pilot moduli. The resulting scaled variance in the limiting normal law is N/I by B. This is pointwise at fixed parameters, not uniform as contrasts vanish.

## AG2567D · NUMERICAL · Separate finite confidence design
Take m=4, N=98304 decoded signals, 3072 per cell and branch. The 70656 identity shots estimate X,Y equally. Pair opposite active trials within each cell. Of 1536 pairs per cell allocate 768 to real and 768 to imaginary product. For real choose XX or YY fairly and report twice the product with YY negated. For imaginary choose XY or YX fairly and report twice the product. Independent preparations give unbiased real and imaginary parts of μ_j+ μ_j−. Average across all active cells, retaining equal weights. Thus at v=.9 and root mean square active q at least .9, the complex product mean has modulus at least .6561. For each component use tolerance .10 on products and .025 on identity. Hoeffding and union give total failure at most

    4 exp(−6912·.10²/8) + 4 exp(−35328·.025²/2) < .00078.

Disk tangency bounds the lifted half-angle error by .11 rad and identity error by .04 rad, so nearest lift succeeds. This gives an active-data check with identity used for the discrete ambiguity. It is not more precise than the identity estimate here. This finite design is distinct from the adaptive efficiency construction. With all active q=.9 the asymptotic information ratio to RG2566 without standards is 1+9·.81/23.

## AG2567E · NO-GO · Untrusted reversal
If corrected reverse means acquire unknown common factor exp(iδ), the active data are unchanged by φ→φ+t, θ_j→θ_j−t, δ→δ−2t. At physical interior this removes all active efficient phase information even for an arbitrarily narrow open interval of biases. The identity branch still carries its original information if unaffected. The product angle would shift by δ/2 after halving. This obstruction concerns an unknown bias, not independent recorded errors.

## AG2567F · NUMERICAL · Replay
[Control](checks/control.py) checks count accounting, score ratio, angular and exponential margins. Heralding, reference-axis drift and hardware validation remain open.
