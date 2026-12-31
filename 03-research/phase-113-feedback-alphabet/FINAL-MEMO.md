# CLOSED · A sharp price for classical bath messages

## Record check

[Design](DESIGN.md), [sources](bibliography/), [RAR2–3](../phase-112-restricted-recovery/FINAL-MEMO.md), [CPS1](../phase-110-causal-phase-swap/FINAL-MEMO.md). Keep the full logical qubit, controlled interaction and normal accessible algebra N. The bath sends one classical message from m possibilities before the signal decoder acts. No coherent transfer, signal-to-bath communication or extra shared entanglement is available.

## FBA1 · PROVED · Exact variational law

For positive integer m define

    C_m = max sum_j |d(E_j)|,   E_j in N positive, sum E_j=I, j=1,...,m.

The maximum exists by ultraweak compactness of the finite effect tuple and normality. The minimum worst trace distance to the input including arbitrary untouched reference is (1−C_m)/2. Indeed the antipodal X inputs differ in each label block only in off-diagonals d(E_j) and its conjugate. The trace distance of the classical-quantum pair is therefore the sum displayed, bounding any conditional decoding by contraction as in RAR2. Conversely undo each phase and average. The populations sum to their initial values and the cross entry retains the real factor C_m. The dephasing-channel argument in RAR2 proves the claim. Randomizing protocols independently cannot improve the lower bound since tagged antipodal distances average.

One message gives |d(I)|. For two, an equivalent computable law is

    C_2 = max_φ sqrt( Re[e^(iφ) d(I)]² + ||Im(e^(iφ)d)||² ).

Here Im is the Hermitian functional (f−f*)/(2i) with f*(A)=conjugate(f(A*)). Indeed maximize the real pairing with the phased effect sum. Two phases can be written exp(iφ±it), so that the operator is exp(iφ)(cos t I + i sin t H) for any Hermitian contraction H=2E−I. Optimizing over H gives the norm of the Hermitian functional with either sign by its Jordan decomposition. Optimizing t gives the Euclidean length. A spectral sign H attains it, so two messages never require a nonprojective bath measurement in this unrestricted algebra.

## FBA2 · PROVED · Universal sharp fraction

For C=||d||,

    [sin(π/m)/(π/m)] C ≤ C_m ≤ C.

The upper bound follows by phase alignment and compression as in BCD2. For the lower bound choose a maximizing contraction K for d and dilate it to a two-by-two unitary as in BCD2. On its spectral circle round to the nearest of m equally spaced phases, with a common offset uniform over one cell. At any spectral point the rounding angle is uniform on [−π/m,π/m] up to null ties. The average rounded phase equals the original phase times the displayed sinc factor by elementary integration. Compress the m spectral bin projections into N. Their phased sum has offset-average equal to the same fraction times K, by integrating bounded functions against the scalar spectral measures of matrix elements. Normality permits the same averaging for d. Some fixed offset attains at least this real pairing. No random seed is required in operation.

For sharpness take the commutative circle algebra with uniform probability and U multiplication by exp(iθ). Then C=1. For given decoder phases the best stochastic assignment picks at each θ the phase of largest real pairing, since the effects form pointwise probabilities. In cyclic order let the successive gaps be a_j with sum 2π, allowing zero gaps. Integrating over each gap split at its midpoint gives total score sum sin(a_j/2)/π. Concavity on [0,π] maximizes it at equal gaps. Thus the bound holds with equality for an actual continuous bath. The worst relative loss of recoverable coherence is π²/(6m²) to leading order, with absolute remainder at most π⁴/(120m⁴) by Taylor's theorem. For a single bit the fraction is 2/π. This fraction is neither a Fisher ratio nor a bound for a prescribed physical counter.

## FBA3 · PROVED · Exact recovery at finite alphabet

Suppose U belongs to N and the initial state is faithful there. Then perfect recovery using m messages is equivalent to U having at most m spectral points. Sufficiency follows by measuring spectral projections. For necessity take maximizing effects and phases z_j, so K=sum z_j E_j is a contraction with ω(KU)=1. Then ω((KU−I)*(KU−I))≤0 by contractivity, so faithfulness implies K=U*. The isometry W with components sqrt(E_j) compresses the diagonal unitary Z with entries z_j to K. Since K is unitary, (I−WW*)ZW has zero squared norm on every vector. Thus ZW=WK and the polynomial annihilating Z annihilates K, as claimed.

Faithfulness matters. A pure eigenstate needs no message even if the other spectral values form a continuum. The CPS1 pulse has eigenvalues ±1 so its single bit is sufficient even without faithfulness. In contrast the DSE1 aperture algebra with faithful local state [DSE2](../phase-095-resolved-sea/FINAL-MEMO.md) has infinitely many spectral values for the phase gate. Indeed the infinite positive summable eigenvalue sequence of B contains infinitely many distinct values. In the ordinary Fock representation the one-particle restriction of the norm product G has these different phases as eigenvalues. The CAR representation of the local algebra is faithful by the finite matrix argument of DSE2, so the spectrum cannot collapse. Thus even arbitrary finite-outcome collective bath POVMs fall strictly short there, strengthening fixed-counter strictness.

## Limits and next dependency

Message count does not charge the construction of the bath POVM. Spectral bin projections may require a collective occupation measurement. A fair electronic comparison must constrain control cost and accessible modes simultaneously, and establish the response floors of WGC2 under that cost. Priority on the sharp fraction and channel formulation remains open.
