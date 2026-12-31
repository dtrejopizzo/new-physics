# Three simultaneous scores from local Poisson coordinates
## Record check
[Design](DESIGN.md), [screen](bibliography/), [lower bounds](../phase-2137-responsive-curvature/LAW.md), [pair construction](../phase-2138-orbit-readout/LAW.md). The inverse signal calibration was added during analysis. No priority claim.

## CS2139A · CONDITIONAL · Experiment and conclusion
Keep RC2137A, n=24m independent output triples, both specified captures separately, known fixed nuisance, t=|s|≤.057. There exists one three-output POVM for each size and design, independent of s, whose sum of symmetric quantum minus classical Fisher informations on three orthogonal axes is at most C(1+n t²). Every joint record loses at least c(1+n t²) for positive uniform c. Indeed the deficit matrix is positive by score projection, so its trace dominates the transverse pair in RC2137C–E including the absolute floor. Constants here are existential. The upper construction requires arbitrary nonlinear collective interactions.

## CS2139B · PROVED · Independent Hamiltonian directions
Group sites into m cycles of 24. Use real coordinates x for the expectations of a basis of the direct sum of 24 Hermitian matrix spaces, one per loader. Matrices can be restricted to charge blocks since all scores preserve charge. Write ℓ_H(x) for the linear functional of the tuple H. Give this space the linear Poisson bracket

    {ℓ_H,ℓ_G}=ℓ_[H,G]/i

where the right side evaluates the Hermitian tuple [H,G]/i. Extend by the gradient rule. Jacobi holds by matrix Jacobi on coordinates and cancellation of symmetric second derivatives. Write x(s) for the actual expectation vector. At x(0) the three covectors α_j of the cycle scores A_j=(L(O e_j))_O have zero mutual brackets. Yet their Hamiltonian vectors are independent: testing against tuples (L(e_z × O e_k))_O gives 16h δ_jk by OR2138B, h≠0. Their evaluation on the three signal tangents is 24a I. A nonzero mutual bracket would rule out commuting extensions with these differentials. A stationary score would defeat this independence argument.

## CS2139C · PROVED · Local commuting extensions
Here is the needed local splitting argument even when ambient Poisson rank varies. Choose a function p with first prescribed differential and solve {p,q}=1 by using flow time of the nonvanishing field {p,·} from a transverse hypersurface. Subtract central constants. The p and q fields commute by Jacobi. Their flows identify a neighborhood with two coordinates p,q and a transverse slice p=q=0 since their actions on these coordinates are translations. Extend slice coordinates constantly along both flows. They commute with p,q and their mutual brackets depend only on slice coordinates by Jacobi. Thus the slice inherits a Poisson bracket. Each remaining prescribed covector has zero dq coefficient by isotropy with dp. Subtract its dp component. The resulting slice covectors are isotropic and have independent Hamiltonian vectors there, since any dependence would give a dependence modulo the first field upstairs. Recurse, extend back constantly, and add back the subtracted multiples of p. This produces three smooth commuting functions F with the desired first derivatives.

Set F(x(0))=0. The map s↦F(x(s)) has derivative 24a I and a smooth local inverse. Compose F with this inverse and multiply by 24a. The resulting f_j still commute locally with the same first derivatives and satisfy f_j(x(s))=24a s_j exactly near zero. Multiply by a smooth compact cutoff equal to one on a smaller neighborhood. Choose δ>0 and pointer momentum width b>0 so that from t≤δ all sequences of at most three of the corresponding Hamiltonian flows for times of modulus ≤b stay in that neighborhood, with room to vary the starting point. This follows by continuity on a compact smaller ball. Global commutation after cutoff is unnecessary.

## CS2139D · PROVED · Uniform transport estimate
Represent a tuple H by the sum of its local operators in one cycle, and X_H by the average of these cycle operators over m cycles. Then [X_H,X_G]=(i/m) X_{[H,G]/i}. Define Q(f) by Fourier integration of exp(i X_H) against the transform of f, absorbing inversion constants. Smooth compact support gives all absolute Fourier moments by integration by parts. Real functions give Hermitian operators. In operator norm,

    [Q(f),Q(g)] = (i/m) Q({f,g}) + O(m⁻²).

