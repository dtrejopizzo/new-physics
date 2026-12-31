# A transfer concentration alternative for infinite series
## Record check
[Design](DESIGN.md), [screen](bibliography/), [compact support calculus](TRANSFERS.md). Reopen 1864-20 by summing comparison errors for individual products, not by requiring a finite global cover. Use arbitrary faithful normal stars and the fixed budgets of MD1863A. Frequencies below are modular. No physical bandwidth interpretation is assumed.

## ME1864U · PROVED · Two multiplier estimates
Keep the symbols U,J and the state μ=ν∘J of R–S. For any observable b with compact transfer support in either closed half-line,

    ||U(b)|| ≤ 8 ||b||.

On the positive half-line write U=2−V and extend V(λ)=2/(1+exp λ) by multiplying by a smooth cutoff zero below −2 and one above −1, with derivative bounded by 2. The squared L² norm of the extension is at most 8+2 and that of its derivative at most 2·(4+1/2)²+2, using exponential decay above zero. The inverse L¹ kernel norm is at most √((10+42.5)/2)<6 by the Schwarz estimate of R. Localizing the smooth symbol on b gives the claim. Reflection handles the negative half-line. For support inside [−1,1] use R with two bins.

For compact support in [−2^k,2^k] with integer k≥0 we also have

    ||U(b)|| ≤ 20(k+1) ||b||.

Here is a direct bound. Use a smooth cutoff equal to one near [−1,1], supported in [−3,3], between zero and one, with derivative at most two in absolute value. The inverse kernel of λ times this cutoff has L¹ norm at most √(6(9+49)/2)<14. Scaling gives ||α_s(b)−b||≤14·2^k |s| ||b|| by differentiating the localized orbit. The principal value formula of [D](FILTER.md) hence costs, including the identity,

    1 + ∫₀^∞ min(2,28·2^k s)/sinh(πs) ds
    ≤ 1+28/π+(2/π)k log 2+6 exp(−π)/π < 20(k+1).

Split at 2^(−k) and 1. The paired integral is norm convergent. The formula on compact spectra follows by inserting a reproducing smooth cutoff before integration, whose translated differences have integrable paired kernel norms.

## ME1864V · PROVED · A product-sensitive certificate
Take any finite or countable norm decomposition S=Σ b_i with B=Σ a_i finite, a_i=||b_i||. Each piece has compact transfer support in one closed half-line or in [−1,1]. The pieces need not be Hermitian. B≥1. For a pair i,j consider the sum of their two support sets. Call it one-sided if contained in either closed half-line. Otherwise let k_ij be the least nonnegative integer such that its absolute values are at most 2^k_ij. Set e=√(12/5−C). Then

    5/7 ≤ 13600 e B²
          + 24 Σ_{not one-sided} a_i a_j min(9/2,1360 e (k_ij+1)).       (1)

For e>1/100 this is immediate. Otherwise put X=Σ U(b_i), so ||X||≤8B. No imaginary shift of an arbitrary norm limit is presumed. Apply MD1863A first to partial sums of the lifted pieces. Their shifts are J of the partial sums. Taking limits gives |G(X)|≤1+544e B. For the square argument use Hermitian partial sums R_n obtained by taking the real parts of the ordinary partial sums. Their lifts converge to X because U(b*)=2b*−U(b)* and Re X=S by the same identity on the sums (see the justification below). For such compact sums the square identity in S gives Re μ(U(R_n)²)=ν(J(R_n)²)≥0. It passes to the limit. Thus X=S+Z with Z skew-adjoint and μ(Z*Z)≤1.

To justify the adjoint assertion without presuming global boundedness of U, let x_n be any compact-spectrum sequence with x_n→0 and U(x_n)→y in norm. Average by any smooth compact frequency cutoff. On its support the localized U is bounded, so that average of y vanishes by commutation of the multipliers. The limit y has a norm continuous orbit since it is a norm limit of such elements. Smooth compact frequency cutoffs tending to the identity by dilation therefore give y=0. Apply this closability test to the difference of the ordinary partial sums and their adjoints. Its lifted limit is X−(2S−X*), proving the assertion.

The functional H−μ has norm at most 9/2 since ||H||≤W(1)=7/2. On any compact-spectrum test y the cost is also bounded by 68e times the larger of ||U(y)||, ||U(y*)|| and ||y||. Indeed average the H residual on U(y) with the conjugate residual on U(y*), using U(y)+U(y*)*=2y. The product support rule of R and the bounds of U above apply to both orientations. For one-sided products this gives 544e times their norm, and for the others use the minimum in (1). Replacing H by μ in −[15H(XS)+6H(SX)]/7 gives modulus at least 12/7 by the skew estimate in S. Each pair costs at most 24 a_i a_j times its comparison factor, since ||U(b_i)||≤8a_i. Summing and using 544e B+24·544e B²≤13600e B² proves (1). All series with capped factors converge absolutely.

## ME1864W · PROVED · Large opposite transfers must interact
Suppose e B²≤10^(−6). The case e=0 is excluded by MD1863B. Put R₀=1/(10⁶ e B²). In (1) all pairs with k_ij+1≤R₀ cost at most 24·1360/10⁶ in total. Hence the ordered pairs that are not one-sided and satisfy k_ij+1>R₀ have total weight Σ a_i a_j greater than 1/200, since

    13600/10⁶ + 24·1360/10⁶ + 24·(9/2)/200 < 5/7.

For R₀≥3 these pairs have a support sum containing both signs and some absolute frequency exceeding 2^(R₀−2). Thus arbitrarily many narrow, widely separated lines do not suffice if their summed norm stays bounded and all pair sums crossing zero have uniformly bounded width. This is a necessary support condition. It does not assert that the product actually has the entire support sum.

In particular group the series in dyadic shells, using b₀ in [−1,1] and at most two pieces for each integer j≥1, one for each sign with 2^(j−1)≤|λ|≤2^j. Put c_j equal to the sum of the norms in shell j, including c₀=||b₀||. Non-one-sided pairs occur only for shell indices differing by at most one, and k_ij is at most the larger shell index plus one. Thus when R₀≥4,

    sup_{j>R₀−2} c_j ≥ 1/(1200 B).

Indeed the weight of these pairs is bounded by twice the sum over the larger eligible shell of its mass times the sum of neighboring masses, at most 6B times that supremum. This proves a uniform gap for any family admitting these expansions with uniformly bounded B and uniformly vanishing shell amplitudes at high indices. Uniform summability of the tails is not required. A related explicit estimate follows by replacing the cap in (1) by its linear argument. For finite D=Σ (j+1)c_j²,

    5/7 ≤ e (13600 B² + 24·1360·9 D).

For neighboring indices j,l, max(j,l)+2≤3√((j+1)(l+1)). Sum the products by twice-product Schwarz over at most three neighbors per index. Hence this bound applies to infinite tails, for example c_j≤K/(j+1)^(1+β) with fixed K and β>0.

## ME1864X · PROVED · Spectators and limits
The infimum of the right side of (1) over admissible decompositions is unchanged on tensoring with a faithful independent spectator. Lifting preserves supports and norms. Conversely the state slice of any decomposition is norm contractive and cannot enlarge any transfer support by intertwining. Each factor on the right can only decrease, with zero pieces discarded. The same reasoning applies to the existence of a common dyadic envelope on a family. Nothing here gives absolute summability for an arbitrary classifier. Moreover a single large moving shell can satisfy the necessary concentration condition without implying any endpoint construction. The unrestricted displacement question stays open.
