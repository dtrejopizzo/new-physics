# CLOSED · Finite risk against adaptive Slater measurements

## Record check

[Coverage](bibliography/). CR1301A averaged the phase torus before the experiment. Adaptive designs invalidate that step. Replace it by a pointwise bound and strengthen the attainable risk calculation. Constants selected after screening. All results DERIVED. The initial proof uses continuous masks. Section E restores the five-point masks of CR1301B.

## AR1302A · PROVED · Pointwise information bound

Use SI1300A with m complementary blocks of equal weight, common radius 0<r<1, and c=2^(1−L). For a refined Slater POVM the density relative to the normalized trace measure μ is 1+x with x=rΣ v_j cos(φ_j+α_j), 0≤v_j≤c and Σv_j≤1 by SI1300B. For every phase vector and every effect,

‖∇x‖² ≤ c r² Σ v_j sin²(φ_j+α_j) ≤ c(r²−x²).

The last inequality follows from weighted Cauchy–Schwarz on the cosines. Since |x|≤r<1, division by 1+x bounds the Fisher trace integrand by c r²(1−x). Integration gives trace ≤c r² because ∫x dμ=0. Coarsening preserves the bound by conditional variance. Unlike the sharper torus average, this controls repeated conditional choices.

The pointwise trace ceiling can be reached at a prescribed common zero phase vector. Use the SI1300C matching POVM, fixing all edge bases to X except one Y per matching. Every nonzero complementary amplitude product is imaginary with v_j=c, including the real CAR ordering signs. Thus x=0 and Σv_j²=c for every effect. This shows why simply transferring the nonadaptive trace bound to each history would fail. It does not imply global adaptive minimax attainability.

## AR1302B · PROVED · Adaptive risk floor

Allow the next one-copy POVM to depend on any past classical history, provided it resolves into Slater effects. Include randomness in the transcript. At each fixed history the policy is parameter-independent, so the conditional score has conditional mean zero and conditional second moment trace bounded by A. Cross terms vanish by conditioning on the later history. Parameter derivatives are legitimate since the likelihood ratios relative to the conditional normalized trace measures lie in [1−r,1+r] with bounded derivatives. At most N uses may be padded by dummy records. The integrated transcript Fisher trace is at most N c r².

This includes finite within-copy sequences of passive unitaries, individual mode occupation measurements with feedback and independent Slater ancillas. Refine the final record by complete occupation measurement of all remaining modes. Pull a terminal occupation vector backward along a branch. A passive adjoint preserves decomposability. The empty projection applies the exterior power of the one-particle complement projector. The occupied projection contracts by the mode and wedges it back. Contraction of a simple wedge is simple or zero by choosing all but one occupied basis vector orthogonal to that mode. Removed measured modes can be retained frozen along the branch. Contracting out known occupied ancilla orbitals and projecting away the ancilla subspace again yields a simple wedge or zero. Thus every refined branch effect on the fixed input sector is Slater. This proof excludes coherent cross-copy memory, joint unresolved parity projections and arbitrary interacting ancillas.

The periodic integration-by-parts inequality in CR1301A now gives for worst expected average squared chord loss

R ≥ 1/(1+N c r²/m).

For L=3, m=10, r=.3, N=100000 this is 1/226. The bound holds for biased angle estimators and ideal equipment.

## AR1302C · PROVED · Exact orientation symmetry and sharpened batch risk

Keep the stationary common instrument, random matching Slaters, 75000 science and 25000 calibration shots of CR1301B. Use independent continuous uniform input phases on every mode and trial. Assume only |g_j|≥.95 for each of the ten labels. Write q_j as in CR1301B. The chord estimator subtracts calibration argument from science argument with independent uniform fallback angles for zero batch means.

