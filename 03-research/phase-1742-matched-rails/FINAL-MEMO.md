# CLOSED · Matched electronic rails and a persistent bath
## Record check
[Screen](bibliography/). Reopen [1741 D](../phase-1741-fourier-echo/FINAL-MEMO.md) by changing which physical modes store the pointer. Local twirling and protected subspaces are not claimed as original. Numerical budgets selected after analysis. Priority OPEN.

## MR1742A · CONDITIONAL · Hardware and storage algebra
Use [1738 A](../phase-1738-flag-calibration/FINAL-MEMO.md) thermal flags and disk, [1739 A](../phase-1739-reflected-meter/FINAL-MEMO.md) abort and direction faults, and the 1741 modulated Fourier pointer. Keep all 100000 releases, 75 blocks, b=1100 successes per block, at most 1600 processing slots per block including waits and padding. Instead of storing bit j on one frequency-sensitive and one insensitive mode, supply two separately addressable sensitive modes with the same nominal coupling. One electron per pair, twelve electrons on 24 active memory modes. If retaining the original insensitive modes this requires twelve additional matched modes, with the old insensitive modes inactive. Matching does not imply independent addressability; require both. This changes the hardware, not the incoming state or trial budget.

Let N_j be the sum of occupations of the two matched modes. For arbitrary bounded integrable self-adjoint bath coefficients the Hamiltonian Σ N_j ⊗ B_j(t) acts as a bath-only generator on this sector. In particular the former gradient with duplicate weights is Σ 2^j N_j=4095 I. Hopping within a pair, differential potentials and signed density interactions of [1740 A](../phase-1740-meter-pulses/FINAL-MEMO.md) all commute with every N_j. The cancellation therefore holds during the finite pulses including both Fourier boundaries, regardless of the common drift waveform, even for noncommuting bath coefficients. Work in angular units and absorb this term into bath dynamics. Assume a well-defined unitary bath propagator, with all additional interactions bounded and integrable in its interaction picture.

Remove the per-slot complements and block sign. With exact pulses the X report is now the signed shift sum plus the initial position, divided by b, without wrap since 1100+125<2048. The initial modulation changes each translation by the same scalar sign. Y has the cosine moments of 1738 B at m=125. The serial budget in five-pulse equivalents is
    L=2(144+7·66)+1+1100(3+7·12)=96913.
Thus 484565 driven windows, or at most 5(L+500·87) reserved pulse lengths for a fixed padded block. Use 1740 B peak and slew times. Acquisition, reset, ideal state preparation, decoding, success checks and readout remain separate assumptions. Their waiting times count in the bath exposure while the pointer is live.

## MR1742B · PROVED · Local differential exposure
For each block initialize a fresh pointer in a private uniformly random product Pauli frame P. This means preparing P times the nominal state, conjugating every pointer control by P, and decoding the final bit permutation classically. Local axes and interaction signs change without additional gates under the selectable-control assumption. Assume fractional gain errors transform covariantly with the commands, so in decoded coordinates the actual drive including these errors is independent of P. Outside this drive allow
    Σ_j H_j(t),   H_j(t)=Σ_{a=X,Y,Z} σ_{j,a} ⊗ D_{j,a}(t),
with arbitrary shared bath, no leakage, and h_j=∫‖H_j(t)‖dt. These physical coefficients and the bath Hamiltonian must be independent of the fresh frame. They may depend on earlier blocks. In decoded coordinates conjugation by P_j averages each H_j to zero. A further arbitrary residual of integrated operator norm ≤r per block costs at most r in trace distance by Duhamel and may be removed first.

For any incoming bath state the frame-averaged output law changes from omitting all H_j by at most Σ h_j² in total variation. To prove it remove one site at a time, fixing all other frames. Include all remaining interactions and imperfect controls in the unperturbed propagator, independent of P_j. Retain classical outcomes by dilation, with fresh ancillary systems, through the block. In this interaction picture the first integral of the density equation is linear in the conjugated perturbation and vanishes on averaging. The exact remainder after one substitution is a time-ordered double commutator on the actual earlier state. Its trace norm is at most
    4 ∫_{s<t} ‖H_j(t)‖ ‖H_j(s)‖ ds dt = 2h_j²
