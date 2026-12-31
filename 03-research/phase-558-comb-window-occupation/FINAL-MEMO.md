# CLOSED · Temporal concentration on a sparse energy comb

## Record check

[557-1](../phase-557-spectral-dwell-action/FINAL-MEMO.md) reopens for finite time support. [Search limits](bibliography/README.md). Period, pulse and late window chosen after design. Priority OPEN.

## CWO1 · PROVED · Exact window operator and translation obstruction

Use the extended static scattering comparison of SDA1. In energy u=k²/64−16 write g(u)=√(32/k) f(k), preserving norm. For either regional field X in SDA1 put M(u)=√(32/k) X(k), valued in operators from the finite input space to the spatial direct sum over the regions. Ignore the common carrier. On a compact positive-momentum band S, the windowed field is

    Tg(t) = 1_I(t) ∫_S exp(−itu) M(u)g(u) du / √(2π).

The squared occupation is the form of T* T with kernel M(u)*M(v) ∫_I exp(it(u−v))dt/(2π). For finite regions and bounded I the kernel defining T is Hilbert-Schmidt by bounded scattering amplitudes and finite input dimension. Thus the sharp maximum over normalized inputs is the top eigenvalue of the positive compact form (zero if T vanishes), also after compression to any closed preparation subspace. This need not equal the maximum over a fixed-modulus family.

Translating I by c is equivalent to multiplying g by exp(−icu) on the original window. Even a fixed spectral modulus therefore gives no improvement from absolute placement if arbitrary spectral phases are allowed. There is no positive uniform lower bound either: translates of any one nonzero output have vanishing mass in a fixed bounded window as the displacement diverges, by integrability. This control concerns unrestricted phases, not fixed within-cell envelopes.

## CWO2 · PROVED · A width-independent comb bound

Conditional on the classical sector q of [PCM1](../phase-534-paired-circle-median/FINAL-MEMO.md), the occupied energies lie in intervals of width w=2⁻²³ centered at u_q+jδ with δ=1/4096. Set P=2π/δ. For any interval of length at most P the local squared occupation is at most w/δ=1/2048 times its own all-time value. This holds separately for the wave and its static covariant momentum, with reflection and arbitrary energy-dependent static mixers included.

Indeed let h_j(v)=(Mg)(u_q+jδ+v) for |v|≤w/2. Drop the carrier. At each t apply Cauchy–Schwarz in v to the integral of exp(−itv) Σ_j exp(−itjδ) h_j(v). The squared norm is at most w/(2π) times the v integral of the squared sum. Enlarge the time interval to a full period. Orthogonality leaves P Σ_j ‖h_j(v)‖² inside the v integral. Plancherel gives the assertion. Purification within a sector and averaging over a classical sector preserve the inequality. A coherent superposition across q cannot be averaged this way. For longer intervals multiply by the ceiling of length/P and cap at one.

This factor is nearly attained in the unrestricted scalar Fourier problem: take a normalized constant amplitude in one cell and center the period at zero. Its squared time density is w/(2π) times (sin(wt/2)/(wt/2))², giving at least (w/δ)(1−(πw/(2δ))²/6)² by the sine series. This example does not assert saturation on PCM inputs.

## CWO3 · CONDITIONAL · Local pulse and known launch time

For [SDA3](../phase-557-spectral-dwell-action/FINAL-MEMO.md) fields supported within one period, insert 1/√2048 into both spacetime norm estimates before the time Cauchy–Schwarz step. This uses the static comparison only, so perturbed sidebands are allowed. For the same unit parallel slices take the sine-squared pulse of duration 25000 and peak 2·10⁻⁸. The [check](checks/window.py) bounds the comparison amplitude error below 46 ppb, within TFA3. The unmodified SDA3 expression exceeds 100 ppb already from its linear vector term. The projected-input correction 2b remains separate. Under all remaining TFA3 assumptions the AFG decisions follow.

For a further placement bound assume the incident energy envelope in the clock convention of CWO1 has weak derivative norm ≤π/w. This includes disjoint normalized cosine cells with arbitrary constant phases per cell and unit total weight, by endpoint vanishing and direct differentiation. Consider aligned unit intervals in one parallel layer, and assume the sum of maximum layer lengths including terminal extensions is ≤K=601000000 in each direction as permitted by RDP2. At each common slice coordinate the forward transfer is a projected product of contractions. Its u derivative norm is at most JK with J=1.001 bounding dk/du, by differentiating each propagation diagonal. The return uses a full forward and partial reverse product plus r, so its derivative norm is ≤2JK+1 since |dr/du|≤1. Both product norms are ≤1. The factors √(32/k) and k/33 are bounded by J and 1 respectively, with derivatives below one on the signal band. Thus for wave or momentum divided by 33, M has norm ≤3 and derivative norm ≤J(3JK+1)+6, also after integrating over the common unit length. Static phase choices do not affect this bound.

By differentiating Mg and using temporal Plancherel the spacetime norm weighted by |t| is below 2·10⁹. On any window with |t|≥10¹³ the unweighted norm is therefore below 1/5000 for each normalized field. Time here is measured from the specified incident phase origin. An unknown linear spectral phase can shift that origin. No laboratory timing or launch precision has been inferred.

## OPEN

Determine how much coherence between hidden sectors can be tolerated before the one-sector concentration certificate fails. This affects the source assumptions underlying the benchmark.
