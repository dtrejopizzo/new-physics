# A passive thermal reset in the reciprocal circuit

## Record check
[Design](DESIGN.md), [screen](bibliography/), [geometry](../phase-3031-harmonic-loading/LAW.md), [circuit](../phase-3030-floating-network/LAW.md), [free preparation](../phase-3032-charge-motion/LAW.md). Reopen 3032-7 by changing preparation and restricting the source to a scalar pulse. Activity multipliers and examples were chosen after design.

## PR3033A · CONDITIONAL · Reset
Use 3031 at any positive height, with six independent species labels for the rings. Equilibrate jointly with H₀=kinetic energy plus the full common quadratic U of 3030 already on. Each pair contribution and self term is nonnegative since the inverse capacitance matrix preserves positive vectors. Use the grand canonical Gibbs state at the 3026 thermal scale. For each line take activity z at most f times the free activity z₀ producing the reference density, f=1 or 1.5. This is a chemical potential constraint. Equal mean density with the free state is not assumed. Apply a nonnegative scalar pulse λ(t)≤1 times one fixed addressed W≥0 of 3030, removing the known scalar, during at most 10 ps. Assume a smooth rise from zero to one and fall to zero. Keep the 3028 oracle budget.

## PR3033B · PROVED · Tagged density estimate
For any nonnegative bounded test v on a line let k_l be the constant diagonal of its free heat kernel at l times inverse temperature β. Then

    E dΓ(v) ≤ ∫v Σ_{l≥1} z^l k_l.

Here is a cycle proof. Fix particle numbers. Use the trace on labeled coordinates with the normalized antisymmetrizer per species, marking coordinate one on the chosen line and multiplying its insertion by its particle count n. Group permutations by the cycle of length l containing the mark. The count (n−1)!/(n−l)! times n/n! leaves 1/(n−l)!, exactly the normalization of the remaining antisymmetrizer. The sign of the marked cycle is (−1)^(l−1).

For precision split the heat evolution into m equal steps, each consisting of free heat evolution of the l labels, exact interacting heat evolution of all remaining labels, and multiplication by the exponential of minus the step times the remaining potential terms incident to those l labels. The latter are nonnegative energies, so at fixed marked paths the multipliers on the remaining antisymmetric space are contractions. They preserve its permutation symmetry. After summing the remaining permutations, the absolute trace of this product is bounded by the remaining canonical partition function by Schatten Hölder with exponent m on each heat factor. Integrating the free positive kernels of the l labels around their cycle gives k_l ∫v by composition. These bounds pass to the exact trace: in fixed sectors the potentials are bounded continuous, and the time slicing on free Brownian bridges converges by bounded convergence of the exponential Riemann sums, including permuted endpoints. Equivalently the bridge expansion is the convergent bounded-potential Dyson series obtained by ordering the time integrals. Compact rings make the endpoint heat traces finite. Multiplying by the fugacities and summing gives the claimed estimate after canceling the remaining grand partition function. The partition function is finite by positive perturbation of the free sector eigenvalues. The absolute cycle bound converges for z<1.

## PR3033C · PROVED · Activity price
By 3022B the free maximal occupation is at most .006, so z₀≤.006/.994. Since k_l≤k_1 by positivity of the kinetic spectrum and free density ≥ z₀ k_1/(1+z₀), the density bound relative to the free value is f(1+z₀)/(1−f z₀). It is below 1.012146 or 1.522843 respectively. This one-sided estimate permits depletion.

## PR3033D · PROVED · Passivity during the drive
Let v(t) be the driven expectation of W and v₀ its initial value. Sector Gibbs eigenweights decrease with increasing H₀ energy. A unitary cannot lower that mean energy: the population of the first m energy levels is bounded by the sum of the m largest weights by summing squared unitary entries. Sum the resulting tail inequalities against successive energy gaps. Number conservation permits averaging over sectors. Work balance thus gives

    λ(t)v(t) ≤ I(t)=∫₀ᵗ λ'(s)v(s) ds.

Work balance follows by differentiating the energy for bounded differentiable sector perturbations, first on energy eigenvectors then summing. Polynomial number moments are finite by free partition domination. During the rise (I/λ)'≤0 and the initial limit is v₀ by continuity. Thus v(t)≤v₀ there. During the fall I≤v₀ since v≥0. The free branch stays stationary. Hence the absolute derivative of the overlap of the two evolutions on the same purification is bounded in inverse energy time by λ√(v₀v(t)), at most λv₀ on the rise and √λ v₀ on the fall. For a sine-squared pulse the mean factor is 1/4+1/π, and for any such unimodal pulse it is at most one.

## PR3033E · NUMERICAL · Height-independent bound
Multiply the 3031D static loss by the density factor in C and pulse factor in D. Use its disk risk bound with the resulting coherence floor. The [replay](checks/control.py) and [output](experiments/control.txt) give oracle-to-joint risk below .792028 at free activity and .952426 through 1.5 times free activity for a sine-squared pulse with arbitrary pitch. For pitch at least twice the height even the unit pulse factor gives .680458 and .745718 respectively. These are upper bounds.

## PR3033F · NO-GO · Scope
No tested passive reset beats the stated known-channel comparator in these cases, independently of slab height. A sudden start in the free Gibbs state need not be passive for H₀. For instance a two-level free Hamiltonian diag(0,1) with added positive diag(2,0) reverses the order and swapping lowers the new mean. Neither a moving address nor a larger fugacity needed to restore a depleted density is covered.

## PR3033G · OPEN · Matched comparison
The oracle has known nuisance and a different target count. Next specify physically matched upstream and assisted experiments with identical nuisance and control budgets. No universal ceiling follows.
