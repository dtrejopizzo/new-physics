# CLOSED · Repulsive parallel lanes and loss under restriction

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Retain [CR1338](../phase-1338-correlated-reference/FINAL-MEMO.md) units, one electron per orthogonal lane, canonical domains and parameter box. Resource comparison concerns access downstream of a fixed interaction. Numerical design constants selected after deriving bounds.

## RL1339A · PROVED · Independent inputs and a solvable comparison

On the two-lane sector prepare independent centered orbital Gaussians with covariance matrices S=3I+2cJ and T=(2v−3)I where J exchanges position and momentum, |c|≤1 and 13≤v≤14. These are displaced vacuum mixtures since both minimum eigenvalues exceed 1/2. No shared random seed is supplied. For time π/2 use the static dimensionless Hamiltonian

H_L = Σ_j (P_j²+4X_j²)/2 + (3/2)L² ((1+Δ²/L²)^(−1/2)−1),   Δ=X₁−X₂.

This is parallel-line Coulomb repulsion with coefficient 3L³/2 at transverse distance L, up to a global energy shift. It is self-adjoint on the product trap domain (Hermite coefficients square summable with energy weight) since the perturbation is bounded real for each finite L. There is no tunneling. Force points away from longitudinal coincidence. Independent preparation and readout at the endpoints are assumed.

Replace the interaction by −3Δ²/4 to define H₀ here denoting the harmonic comparison. In normalized sum and difference coordinates the frequencies are 2 and 1, respectively. Use the corresponding product Hermite energy domain. By oscillator evolution as in [UF1336C](../phase-1336-universal-flight/FINAL-MEMO.md) the sum pair maps by −I and the difference by R with rows (0,1),(−1,0). The resulting map on the two canonical pairs has block rows (A,B),(B,A) with A=(−I+R)/2, B=(−I−R)/2. Both √2 A and √2 B are proper rotations. The map is orthogonal symplectic at readout even though the intermediate evolution need not preserve bare oscillator number.

Each output separately has covariance (S+T)/2=vI+cJ after undoing its known signal rotation. This follows by transforming the product Gaussian characteristic function. Thus either reduced output is exactly the CR1338 family up to a fixed unitary. The two outputs are dependent since rotating each back gives a common signal contribution and opposite rotated spectator contributions with unequal variances. This comparison differs from CR1338 where only one lane carried c.

## RL1339B · PROVED · Calibrated harmonic gap

Apply [CF1337A](../phase-1337-correlation-frontier/FINAL-MEMO.md) balanced meters independently, with independent centered Gaussian electronics noise of stationary covariance between zero and I/2 in matrix order per lane. Multiply the two output records by A transpose and B transpose respectively and sum. Orthogonality cancels the spectator. The decoded Gaussian has covariance S+I/2+E, where E is the sum of the transformed electronics covariances and lies between zero and I/2. Vacuum-pair blanks through the same apparatus give I+E. This construction assumes the known harmonic coefficients for decoding even when the actual evolution below differs.

Subtract blank mean coordinate product from sample mean coordinate product, halve and clip to the unit symmetric interval. Before clipping the estimate is unbiased. For equal or unequal marginal variances a,b and covariance z, the Gaussian product variance is ab+z² by differentiating the normal moment generating function. Signal diagonal entries are at most 4 and |z|≤2.5, blank entries at most 1.5 and |z|≤0.5. On 75000 signal and 25000 blank pairs, squared risk is bounded above by

(22.25/75000 + 2.5/25000)/4 = 119/1200000 < 0.01².

The restricted oracle gets one designated outgoing lane per independent preparation, even granting 200000 signal preparations for 200000 observed electrons and disclosing v=14. Either fixed lane suffices for the same bound. Any collective POVM has worst squared risk at least 602111/632421110 > 0.03² by CR1338B with doubled sample size. The oracle consumes more source pairs than the joint protocol. It cannot inspect the discarded lane to select an output. No bound against simultaneous local measurements of both lanes is intended.

## RL1339C · PROVED · Transfer to finite Coulomb interaction

Taylor's integral remainder on the positive axis bounds the multiplication difference by

0 ≤ H_L−H₀ ≤ 9Δ⁴/(16L²).

Under harmonic evolution at any intermediate time Δ equals the difference of the two input quadratures with common unit direction (cos t,sin t). Its centered normal variance is at most 5+25=30, also covering blanks. Thus its eighth moment is at most 105 times 30⁴ by normal moment recursion. For a purification of either input the norm difference of the evolved vectors is at most

(π/2) (9/16) √105 · 30² / L² < 9000/L².

Indeed integrate the derivative of exp(−i(T−t)H_L)exp(−itH₀) with T=π/2 here. The identity holds on Schwartz vectors preserved by the harmonic evolution. Apply it in the direct integral purification of displaced vacuum packets and use the stated moment bound for norm integrability. This avoids an operator-norm approximation on high energies.

For n independent preparations align each purification phase to give nonnegative overlap. One minus the product of overlaps is at most the sum of individual deficits. Thus vector distance is at most √n times the single bound. For any common measurement and clipped estimator, root mean squared error is the vector norm after applying the square root of the integrated squared-loss effect, of norm at most two. Root risk changes by at most 18000√n/L². This holds uniformly including collective strategies chosen for the actual L, since each can also be applied to the comparison experiment. Clipping only helps for the restricted lower bound.

Set L=50000. Joint worst squared risk is at most (0.01+317·18000/L²)². Restricted minimax squared risk is at least (0.03−448·18000/L²)², more than four times the joint upper bound. The [rational check](checks/local.py) verifies the constants. No assumption that Coulomb outputs remain Gaussian enters the transfer.

## RL1339D · NO-GO · Creation of information about the input

For fixed v, pull any output POVM back through the unitary and average over the independent spectator as in CR1338D. This reproduces its law on the original signal for every c. Moreover measuring the input dilation observable D and averaging D/2 gives worst risk at most (9+4+1/4)/(4n) by CR1338A. The gap measures information lost on discarding an output. It does not establish enhancement over unrestricted pre-interaction access or require nonclassical correlations.

## OPEN

The required dimensionless Coulomb coefficient at the exhibited point is 187500000000000. The estimate scales coupling with separation and does not certify a realistic material, fixed-coupling limit, finite aperture, switch protocol or chiral Fermi sea. No classical simulation exclusion follows. Next bound the gap at fixed interaction strength with realistic preparation and readout costs, or find a physical obstruction. All four gates remain open.