since states have unit trace norm. Divide by two and telescope. This argument uses no factorization of the bath across sites and no temporal independence. It bounds reported records with the private frame discarded, not a law conditioned on the frame.

After removing these terms the bath decouples. By 1740 B, at common fractional gain cap .000016 per composite group the conditional block law is within
    δ=L u³/[6(1−u/4)] + Σ h_j² + r,   u=8·.000016
of the ideal meter with the same classical direction fault law. Use h_j≤.0005 for each matched pair over the whole block and r≤.000001. These are dimensionless action limits, not per-slot error rates.

## MR1742C · CONDITIONAL · Uniform risk with bath memory
Assume the source, flags and direction faults are independent of the pointer bath, with fresh independent signal states and fresh private frames. Bath memory can persist across all blocks. Condition on the entire accepted flag schedule, not future meter data. Take independent direction flips with probabilities fixed in advance and bounded by p=.001. The ideal block means μ_i are deterministic given this schedule and parameter. Given earlier reported blocks the incoming bath may have changed arbitrarily, but B applies to each such conditional state. Only previous reported data enter the conditioning. No reset of the bath is used.

Let R=2.2 bound the report norm by the signed range and Y normalization. Each conditional mean differs from μ_i by at most 2Rδ. Each conditional summed variance exceeds its ideal counterpart by at most (R+1)²δ as an upper bound, by evaluating centered loss around μ_i of norm ≤1. Subtract the actual conditional means. The resulting martingale differences are orthogonal in expectation by conditioning on the past. Adding the deterministic ideal bias to their average therefore gives squared L² norm at most
    U=U₀+(R+1)²δ/75.
Here U₀ is the preprojection ideal bound of 1739 C with D=0, W=(1+c₄)/2−c², V the binomial position variance, and no abort terms yet. Explicitly, N=82500, e from 1738 A, A=1−e,
    U₀=(1+V/b+1/c²)/N + max(0,(e+2p)²−A²(1−2p)²/N,e²−A²/N+(b−1)W/(Nc²)).
The omitted predictable mean changes can correlate with previous noise. Their average has L² norm ≤2Rδ. By the triangle inequality, projection to the disk, and the two abort bounds, total worst risk is at most
    (√U+2Rδ)²+2^(−32)+2^(−64) < .000025714 < 1/38875.
This compares to the adaptive single-release passive encoding lower bound in 1738 D, which grants arbitrary receiver memory. It does not compare to coherent cross-release encoding. The small certified separation is insufficient for a macroscopic claim.

## MR1742D · NO-GO · Two necessary distinctions
On the original unpaired frequency register K=diag(0,...,4095) an invariant subspace on which every exp(iαK) acts as a scalar has dimension at most one: differentiation gives a single eigenspace. This rules out retaining the whole pointer by mere basis relabelling under that scalar-action requirement. It does not exclude active correction or a different coupling geometry.

If physical differential error can depend on the current private frame, choose H_phys=P_j Z P_j* times a constant with total area h during idle storage. In decoded coordinates this is always the same Z rotation. On a plus-X test state trace distance is |sin h| by the pure-state overlap, first order at zero. Hence uniform quadratic suppression fails under arbitrary command dependence. This is a channel stress test, not a lower bound on the specific disk estimator.

## MR1742E · NUMERICAL · Decision
[Exact replay](experiments/local.txt) checks the duplicated gradient on all 4096 words, Pauli sign averages, conditional risk terms and circuit counts. It bounds √U by .0051 in the cross term. OPEN — test whether actual detector controls can separate the common bath coupling from the command-dependent differential term while meeting the block-integrated budget. The model introduces a matched hardware resource and still assumes ideal loading flags and no leakage. No universal ceiling or gate closure.
