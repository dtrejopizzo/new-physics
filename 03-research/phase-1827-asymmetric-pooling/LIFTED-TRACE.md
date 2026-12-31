# Two-axis graph bound without a concentration cap

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827V](GRAPH.md) and [AP1827AA](CONCENTRATION.md) by allowing coherent concentrated partner blocks. The first arithmetic check rejected a tentative supported skew fraction 1/3. The correct fraction is 1/6. The [check](checks/lifted.py) uses the smaller fraction throughout its [final run](experiments/lifted.txt).

## AP1827AD · PROVED
Use the geometry and witnesses of AP1827V, dropping the local trace cap entirely. No diagonality is required. Let I denote the arithmetic mean of the two retained directional quantum informations at the center. With g=4/15, h=8/25, η=4/5 and p=3n−2N positive,

    I ≤ η² 2N·5/18 − p/450
        + [18√D + 4√(g l) + η√(Σ_B W(δ_j))]².

Here D and l are the two squared lift costs in GRAPH and W is the wedge bound. The test is sufficient. Large errors may exhaust the gap.

### Ideal local rows before repairing the constraints
Keep the original four-mode center throughout. Use u=(a+c)/√2, z=(a−c)/√2, partners b,e, λ=2/3−(5/3)n_z and lifted score Y=λH with phased partner swap H. As in GRAPH the ideal first subtraction leaves Y. Write P_i for the local partner compression, with eigenvalues s,t, and put

    T=s+t,    m=(s²+t²)/T,    Z=(s−t)²/T.

Ignore T=0. In this eigenbasis scale the diagonal of H by a₀=1/(1.3+1.7Z), preserving its off-diagonal entries. Call the resulting traceless Hermitian matrix H'. Its operator norm is at most one. Replace the partner donors by [λH',a_j] in the ideal tests with recipient vectors Pj, with j ranging over partner orbitals. In physical one-particle coordinates their local product matrix is M=P_i H' (equivalently use the conjugate coordinates for annihilation coefficients). Its trace is real. The following computation is invariant under consistent conjugation.

### Vacuum correction in the full space
The second local dual term is λ times the one-body partner matrix M on supported inputs, which contain at most one partner. The first acts only on partner vacuum. To see its exact form, order flags before partners. If a partner can be added into support it is created either on vacuum or on its matching flag single. Subsequent removal must delete that same partner. For a diagonal multiplier α=A+iB of M with matching flag w=(u+σz)/√2, σ=±1, its functional on a Hermitian test X is

    −h Re α [ X₀₀/6 + ⟨w| X λ |w⟩ ],

where Re applies to the entire product. Replace it by −h A (X₀₀−Xzz)/2. Writing Xuz=R+iJ, the original minus replacement is

    h [ A(X₀₀−Xuu)/3 + σ(AR−5BJ)/6 ].

These are entries of the commutator with annihilation of u, from u,z to vacuum, since those entries are X₀₀−Xuu and −Xuz. The squared test norm per multiplier is at most 4h |α|², by the single input weight h/4 and 1/9+25/36≤1. The ideal replacement is thus allowed after adding flag constraints. Summed over partners it is exactly the functional represented by −2λ Tr M on partner vacuum, of squared cost 2g(Tr M)². Indeed the two empty-partner weights at flag values zero and one are 3/25 and 2/25. This step preserves the vacuum term responsible for the [directional counterexample](CONCENTRATION.md).

### Hermitian discount and mean saving
The second term has raw squared cost g||M||²_F by tracing each partner input over flags. For its projection to Hermitian columns the skew part on supported words is removed. On the two partner singles this gives a discount (h/4)(4/9)||skew M||²_F. On the two supported pairs the compressed entries are M multiplied entrywise by the Hermitian flag matrix with diagonal −1/6 and off-diagonal 5/6, obtained by evaluating λ between a,c. Thus at least h/36 times the same squared skew norm is removed there. Equal weights within each sector justify ordinary Hermitian projection. Together the discount is at least (g/6)||skew M||²_F, where skew M=(M−M*)/2. No projection discount is assumed for unsupported outputs.

