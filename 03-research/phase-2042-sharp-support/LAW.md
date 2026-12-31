# Sharp delay counts and the cost of preserving coherence
## Record check
[Design](DESIGN.md), [source comparisons](bibliography/), [upper bounds](../phase-2041-seven-delays/LAW.md). The contact vectors were selected by a seeded search after fixing the moment test. The band-limited embedding and contrast with randomized counts are follow-up deductions. Independent priority open.

## SH2042A · PROVED · The two different objectives
Consider SD2041 with two fixed clock centers 0,1 and one real even two-component response F. A delay x in [0,1] gives v(x)=(F(x),F(1−x)). Splitter probability μ gives G=∫vvᵀdμ and output columns c₁,c₂ satisfy Σc_j c_j*≤G. Only their respective two-coordinate blocks enter the captured amplitudes. Empty inputs do not count. The response will vary between examples. The results are worst-case sharpness over dictionaries and do not assert minimality for the specific IR2032 packet or for Fisher optimization.
Let f_j be (1,i) in block j and zero elsewhere, and let T_j=f_j f_j*−conj(f_j)conj(f_j)*. For a packet with component vector (1,exp(iθ)), the derivative at zero of its outer product is T_j/2 in that block. Thus maximizing Σ c_j* T_j c_j is maximizing the slope of total excess occupation up to a positive common factor. The second objective is reproducing a specified response for all phases.

## SH2042B · PROVED · Equality forces six real moments
Use dictionaries with ‖v(x)‖²≤50 and equality only at the listed contacts. With z_j=f_j* v,
    Σ c_j* T_j c_j ≤ Σ |f_j* c_j|² ≤ Σ f_j*G f_j = ∫‖v‖²dμ ≤50.
Equality requires support on contacts, conj(f_j)* c_j=0, f_j* c_l=0 for l≠j, and (G−Σc_l c_l*) f_j=0 by positivity. Hence
    ∫ z₁²=∫ z₂²=∫ z₁ conj(z₂)=0,
where all integrals use μ. Conversely these conditions suffice. Put r_j=∫|z_j|² and c_j=G f_j/√r_j, omitting a zero mass. The vectors √G f_j/√r_j are orthonormal, giving feasibility. The local block equals √r_j (1,i)/2. This attains 50. At any equality the same blocks are forced up to independent phases, since |f_j* c_j|²=r_j. In particular the individual slopes fix the r_j.

## SH2042C · PROVED · Exact contacts
For n=7 or 8 put x_j=(j+1/2)/n for j=0,...,n−1. Use the following ordered integer contact vectors, with reflection exchanging the two coordinate pairs. Supply the listed left half, then the center if present, then the reflected left half in reverse order.

| n | Left half | Center |
|---|---|---|
| 7 | (3,−6,−2,1), (−3,−4,4,3), (−1,3,−6,2) | (3,4,3,4) |
| 8 | (2,3,−1,−6), (1,6,−3,2), (3,−3,4,−4), (5,3,−4,0) | none |

All have squared norm 50. For v=(a,b,c,d) use the real moment column
    (50,a²−b²,2ab,c²−d²,2cd,ac+bd,ad−bc,a²+b²−c²−d²).
The first seven rows with target (50,0,...,0) impose normalization and B. The eighth requires r₁=r₂. In each case use the first n rows. Exact elimination in H gives nonzero determinant and strictly positive unique weights. For seven contacts all seven are therefore required to maximize the slope. For eight, choose the response constructed in B with r₁=r₂=25. Matching the two slopes forces equality in B and the eighth moment, hence all eight weights. This proves both lower bounds once the contacts are realized.

## SH2042D · PROVED · One even analytic response, continuous delay domain
On the circle of period 2 take the 2n nodes ±x_j. Attach the same four-vector V_j to both signs. Use nonnegative weights
    L_a(x)=|Σ_{k=0}^{2n−1} exp(iπk(x−a))|²/(2n)².
Summing over the equally spaced nodes cancels all nonconstant harmonics, giving one. At each node only its own weight survives, and away from the nodes all weights are positive by the geometric sum. The vector function v=Σ L_a V_a is even and reflection x↦1−x swaps blocks. Thus its first pair defines the required F. The norm is strictly smaller off the nodes by strict convexity of squared norm and distinct attached vectors. Moreover
    50−‖v‖²=Σ_{a<b} L_a L_b ‖V_a−V_b‖².
Near each node at least one different vector has weight with a quadratic zero of strictly positive leading coefficient, by the simple geometric-sum zero. Thus the norm deficit has positive second derivative at every contact. An arbitrarily dense set of off-contact arms cannot replace a missing contact at equality.

