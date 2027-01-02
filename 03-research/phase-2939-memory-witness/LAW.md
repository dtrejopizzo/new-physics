# Sharp length of a quantum memory phase witness
## Record check
[Design](DESIGN.md), [screen](bibliography/), [transition model](../phase-2938-transition-law/LAW.md), [phase source](../phase-2935-visible-response/LAW.md). Reopen 2938-7 with a fixed unknown instrument. Population identification and statistical resolution are separate.

## MW2939A · CONDITIONAL · Model
Use independent preparations from the vacuum comparison with the common phase twirl of VR2935A. The incident state has form ρ(w)=ρ₀+Re(w)ρ₁+Im(w)ρ₂, |w|≤1. A controlled phase on the second logical word gives w=az for an unknown disk point z and a in {1,−1,i,−i}, or w=a on reference bypass. Indeed after cancelling odd leakage coherences only the logical off-diagonal depends on the random phase. Fixed loss, phase and loading can enter the coefficients. The modes may occupy the continuum lanes of 2925. Independence is not assumed for the actual thermal field.

A time-homogeneous instrument consumes each preparation and a d-dimensional memory initialized at σ, returning a finite outcome o and updated memory. Count all persistent degrees of freedom. No direct task disclosure. By linearity in the input the outcome map on n=d² real Hermitian coordinates is

    T_o(w)=A_o+Re(w)B_o+Im(w)C_o.

Require completely positive maps with trace-preserving sum throughout the disk. Word probabilities are traces of chronological products acting on σ. Allow independent reinitialization for repeated word experiments, not within a word.

## MW2939B · PROVED · Observable test
Fix a prefix and suffix of reference letters with specified outcomes and a central outcome. Form h from half differences of joint word probabilities with central references +1 versus −1 and +i versus −i. The analogous vector for central targets z,−z,iz,−iz equals

    b=(h₁ x+h₂ y, h₂ x−h₁ y),   z=x+iy.

The matrix has both singular values ‖h‖. Thus any nonzero contrast identifies both coordinates from population probabilities without knowing the memory or conditioning on successful outcomes.

## MW2939C · PROVED · Length
Span the columns reachable from σ by all reference words of length ≤j. The spaces start at dimension one and satisfy R_{j+1}=R_j+Σ T R_j. Equality once means invariance, hence stabilization by n−1. Likewise trace rows multiplied on the right stabilize by n−1. Central contrasts are rows times B or C times columns. If all vanish for prefix and suffix lengths at most n−1, they vanish on the stabilized spans by bilinearity. All target maps lie in the reference span at that outcome. Telescoping a product to replace each target now proves independence of every record from z. Adaptive controls follow path by path with settings fixed, multiplying by policy probabilities. Conversely B gives recovery if any contrast survives. Hence length 2d²−1 suffices for the population decision given a dimension bound.

## MW2939D · PROVED · Sharpness under complete positivity
Choose an orthonormal Hermitian basis beginning with I/√d. Let E have sole entry (0,0) equal to one, the depolarizing map. Let L be path adjacency from 0 to n−1 and F the last coordinate projector. Initialize at I/d. For an internal classical sign s=±1 report e=±1 via maps

    T_e(s)=[E+e τ(L+s F)]/2,    τ=1/(4n).

Extend complex linearly. The unnormalized Choi matrix of E is I/d. Reshuffling and orthonormal changes preserve Frobenius norm, so the perturbation has Choi operator norm at most τ√(2n−1)<1/d. Both maps are CP and sum to E. To implement at instrument level first measure the two-arm equatorial product and turn zero results into a fair sign, then use these maps without disclosing the internal sign. Averaging replaces s by κ Re(w) for a fixed aligned phase with κ>0 under a responsive preparation. These are compatible counts followed by abstract physical channels, without a device synthesis claim.

Word probabilities begin and end at coordinate zero since the trace and initial factors cancel. Any parameter-dependent term must reach n−1, take a marked F loop and return. At length 2n−1 exactly one such walk exists, giving coefficient κ(τ/2)^(2n−1) times the product of outcome signs on the middle real input. This includes d=1. Shorter adaptive sequences are blind despite access to the entire output. The unconditional memory update is depolarizing.

## MW2939E · PROVED · Calibration price
For alphabet size m repeat every length-j reference settings sequence M times for j=1 through 2n−1. Cost is M Σ j4^j preparations and M Σ 4^j initializations. All word frequencies have error ≤t except with probability ≤2Σ(4m)^j exp(−2Mt²) by Hoeffding and union bound. Select the largest empirical contrast norm H. For its context repeat the four central target variants M times each at additional cost 4Mj and 4M resets. Fresh frequencies have the same tolerance except with probability ≤8 exp(−2Mt²). On both good events H>√2t certifies nonzero response. Invert the empirical matrix in B and project onto the disk. Error is ≤√2t(1+R)/H since the matrix perturbation norm equals the contrast error. Otherwise report inconclusive. Reset latency and imperfections are excluded. Even d=2 costs 145636 reference slots at M=1 for this exhaustive scan. No finite uniform test separates zero from arbitrarily small contrast.

## MW2939F · PROVED · Adaptive resolution obstruction
In D take d=2 and τ=1/16. Telescope each path probability between two hypotheses by changed slot. Its difference map is a signed multiple of F with magnitude ≤τ. To either side expand maps into E/2 plus signed path terms, stopping at the nearest E on each side or a boundary. For l consecutive path terms from the changed slot to such a reset, the required endpoint element is zero for l<3, bounded by (τ/2)^3 at three by uniqueness, and by (2τ/2)^l thereafter by absolute row and column sums. Each nearest E factors the external expression into an earlier probability or later probability from I/d, with factor 1/2 for that reset outcome.

These bounds are uniform in the settings at every history. Sum absolute differences over paths: exterior probabilities sum to one by normalization first of suffixes and then prefixes, reset outcomes cancel their halves and summing binary path outcomes cancels the denominators. The central difference contributes at most 2τ before dividing by two for TV. Summing both run lengths and N possible slots yields

    TV ≤ N τ [τ³+(2τ)^4/(1−2τ)]².

This includes adaptive phase and task decisions by conditioning on policy randomness, with fixed horizon and no direct memory interrogation. Scheduled external resets only truncate runs.

## MW2939G · NUMERICAL · Budget
[Checks](checks/control.py) and [output](experiments/control.txt) count first marked returns through d=5 and enumerate binary paths through length seven for d=2. At seven slots TV per block is ≤τ^7 by the unique walk. Thus 100000 shots in independent seven-slot blocks give TV below .000054. Even without resets F gives below .00172. For disk antipodes average squared risk is at least R²(1−TV) by integrating against the common part of the two laws. Thus formal identification can coexist with negligible recovery. Next seek a conditioning criterion for short experimentally accessible contexts without exhaustive scanning.
