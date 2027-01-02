# One shared reference for a continuous family of charge phases
## Record check
[Design](DESIGN.md), [screen](bibliography/). Extend [CV2491](../phase-2491-critical-visibility/LAW.md) to a simultaneous multiparameter record. [CR2490](../phase-2490-charge-relations/LAW.md) supplies the passive moment extraction and continuum embedding.

## SP2492A · CONDITIONAL · Model
Fix d≥2 and Q≥2. Use the equal mixture of d+1 pure preparations
    (O+A)/√2,   (B_i+exp(iφ_i) C_i)/√2,   1≤i≤d,
with vacuum O and mutually disjoint determinants of sizes 2Q for A and each C_i, two for each B_i. Use CR2490D's construction on the enlarged finite list of compact positive-band orbitals, diagonalizing its aperture Gram matrix before assigning labels. Assume common survival η after equalization. Use CV2491A's R=2Q−1 phase-matched rails before iid jitter, fresh common twirl per bundle and k=2Q² passive counters with variable settings. Let a,b be the jitter harmonics there with magnitudes A₀,B₀ in (0,1/4]. Set
    ψ=arg(b^Q conjugate(a)^(Q−1)), v=A₀^(Q−1) B₀^Q, l=2Q+2,
    U=η^l B₀^4, V=η^k v², V_p=η_p^k v².
Take N signal bundles and M independent matched pilot bundles with all φ_i=0 and survival η_p. No joint pilot-signal mixing. All bounds below hold at fixed positive magnitudes, uniformly in them, with constants depending on d,Q. Estimates need no magnitude inputs. This is a finite-dimensional continuous parameter family on a continuum aperture, with no sea or interaction during capture.

## SP2492B · PROVED · Coordinates and finite matrix
Construct a rail density on the occupation strings of the chosen orbitals. For each of O,A,B_i,C_i add weight 1/(2d+2) times the classical subset probabilities from independent thinning. Add entries A,O and C_i,B_i respectively
    a η^Q/(2d+2),   b exp(iφ_i) η^(Q+1)/(2d+2)
and their adjoints. This is exact by disjoint supports. Tensor R copies and delete entries between different total numbers. Denote the result by ρ. This finite matrix gives the full likelihood by Born's rule after passive rotations. In a surviving entry let n₀ be signed A,O transitions and n_i signed C_i,B_i transitions. Then Q n₀+(Q−1)Σn_i=0. Either n₀=Σn_i=0 or, up to reversal, n₀=−(Q−1), Σn_i=Q with every rail used. Thus the phase depends only on t_i=φ_i+ψ/Q through Σ n_i t_i. The only common discrete ambiguity of t is addition of 2π/Q to all coordinates, besides their individual periods: the two-rail products determine every difference and the critical product determines Q t₁. With pilots the target quotient is parameterized globally by
    exp(i(φ_i−φ₁)), i=2,...,d,   and exp(i Qφ₁).
For fixed magnitudes this is exact record equivalence by C. Without pilots the same differences and exp(i(Qφ₁+ψ)) are identified. The latter is not an absolute reference.

## SP2492C · PROVED · Simultaneous passive information
For each i>1 use two rails, one transition C_i,B_i and the reverse B₁,C₁. The product is isolated by the CR2490B third-root setting on l paired orbitals, replacing one full determinant string by the opposite one. The Fourier score has mean
    η^l B₀² exp(i(φ_i−φ₁))/(2d+2)²
up to known conjugation and sign, and second moment at most 4^l η^l. The unused rails are ignored. For the critical relation with only type one, CV2491C's score has mean η^k v exp(i(Qφ₁+ψ))/(2d+2)^R and second moment at most 4^k η^k. The pilot analogue replaces η by η_p and sets φ₁ to zero. All moments use the full prescribed transitions, so no spectator coherence contributes.
Use a fixed positive fraction per setting type or record an independent uniform design label. Cauchy against the scalar likelihood score in direction h on t bounds the signal Fisher form below by
    c [U Σ_{i>1}(h_i−h₁)² + V h₁²].
Because V≤U and d is fixed this dominates c' [U‖P h‖²+V‖P₀ h‖²], where P₀ projects onto constants and P=I−P₀. A pilot yields at least c V_p for ψ. Projecting unused output counts away is allowed. Simultaneous here means one specified randomized experiment using compatible counts at each setting.