For detail put U=i X_H, V=i X_G. Expanding the commutator of exponentials by integrating twice gives the integral over the unit square of

    exp((1−r)U) exp((1−s)V) [U,V] exp(sV) exp(rU).

Moving the bracket to the front costs O(m⁻²) times a polynomial in the two frequencies by the nested commutator identity and unitary integration. The remaining product differs from exp(U+V) by O(‖[U,V]‖), by differentiating exp((1−r)U) exp(V) exp(rU) to reorder and exp((1−r)(U+V)) exp(rU) exp(rV) to combine. This error multiplies a bracket of order m⁻¹. The leading term matches the Fourier bracket because Q(ℓ_D exp(iℓ_{H+G})) is the integral inserting X_D along the exponential by frequency differentiation. Moving that insertion to the front costs O(m⁻¹) before the prefactor. All polynomial costs integrate.

Hence conjugation by exp(i m p Q(f)) on the left and its inverse on the right transports Q(g) to Q(g composed with the time-p flow acting on functions by {·,f}) with error O(m⁻¹). Differentiate the conjugation with the remaining-time transported symbol inside. The leading terms cancel and integration costs bounded time. Smooth transported symbols have common compact support and bounded derivatives on these finite time sets, giving uniform Fourier moments. The same error order holds for two successive conjugations.

## CS2139E · PROVED · Fluctuations and one record
In the product state use norm ‖Z‖_ρ²=tr ρ Z*Z. For any such symbol g,

    Q(g)=g(x) I + X_{dg(x)} − ℓ_{dg(x)}(x) I + O_ρ(m⁻¹),   x=x(s).

For each frequency expand the exponential around its scalar mean. The squared remainder norm is bounded by one quarter of the fourth centered moment of X_H, O(|H|⁴/m²) by independent centered cycle expansion (only pairs and single repeated indices survive). Integrate the norm bound. This estimate is in the initial product state.

Use three independent pointers as in OR2138E with width b. In order j=1,2,3 couple by exp(−i m p_j Q(f_j)) and finally read all positions. In momentum representation the pulled-back jth position is the initial i∂_{p_j} plus m Q(f_j) conjugated by the preceding couplings. Differentiation holds on the first Sobolev domain since the finite-size generators are bounded. Positions commute as a joint unitary conjugate of the original positions. By D the added term is m Q(g_j)+O(1) uniformly on pointer support. By C the transported g_j agrees with f_j near x(s), including first derivatives, when t≤δ. Thus on the input including pointers the jth readout Y_j satisfies

    Y_j = n a s_j I + Σ_cycles (df_j(x(s)) centered on that cycle) + O_ρ(1).

Here differentials act as cycle operators. The remainder includes pointer noise of norm π/(2b). No product-state approximation after the first coupling was used.

## CS2139F · PROVED · Information and estimation
The centered differential differs from the true one-cycle score in state norm by O(t) since both coincide at zero and depend smoothly on s by faithfulness. Both have mean zero. Independent summation gives O(√n t) error. By the score projection identity in OR2138E the squared approximation error using Y_j−na s_j at each fixed point bounds directional loss. Summing proves A near zero. Elsewhere the whole symmetric information is ≤3n/(1−.057) by central domination, absorbed by increasing C by 3/((1−.057)δ²). This does not require changing the apparatus.

For t≤δ the directly observed estimator Y/(na) has squared Euclidean risk

    3/(na) + O(t/n + n^(−3/2)).

Indeed each centered cycle variance is 24a+O(t) by smoothness. Cauchy bounds cross terms with the bounded remainder by O(√n). This is a known-bath upper construction, without an unknown-nuisance minimax claim. The scale at which it becomes useful is uncontrolled.

## CS2139G · NUMERICAL · Input checks
[Code](checks/control.py), [output](experiments/control.txt). Reuse OR2138F's two exact rational central solves with the same root error allowance. Enumerate all 24 proper signed permutations, testing the alternating and transverse Gram sums entrywise. Both designs give |16h|>.16 and a>.15. No simulation of a collective spectrum or finite-size constant.

## CS2139H · OPEN · Next decision
Test whether the same commuting coordinates can be calibrated when the bath is inferred from the record. Separate directions confounded at first order from those with orthogonal nuisance scores. Hardware complexity, sharp constants and independent priority remain open.
