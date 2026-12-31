# Rank efficiency, a single budget test and finite shared readout

## Record check
[Design](DESIGN.md), [screen](bibliography/). This is a consequence of [BM](COMPLEMENT.md) and a change of resource question, leaving its local spectral trial untouched. Compare [SD1819A](../phase-1819-shared-disk/FINAL-MEMO.md), [SR1824C](../phase-1824-shared-rigidity/FINAL-MEMO.md) and [CC1718B](../phase-1718-collective-balance/FINAL-MEMO.md). The reflected score construction was selected after inspecting the general pointer remainder. [Arithmetic](checks/rate_transfer.py), [output](experiments/rate_transfer.txt). Priority OPEN.

## AP1827BN · PROVED · One budget decides all mode efficiencies
Keep the disk origin, common η=4/5, passive pooling with empty extensions and unrestricted final readout. For a finite N-copy bank of retained rank k≤4N define mass M as the output SLD Fisher trace divided by 2η², so J=M/N. Put c=5/18. Define C as the supremum of M/k over nonzero budgets and V(r) as the supremum of M/N over finite banks with k≤rN for real 0≤r≤4. Then

    c ≤ C ≤ 3/10,    C = lim_{r↓0} V(r)/r,
    C=c  iff  V(2)=5/9  iff  V(r)=cr for every 0≤r≤3.

In fact equality at any one interior rate 0<r<3 suffices.

Mass adds on independent products: the SLDs add on separate factors and have zero mean. Even output states and gauge-invariant scores allow the ordinary ordered Fock tensor representation. An empty bank gives (k,M)=(0,0) per copy and the balanced triple gives (3,5/6) by SD1819A. The latter and BM give the displayed bounds. Products and integer rounding give V(r)≥cr up to rate three. For any fixed positive-rank bank, repeat it many times and pad with unused copies to rate r≤k/N, rounding the required total count upwards. This gives V(r)/r≥M/k in the limit of repetitions. The opposite upper bound C holds at every positive rate, proving the slope identity.

For a strict witness M>ck, take two identical banks. Add 2p balanced triples and d wholly ignored copies, with p=max(0,2N−k) and d=max(0,k−2N). The resulting counts and mass satisfy

    N'=2(N+p)+d ≤ 6N,    k'=2(k+3p)=2N',
    M'−5N'/9=2(M−ck)>0.

Thus the half-budget question detects any improvement in efficiency, even at high rates. The converse is immediate. To hit another interior rate mix the witness with triples if its rate is below target and with empty copies if above. A positive witness fraction survives. Rational proportions approaching the exact mixture from the feasible side suffice. This proves the equivalences including irrational rates. The equality does not assert that C=V(2)/2 when a strict advantage exists.

## AP1827BO · PROVED · Finite operational conversion
For any finite bank as above, write X,Y for its output SLDs along the two disk axes. There exists a shared classical experiment on 2m repetitions of the bank at the same retained rate whose minimum Fisher eigenvalue normalized by 2mNη² is at least

    J − N/(η²√(2m)) − ε

for every ε>0. The bound is local and includes all outcomes. It uses an ideal joint decoder.

### Reflection and disturbance
The input derivatives obey −Nρ≤∂ρ≤Nρ by the one-copy Pauli order and product rule. Positive channels preserve this. On output support the inverse SLD map is positive by the integral in [AP1827J](COUPLED-BLOCKS.md), so both score norms are at most N. Extend by zero on the common kernel. Apply the same bank on m ordinary and m reflected inputs. Swapping the two entire branch pairs before mixing implements (x,y)↦(x,−y) as in SR1824C, here **without** conjugating the optics. At the origin every output has the same center σ. The total scores are A=Σ X_i and B=Σ ε_i Y_i with m signs of each kind.

Use one Gaussian pointer of position variance s, momentum variance 1/(4s), with the domains and coupling convention of CC1718B. Couple by exp(−iA⊗P), then read the pointer position and the spectral measurement of B on the output. These final observables commute. Pulled back, the first report is Q+A, giving squared score approximation error s. At fixed momentum p the second differs from B by

    Σ ε_i Δ_i(p),    Δ(p)=exp(ipX)Y exp(−ipX)−Y.

Its mean cancels for every p, since the same Δ occurs on every copy of the bank. Its squared state norm is exactly 2m Var_σ Δ(p) by product independence. Integration of the commutator gives ||Δ(p)||≤2N²|p|, hence the second squared error is at most 2mN⁴/s. Cancellation here uses the full response rather than just its first derivative. It requires neither a spectral gap nor a bound on the smallest positive output probability.

By the finite-bin projection argument of CC1718B both errors bound the respective Fisher deficits up to arbitrarily small common binning slack. The resulting real Fisher matrix can be isotropized with a recorded random quarter turn before encoding, preserving trace and resources. Thus the normalized minimum eigenvalue loses at most

    [s/(2m)+N⁴/s]/(2Nη²)

plus slack. Choose s=N²√(2m). A strict half-budget gap Δ=J−5/9>0 therefore gives a finite shared-record witness whenever 2m>(N/(η²Δ))², with sufficiently fine bins. Apply this after BN with N',J' for general-rank witnesses.

### Estimation meaning
At any positive rate the supremum of the normalized minimum classical Fisher eigenvalue is V(r) by this conversion and the directional quantum converse. The infimum of total input count times trace covariance for two-component locally unbiased estimates at the origin is exactly 2/(η²V(r)). Indeed the classical score covariance inequality and the harmonic-arithmetic mean inequality give the lower bound from the trace limit. For the reverse use the inverse Fisher matrix times the finite record score evaluated at the known operating point. It has zero mean there, identity derivative of its expectation and covariance equal to inverse Fisher. Positive rates allow nonsingular designs. This pointwise statement does not provide a global unbiased estimator or nuisance calibration. At half budget the independent value 45/8 can be beaten in this sense iff C>5/18.

## AP1827BP · PROVED · What the half-budget test leaves out
For 3≤r≤4 the independent frontier is (r+2)/6 by SD1819A and time sharing. To decide the entire independent frontier it suffices to test V(2) and V(7/2) against their independent values. Indeed if a bank at rate in [3,4] beats the second line, mixing with the rate-three triple or the full rate-four bank on that same line transports a strict excess to 7/2. The low-rate part follows from BN. The half-budget padding argument alone need not preserve excess above the second line, which lies strictly below cr for r>3.

No strict witness has been found. The replay's hypothetical margins illustrate the sufficient input count only. No claim of attainable margins, finite electronics, or closure within 100000 shots follows. Next return to the rank-two blocks where the complementary correction vanishes, using BN to test candidate gains without imposing a fixed global rate.
