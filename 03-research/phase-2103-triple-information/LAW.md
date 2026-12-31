# Direct-count information after matched loader control
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SB2101B–F](../phase-2101-state-budget/LAW.md), [RL2102B–D](../phase-2102-rotated-loader/LAW.md). Reopen 2102-4 by reading all ports. The continuum filter reduction, polynomial ratio test and tetrahedral shrinkage were added after design. Independent priority open.

## TI2103A · PROVED · Statistical experiment
Keep the entire mixed incident plane of 2101 with Bloch vector s, known L=.99, balanced splitters, common independent detection power e in (0,1], the specified bath diagonals and conditional sign reversal h→h'. For each fresh copy choose an arbitrary loader direction n as in 2102. Measure the three unmixed output occupations. Only this record is available, without auxiliary measurements or terminal coherent rotations. Put x=n·s. A classical likelihood generator for this measurement is:
1. Set j=1 with probability (1+x)/2, else j=2. With probability 1−L replace j by 0.
2. Draw bath bits A,D in order 00,10,01,11 with probabilities (1,19,19,1)/40 independently of j.
3. For original filter h use R=1−D. For alternate h' use R=D. Given j,A,D the bits are independent with success probabilities
       e 1{j=1}/2,   e(A+1{j=2} R)/2,   eD/2.
Indeed the first port has vacuum bath input. Its diagonal measurement and trace over the unused port annihilate the source cross term between different first occupations. Given the remaining source diagonal, bath coherence between 10 and 01 changes the third occupation and cannot contribute to diagonal counts with a vacuum third source input. For definite occupations the splitter pairs are independent. A single retained output from two occupied fermion inputs is certainly occupied before loss, giving the displayed additive mean even at double occupancy. Sign noise does not change occupations. Thus neither unknown g nor b enters. The likelihood is not an equivalence for arbitrary output measurements.

## TI2103B · PROVED · Central information and the filter optimum
For bit string y let P₊,P₋ be its probabilities at x=±1, q=(P₊+P₋)/2 and t=(P₊−P₋)/(2q), omitting null strings. Then P(y|x)=q_y(1+x t_y) and the Fisher matrix is J(x)nnᵀ with
    J(x)=Σ q_y t_y²/(1+x t_y),    J=J(0).
At the center the score of a coarsened record is the conditional expectation of t. Hence information loss is the mean conditional variance. In particular keeping only bits 1,2 gives the same likelihood for both filters: averaging the middle probability over A,D uses only E A=E R=1/2. Bit 3 alone is independent of s. Only its joint distribution with the others distinguishes these filters.
More generally select any one normalized envelope α on the second signal lead before mixing, keeping its bath input fixed and the same known capture power for the selected mode. In A replace R by |⟨α,h⟩|² for D=0 and |⟨α,h'⟩|² for D=1. The two coefficients sum to at most one by orthogonality. Because a binary probability is affine in R, this whole experiment is a parameter-independent mixture of the two endpoints and a third setting discarding the second signal entirely. The latter has just first-bit information since the other two bits are then independent of the first and of s. Revealing the mixture label cannot decrease Fisher information by the score identity. Thus the larger endpoint J optimizes over all such filters, including arbitrary adaptive choices at the center. Both endpoints are implementable at the same pulse bounds of 2101. This does not optimize the bath input shape or a detector with extra modes.

## TI2103C · PROVED · Adaptive minimax constant
Write J* for the maximum allowed endpoint information at zero, or the single setting's information when fixed. On |s|≤R<1 the trace per shot is bounded by M(R), the maximum of J(R),J(−R) over allowed endpoints and the discard setting if available. This follows from B and convexity of each reciprocal term. The first-bit contribution is bounded by either full endpoint at the same x. With the radial prior of RL2102D the adaptive worst squared trace risk is therefore at least
    9/(N M(R)+42/R²).
Indeed the score increments have zero conditional mean, and integrating the joint parameter and data score against vector error gives three by integration by parts. This bound allows biased estimators. Taking R=N^(−1/4) gives liminf N times minimax squared error ≥9/J*. At the center any locally unbiased vector estimator (mean zero and derivative identity there) has squared risk ≥9/(NJ*) already at finite N: differentiation of the mean gives inner product three with the transcript score, whose expected squared norm is at most NJ*. These score calculations apply to randomized settings by conditioning on the independent random seeds.