For one label each complex score W is zero or of modulus two. Its mean has modulus d≥.0285 for science and d≥.095 for calibration. Every positive integer moment E W^k for k≥2 vanishes: the kth Fourier multiplier has some coordinate of magnitude k whereas each probability contains only occupation differences of magnitude ≤1. The calibration sign and mask-independent matching filter do not change this. Rotate to make the mean positive. Conditional on nonzero score the angular distribution is symmetric under reflection since all sine moments vanish (trigonometric polynomials are dense in continuous periodic functions). Therefore the argument error of each batch is symmetric. The batches are independent. If their separate chord risks are R_s,R_c, the combined risk is exactly R_s+R_c−R_s R_c/2 by expanding the cosine difference.

For a batch of n scores write W/d=1+U+iV after rotation. Put X,Y equal to the sample means of U,V. As in CR1301C, E UV=0, E Y²≤v=2q_j/(nd²), |U|≤H=1+2/d, and E X²Y²≤v²+H²v/n². For the raw real and imaginary parts a,b of W, a b²=Re(4W−W³)/4 since W is zero or has modulus two. Thus E[a b²]=d, and E UV²=1/d²−E V²≥−E V². Hence −2 E XY²≤2v/n by independence.

On X≥−a₀ with 0<a₀<1 the squared chord is at most Y²/(1+X)² by the arctangent bound. Use

(1+X)^(−2) ≤ 1−2X+K X²,   K=(3−2a₀)/(1−a₀)²,

since (3+2X)/(1+X)² decreases on that interval. The polynomial is nonnegative everywhere. Extending its expectation to all outcomes and using squared loss four on the excluded tail gives

R_batch ≤ v(1+2/n)+K(v²+H²v/n²)+4 exp(−a₀²/(2(v+H a₀/(3n)))),

by CR1301C's Bernstein estimate. No asymptotic approximation is used.

## AR1302D · PROVED · Finite separation with calibration

The label effects sum to at most identity, so Σq_j≤1. Moreover q_j≥|g_j|/10: for the two positive signed effects, bound each off-diagonal modulus by the arithmetic mean of its A,B diagonal entries, then sum. Thus q_j≤1−9·.095=.145 and the average q is at most .1. Use v_max from .145 for the tail and one factor in v², and v_mean from .1 for all remaining linear factors. Use the lower bounds on d for both v and H. With a₀=.40 and .24 respectively the [exact calculation](checks/local.py) gives

worst expected average squared chord loss < .00428 < 1/226.

The relative risk reduction guaranteed against adaptive single-copy Slater readout exceeds 3.2 percent. This is an average across ten coordinates, without a worst-coordinate claim. The stronger nonadaptive comparison of phase 1301 used a different bound and masks. The present guarantee includes the same label and attenuation errors via CR1301D, subject to stationary response and trusted input masks. It is an upper-versus-lower comparison, not an observed advantage or an exact minimax risk. The 100000 shots still use an extra pointer per receiver run. Neither elapsed time nor cross-copy quantum controls are matched.

## AR1302E · PROVED · Five settings per phase suffice

Post-design refinement. With independent fifth roots the first three raw complex moments used in C are unchanged since the second and third target character multiples cannot match an occupation difference modulo five. Reflection symmetry need not hold. For a single batch let Z=1+X+iY with angle error α. The bound

|sin α−Y|=|sin α|·|1−|Z|| ≤ 2 |Z−1|²

holds also at the zero fallback. Indeed |sin α|≤|exp(iα)−1|≤2|Z−1| by the triangle inequality. Thus |E sin α|≤4v. Independence of batches bounds the additional chord risk from the sine product by 32 v_s v_c. Average with the peak science and mean calibration bounds of D. The [certificate](checks/local.py) yields average risk below .00442, still strictly below 1/226. The margin is small. A tighter estimate uses |sin α|≤|Z−1| by the distance from 1 to the line through Z, also valid at zero. This reduces the additional term to 8 v_s v_c and the verified upper bound to .00431. The guaranteed reduction exceeds 2.5 percent under the original discrete control protocol.

## OPEN

Price phase setting errors and tolerate time-varying gains. Compare equal physical budgets including the parity-gate duration. No priority or experimental claim.