## SP2492D · PROVED · Upper bound and local Holevo value
Let D be the diagonal of ρ. Before tensoring the off-diagonals connect disjoint pairs of strings with normalized magnitude ≤1/4. Thus ρ≥(3/4)^R D after tensoring and twirling. Work on the positive diagonal support. For a direction h let X=∂_h ρ. With S_ρ(L)=(ρL+Lρ)/2 the exact symmetric logarithmic derivative Fisher form is
    J[h]=tr X S_ρ^(−1)(X).
This is computable by B without any optimization over measurements. It dominates all measured Fisher forms by trace Cauchy. Order of positive quadratic forms on Hermitian matrices and inversion give
    J[h] ≤ (4/3)^R Σ_{x,y} 2 |X_xy|²/(D_x+D_y).
An entry with n₀=Σn_i=0 and nonzero derivative uses at least two B-type transitions. Each contributes at most B₀ in normalized magnitude. Both strings contain at least l particles because one forward and one reverse transition are mandatory. Thus |X_xy|≤C‖Ph‖ B₀² √(D_x D_y), and D_x,D_y≤C η^l. Critical entries have normalized magnitude ≤v, total number k and phase derivative bounded by C‖h‖. The finite sum is therefore O(U‖Ph‖²+V‖P₀h‖²). This matches C in order.
Conjugation by a diagonal unitary on each rail placing t_i on C_i alone realizes the t dependence from the real matrix at zero. Permutation symmetry there gives J=J_t P+J_c P₀, with J_t comparable to U and J_c comparable to V. For u=1_vector/√d the exact local inverse information for φ with unknown ψ is
    P/(N J_t) + P₀ [1/(N J_c)+1/(M J_c,p)],
where J_c,p is the same common eigenvalue at η_p. Indeed t=φ+u√d ψ/Q and the independent pilot contributes M d J_c,p/Q² to ψ. This formula uses positive budgets.
For precision, the unrestricted Holevo functional for a positive weight W on φ is minimized over centered Hermitian locally unbiased observables X_i with unit response to φ and zero response to ψ. With Z_ij=tr ρ_total X_i X_j the objective is tr(W Re Z)+‖√W Im Z √W‖₁. The value is the trace of W times the displayed inverse. In the zero-phase basis the phase derivatives and their symmetric logarithmic derivatives are imaginary antisymmetric, so the mean commutators vanish by transpose against the real symmetric state. The same holds for sums on independent bundles. Taking the φ rows of the full inverse Fisher matrix times the score operators thus gives unbiased observables with real Gram matrix equal to the displayed inverse. Any other feasible observables differ by real-Gram-orthogonal residuals and add a positive real covariance. Magnitude derivatives at fixed phases are real symmetric and hence orthogonal to these same observables. This evaluates the local functional at regular points, without asserting a passive realization of its exact constant.

## SP2492E · PROVED · Global minimax orders
For summed squared chord loss on the d−1 differences the order is min(1,1/(NU)). For the last coordinate the order is min(1,1/(NV)+1/(M V_p)). Add the two for summed loss up to constants. Normalize C's averages and cancel the critical pilot angle as in CV2491D. These upper bounds hold for one common allocation. Use arbitrary phases for empty groups or budgets below d.
For lower bounds vary φ₂ alone by Δ, or all φ together by Δ/Q. In each case the product-state trace distance is bounded by one half the integrated square root of the directional Fisher form: for any Hermitian contraction H the derivative of its expectation equals Re tr ρ L H for the symmetric score L, bounded by √(tr ρ L²). Take the supremum after integrating and divide by two. Independent product information adds because scores are centered. Hence Δ a small constant times the smaller of one and the inverse square root of NU or NV, respectively, gives variation below 1/2 and chord separation of order Δ. For the pilot term vary all φ by Δ/Q and ψ by −Δ so all signal states coincide. This is feasible with jitter density
    [1+2 A₀ cos(Qα−β)+2 B₀ cos((Q−1)α)]/(2π)
by changing β by Δ/(Q−1). Use M V_p in the same argument. The nearest-target test gives all stated lower orders even with joint decoding of twirled bundles.

## SP2492F · NO-GO · A common pilot price for every direction
At M=0 the last comparison in E makes the absolute critical coordinate unidentifiable while every relative coordinate remains consistently estimable at fixed positive η and B₀. Thus a pilot price for every independent phase would be false. Likewise a universal k-fold capture exponent fails for the contrasts because l<k. At Q=2 these powers are six and eight.

## SP2492G · NUMERICAL · Controls
[Checks](checks/control.py) enumerate balanced charge transitions and check the inverse-information cancellation on rational examples. This does not certify sharp passive constants, growing d, environmental correlations or priority.