## TI2103D · PROVED · Four directions at finite N
Use the better endpoint and repeat equally the four vectors (±1,±1,±1)/√3 with sign product +1. For N divisible by four their sum is zero and Σ n_i n_iᵀ=N I/3. Use the raw vector
    Z=3 Σ_i n_i t(Y_i)/(NJ*).
Since E t=xJ* and E t²=J*+xΣ q t³, the estimator is unbiased and
    E |Z−s|²=9/(NJ*)−3|s|²/N.
The linear second moment terms sum to zero, and Σ x_i²=N|s|²/3. Thus raw vector estimation attains the locally unbiased bound at the center. Raw vectors can fall outside the ball. For physical output shrink by a=1/(1+√(3/N)) then project onto the unit ball. The squared bias (1−a)²|s|² cancels the negative variance term before projection. Projection cannot increase loss, giving uniform RMS ≤3a/√(NJ*). Dropping at most three samples establishes the matching asymptotic upper bound for every N. No finite minimax equality is inferred for biased physical estimators.

## TI2103E · PROVED · Uniform size of the effect
For the fixed diagonals, L and splitter of A and every 0<e≤1, the exact central information ratio satisfies
    1 < J_alternate / J_original < 1.0251.
At e=.6 it exceeds 1.02504. Thus the asymptotic RMS reduction attributable to switching filters is less than 1.24 percent. The original .25 ambiguity of 2101 cannot support a large advantage under these matched controls.
Here is the finite algebra certificate. Each string's q and q t is a polynomial of degree ≤3 in e by A. All q are positive for e>0: with j=1 and bath 11 every conditional bit has probability e/2. Multiply J_alternate−c J_original by the product of all sixteen q. Each resulting term has degree ≤51 (a squared numerator and fifteen probabilities). Substitute e=z/(1+z) and multiply by (1+z)^51. The polynomial is exactly determined by evaluations at integers 1 through 52. The [rational replay](checks/control.py) reconstructs it by the Newton forward basis binom(z−1,i), whose successive forward differences lower i by one. For c=1 the coefficients are nonnegative with positive leading term. For c=10251/10000 negate the polynomial and split the positive half-line recursively using z=1+u and z=u/(1+u), clearing (1+u)^51 in the second case. The second transform reverses the coefficient list, shifts by one and reverses back. All three terminal lists are nonnegative with strictly positive leading coefficient, also covering the joins by the leading terms of the left pieces. The unsplit leading term tests e=1. This proves strict signs without interpolating floating-point data. A first proposed upper ratio 1.025 failed the sign test and the explicit .6 evaluation refutes it.

## TI2103F · NUMERICAL · Matched budget
The entries are central Fisher trace rounded down to nine decimals and lower/upper RMS bounds rounded out for N=100000 with R=.2 and the physical estimator of D. Each row permits arbitrary adaptive loading in the lower bound. The one- and two-bit rows retain the first and first two outputs respectively.

| e | record | J | RMS lower | RMS upper |
|---|---|---:|---:|---:|
| .4 | one | .109877913 | .024922 | .028464 |
| .4 | two | .126334359 | .023748 | .026546 |
| .4 | original triple | .126763041 | .023718 | .026501 |
| .4 | alternate triple | .129515006 | .023574 | .026218 |
| .9 | one | .286587327 | .016051 | .017625 |
| .9 | two | .321500302 | .015424 | .016641 |
| .9 | original triple | .328675635 | .015293 | .016458 |
| .9 | alternate triple | .334203352 | .015234 | .016321 |

The finite intervals overlap. There is no certified strict finite minimax ordering from this table. The optimal central Fisher trace and asymptotic constant are ordered by E.

## TI2103G · NO-GO · Scope
Randomizing the signal filter or adapting the loader cannot raise the asymptotic direct-count improvement past E, since B bounds the central trace and C uses a shrinking neighborhood. At fixed capture power this excludes an order-unity gain from this filter change alone. It leaves open coherent rotations before output counting, changes to the input bath, and a simultaneous read of additional modes. It is not a universal causal or thermodynamic ceiling.

## TI2103H · NUMERICAL · Replay
[Control](checks/control.py), [output](experiments/control.txt). First twelve rows give efficiency, endpoint (0 original, 1 alternate), number of bits, J in billionths, lower, raw upper and shrunk upper in millionths. The leaf counts certify E. Last six lines give efficiency and ratio in millionths rounded down. No empirical inputs. Priority open.