## SH2042E · PROVED · Embedding in a compact positive-energy signal band
Fix the real even gate response K of PD2024A, strictly positive on the detuning band [−1,1] (the cosine integrand is positive in the interior). Allow real even smooth envelopes h compactly supported in (−1,1). The functions
    x ↦ ∫ K(t)h(t) cos(tx) dt
approximate the components of D arbitrarily closely in C²[0,1]. Indeed narrow even bump pairs divided by K approximate each cosine with frequency in (0,1), including two x derivatives by uniform continuity. The closure contains the constant and all even monomials by taking successive difference quotients in frequency squared at zero, using the uniformly twice x-differentiable cosine series. These polynomials approximate the finite cosine sum in D by Taylor expansion.
The approximations can match values and first derivatives at every x_j exactly. The evaluation map to these 2n real jets is onto on even polynomials by Hermite interpolation in x² at distinct positive nodes (divide derivative data by 2x_j). The image of the envelope space is a linear subspace of finite-dimensional space with dense image there, hence onto. Choose fixed preimages of a basis and correct the small jet errors by a combination tending to zero in C². Use the reflected responses on the other clock. The norm deficit retains positive curvature on fixed small neighborhoods by D and C² closeness, and a strictly positive minimum outside by compactness. Its prescribed zero values and zero first derivatives therefore give precisely the same contact set.
The resulting two real envelopes are independent by the contact table. Apply a real invertible change of basis with positive determinant to orthonormalize them and use equal normalized component weights. The blockwise transformation of the dictionary maps feasible columns by the same block matrix, with inverse preserving feasibility by congruence. The antisymmetric form T transforms by the common determinant (expand a real two-by-two congruence), so all maximizing designs and individual slope ratios are unchanged. In the transformed model choose the transformed target. The normalized packet (h₁+exp(iθ)h₂)/√2 has finite temporal second moment by smooth compact spectral support and equal energy and time densities at opposite phases by real evenness. A carrier strictly above the band half-width and the filled sea places its support above the sea. Common gain and converter constants rescale the slopes. This is an existence embedding, with no uniform lower bound on the resulting slope, no fixed duration budget for the source and no claim of laboratory conditioning.

## SH2042F · PROVED · A count record can require fewer delays than its coherent state
In the eight-node example the first seven moment equations have rank seven. Their feasible weight line passes through the positive solution. Its two endpoints each have seven active weights, with r₁=565/23 and 585/23 respectively by H. Their equal mixture has r₁=25. For the canonical phases in B each output vector of excess amplitudes is a common packet scalar times (√r₁,√r₂). This remains true after the shared real basis change. With a stationary scalar background b the four direct cell probabilities are affine in the two excess occupations by FC2037A. Randomizing equally between these two seven-delay designs and discarding the choice therefore reproduces the eight-delay direct probabilities for every phase. A fixed seven-delay design cannot do so by C.
Even a random mixture of designs with at most seven delays each cannot reproduce the full captured state. Matching the total slope forces almost sure saturation of B since all slopes have the same upper bound. At any phase with nonzero common scalar the target excess matrix has rank one. An average of positive outer products can have that range only if almost every vector lies in it, by testing its orthogonal complement. Thus the two magnitudes must coincide almost surely. Since r₁+r₂=50, this forces both masses to equal 25, contradicting C. The missing coherence is observable in principle by rotating the two outputs. This comparison counts active delays per setting and does not bound the union of delays used by a randomized controller.

## SH2042G · OPEN · What sharpness does not transfer
SD2041 gives the matching upper counts. The seven-delay example concerns a linear slope and does not prove that a Fisher optimum needs seven. The eight-delay result is for a fixed clock pair and a tailored packet. Neither determines the minimax winner for IR2032, establishes a change in preparation uncertainty, nor supplies a macroscopic signal. The construction is a counterexample to smaller universal counts in these specified classes.

## SH2042H · NUMERICAL · Exact certificate
[Program](checks/control.py), [output](experiments/control.txt). The contacts were found by searching integer four-vectors of squared length 50 with reflected partners and a fixed center for odd n (exploratory seed 2042). Only the displayed constants are proof inputs. Gaussian elimination over fractions gives determinants −177547776000 and −1335398400000. Substitution checks all eight moments, including the redundant eighth condition on the seven-node positive solution. Signed maximal minors generate the null direction of the seven-row system at eight nodes. Moving to each positivity endpoint verifies its support and mass. The computation certifies the finite contact algebra. Sections D and E establish the continuous extension analytically.