Use [AP1827R](RECIPIENT.md) for external transfers. The squared cost is at most (26/75)||H'||²(T−s²−t²) per donor, summed over all donors, since the rotated removal coefficients are a scaled unitary and the joint ordered-pair bound includes reverse transfers. The ideal corrections preserve flag counts. Local terms are centered and orthogonal to external transfers.

Let d,−d be the diagonal entries of H in the local eigenbasis. In units g the pairing with Y is T[a₀d²+1−d²]. The two-axis test costs for each direction sum over sites with local upper bounds

    T { a₀²d² [1.3−0.3m+2Z] + (1−d²)[1.3−0.3m−Z/12] }.

Indeed Tr M=a₀d(s−t), and ||skew M||²_F=(1−d²)(s−t)²/2. Since m≥Z, twice the pairing minus the cost per gT is at least

    d²/(1.3+1.7Z) + (1−d²)(0.7+23Z/60).

Both coefficients cannot be averaged with equal weights without checking their order. The mean d² over the two original axes is at most 1/2. At mean zero the expression is at least 0.7. At mean 1/2 it is at least 27/40, since 1+(1.3+1.7Z)(23Z/60−0.65) is a positive quadratic with negative discriminant. Thus the average saving is at least (27/40)gp, exceeding (8/45)p by p/450.

### Repair cost
As in GRAPH the first flag subtraction costs at most 1.07√D in error norm. The local vacuum correction tests have combined norm at most 2√(4h) per endpoint. The commutator bound 4 and the two-endpoint multiplicity in [CROSS](CROSS.md) give error norm at most 12.8√D. The external correction tests cost at most 3.35√D because each endpoint has incident mass at most one by 2[s(1−s)+t(1−t)]≤1 and ||H'||≤1. More explicitly the incoming coefficient mass can only decrease under the donor contractions at the other sites. Charges still identify the partner transfer, so the grouping proof of CROSS gives squared coefficient 64·7/40. Their total norm is below 18√D.

The partner graph repair costs at most 4√(g l). For each donor site the two removal rows are rotated by H', a scaled unitary. Contracting the corresponding recipient error vectors by this matrix does not increase their summed squared norms. Distinct removed partners have different charges since recipients lie in flags or extra sites. Apply the same commutator bound as in GRAPH. All flag errors change an active flag count, and partner graph errors change either an active flag count or total active number. The extra-site wedge representatives are orthogonal to the ideal active representative by centering or negative extra-site charge. Adding the error norms before squaring proves the result.

## AP1827AE · PROVED · Four-copy interior test
Take three active sites cyclically and one extra site. Define the active missed space R₀ by the three vectors

    u_i+(z_{i+1}+e_{i+2})/10000

and f+z₁/1000 with f=(b₁+e₁+b₂+b₃)/2. Its dimension is four by the u and b coordinates. The witness line of f has local trace 1/2 on site one and a nonzero off-diagonal local entry there. Neither the former trace cap nor the diagonal hypothesis holds for this witness. The projection onto active flags is injective by the u coordinates and z₁. Each local image is full by the shifted rows and nonzero b entries, while no vector is local because the b components force the common coefficient to vanish and the shifted terms then prevent locality.

Complete the missed space exactly as in AP1827W. Map the extra site's two partners isometrically onto the two active flag directions orthogonal to the flag image of R₀. Extend to an isometry U of the extra four-space into the eight-dimensional active complement. Add the graph of b↦−Ub/100 for extra vectors b. This gives missed rank eight, no pure missed partner and strictly interior local compressions by the same orthogonality argument as in GRAPH.

Here D=6/10000², l=1/1000² and δ=4/10001. The three error norms are below 0.005, 0.003 and 0.001, respectively. Thus I is below η²·8·5/18 by more than 1/500 in unnormalized units. This is an upper bound for a mathematical architecture, without a claim of experimental realization or sharpness.

## Remaining question
The partner cap is removed, but the small error budget and existence of the lifts remain real conditions. Next test intrinsic lower bounds on the lift costs against arbitrary missed projections and the alternative wedge certificate.
