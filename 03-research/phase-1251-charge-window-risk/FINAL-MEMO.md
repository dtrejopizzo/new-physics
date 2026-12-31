# CLOSED · Exact charge-window optimization for a future probe block

## Record check

[Design](DESIGN.md), [screen](bibliography/), [last flag](../phase-1250-last-probe-span/FINAL-MEMO.md), [shared norm](../phase-1241-shared-reference-risk/FINAL-MEMO.md). Same ideal phase family and independent flags. The prefix has n survivors and a fixed pure reference with positive amplitudes r_l on l=0,…,d−1. At one specified cut impose a register with integer weights 0,…,D−1, unrestricted neutral degeneracies and arbitrary classical records. Before and after the cut allow unrestricted covariant processing, invariant measurements, sharp weight supplies and no additional phase standard. The future survivor count m is unknown at compression and independent of the phase. This is a bottleneck at one instant, not a bound on peak working dimension over all launches.

## CW1251A · PROVED · Finite concave optimization

Let P_k(j)=binom(k,j)/2^k on its support and zero otherwise. Use the symmetric signal basis and label reference weights by l. Choose nonnegative arrays x_{s,j,l} summing to one over integer s for each prefix pair, with x zero unless 0≤j+l−s<D. Only 1−D≤s≤n+d−1 can occur. Define

    B_{s,J,l}(m) = Σ_h P_n(J−h) P_m(h) x_{s,J−h,l},

omitting invalid terms. Then the optimal minimax chord risk conditional on n equals two minus twice the maximum of

    E_m Σ_s Σ_{J=0}^{n+m−1} Σ_{l=1}^{d−1}
        r_l r_{l−1} √(B_{s,J,l}(m) B_{s,J+1,l−1}(m)).

The geometric mean is concave by Cauchy-Schwarz, so this is a concave maximization on a finite polytope. For a finite launch horizon the maximum exists. One may replace every root by a nonnegative variable with square at most the product, a rotated second-order cone constraint.

For the upper bound take the homogeneous Kraus decomposition of LS1250A, grouping by weight shift −s. Let x be the squared input column norms summed in each group. Given total signal weight J and fixed reference l, the suffix states at different h are orthogonal, so applying a prefix Kraus operator to the unnormalized signal component gives squared norm B with that operator's own profile. The uniform first harmonic selects adjacent J, and total invariance requires reference labels l,l−1. Bound the absolute matrix element of the final contraction by the product of the two norms and sum over operators in each group by Cauchy-Schwarz. This gives the displayed uniform upper bound on cosine reward even if the receiver has less information than the Kraus label.

For attainment use one operator per s sending each prefix pair to an orthogonal label at output weight j+l−s with amplitude √x, retaining s. Completeness follows from the column sums. Weight shifts require only charge eigenstates and an environment recording the shift. The promised symmetric input restriction can be extended by a separate covariant failure map on its invariant complement. At fixed s,m, the resulting nonzero vectors indexed by J,l are mutually orthogonal because the prefix pair and suffix weight together determine both indices. Each has weight J+l−s. Normalize them and use a partial shift from (J+1,l−1) to (J,l) at every present edge. Each vector has at most one predecessor and successor, so this is an invariant contraction. The [moment dilation](../phase-1241-shared-reference-risk/FINAL-MEMO.md) realizes it, with mean cosine independent of phase. This proves minimax equality, including zero columns and erased suffixes. The construction needs at most d internal labels per occupied weight for a given s, since j is then fixed by l. Neither a source component label nor future flags are supplied in advance.

## CW1251B · PROVED · Interpolation by a flat window

Set x=1/D everywhere allowed. Given J the suffix weight H has hypergeometric law P_n(J−h)P_m(h)/P_{n+m}(J). For fixed total Q=J+l the classical record Q−s has the law of H+U with U independent uniform on 0,…,D−1. Each full-information edge reward is multiplied by the affinity Σ_z √(p_z q_z) of these laws for adjacent J. The ideal contribution summed over edges is the shared reward C_{n+m}. With D=1 these affinities compare H itself. Summing over h first gives exactly C_n since the summands factor as P_m(h) times the adjacent prefix products.

For m<D the output values m,…,D−1 have probability 1/D each regardless of H. After removing this common part, the rest is a stochastic image of H with total mass m/D independent of H. Affinity cannot decrease under a stochastic map by Cauchy-Schwarz in each output bin. For m≥D the whole convolution is such a map. Thus with R_k=2−2C_k the achieved risk obeys

    R_window(n,m) ≤ R_{n+m} + min(1,m/D) (R_n−R_{n+m}).

For m=1 the two residual positions reveal H exactly, so equality holds for the flat construction. For m=0 it is immediate. With one further launch of arbitrary survival probability, averaging therefore gives exactly (1−1/D) times the next-launch ideal risk plus 1/D times the prefix ideal risk. This does not assert flat-window optimality for D>1.

## CW1251C · PROVED · Two consecutive weights are necessary and sufficient at the boundary

Choose the cut after 99948 of 100000 launches at 80% survival with the 1391-level sine reference. For D=1 the remaining probes cannot improve risk by LS1250B. Its [certified enclosure](../phase-1250-last-probe-span/experiments/span.txt) puts risk above 0.0000176. For D=2 use only the next launch and ignore the final 51. The flat-window identity averages the ideal 99948 and 99949 risks, giving an upper bound 0.00001759995739. The [check](checks/window.py) uses the earlier outward bounds and verifies finite convolution identities in the [receipt](experiments/window.txt). Neither survival nor a particular suffix outcome is postselected.

The two weights may each carry up to 1391 neutral basis labels, with an additional classical shift record. This is not a two-dimensional memory claim. It is a noiseless separation for the same threshold where a purely neutral record fails. The earlier exact-equality obstruction is consistent with the small strictly positive risk allowance here.

## OPEN

How many neutral dimensions are required to retain the advantage at D=2? Investigate the compatibility of the two suffix measurements after compressing the internal labels. Price repeated cuts, decoherence and controller noise before claiming a device result. Priority remains open.
