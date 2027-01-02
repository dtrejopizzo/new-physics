# The price of separate bundle readout
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SP2492A–E](../phase-2492-shared-phase/LAW.md). The previous simultaneous rate construction left equality of local constants open.

## BG2493A · CONDITIONAL · Experiment
Use exactly SP2492 with known magnitudes, η in (0,1], local coordinates t and one signal bundle at a time. Allow a locally tuned arbitrary POVM on all R rails together. Write J for symmetric logarithmic derivative (SLD) Fisher information and I for the measured Fisher matrix. Study G = inf tr(J−I). This grants strictly more design freedom than required by passive counting in the sense of allowing arbitrary effects. No interaction during capture.

## BG2493B · PROVED · Separate sectors
At each rail group O with A, each B_i with its C_i, and every other string as a singleton. Pinch by these labels and total particle count. State and derivatives already split, and sector weights are constant in t. Refining a measurement by these labels preserves the coarse law and increases Fisher information by conditional Jensen. J adds with the same weights by the block score equation. Discard zero-weight sectors.

In a sector with m paired B-type slots and n O,A slots let h count high C labels and j count A. Equal total requires Q Δj=−(Q−1)Δh. Changing h requires all R slots, m=Q,n=Q−1, with the two opposite extreme assignments. Such a sector has just one phase combination. Otherwise h,j are fixed. With at most two B-type slots, the only variable phase is a difference when h=1 and m=2. With just two species d=2 this one-direction property persists for every m since all phase coefficients sum to zero in fixed-h sectors. Measuring the spectral projections of the single directional SLD in each sector attains J there by the score equation. Hence G=0 for d=2, with arbitrary within-bundle measurements.

## BG2493C · PROVED · A quantitative obstruction
For two scores L_a,L_b of a normalized sector σ let F_i=tr σ L_i² and δ_i=F_i−I_ii. Stack the operators √E L_i √σ over effects E to obtain A_i, and replace L_i by the real classical score to obtain B_i. Integrals use effect densities against the trace measure. On support, zero effects can be omitted. The real Hilbert-Schmidt projection identity gives ‖A_i−B_i‖₂²=δ_i, ‖B_i‖₂²=I_ii by expanding the square. Since B_a*B_b=B_b*B_a, subtract this product in both orders, expanding A_a* A_b−B_a* B_b=(A_a−B_a)* A_b+B_a*(A_b−B_b). Trace norm duality and Hilbert-Schmidt Cauchy give
    ‖√σ [L_a,L_b] √σ‖₁² ≤ 4(F_a+F_b)(δ_a+δ_b).
This applies separately in every refined sector.

## BG2493D · PROVED · Matching survival powers
For d≥3 fix the first three rail types at 1,2,3 and all remaining types O,A. Select h=1,j=0. No critical exchange is possible by B. Write z=B₀², w=1/(2d+2), p₀ the single rail vacuum probability ≥w. Sector weight is exactly 3w³ η^(2Q+4) p₀^(R−3). At zero phases its normalized matrix is σ=((1−z)Id+z H)/3 with H all ones. Other points are diagonal conjugates. For D_i the ith coordinate projector put K_i=[D_i,H]. Derivative i z K_i/3 has SLD i c K_i with c=2z/(2+z), since HK_i+K_iH=3K_i. Here i multiplying a matrix denotes the imaginary unit. Thus F₁=F₂=4cz/3. The commutator of K₁,K₂ has six entries of modulus one. The trace norm in C is at least the Hilbert-Schmidt norm, hence at least √6 c²(1−z)/3 by minimum eigenvalue. C forces a sum deficit bounded below by a positive constant times z² uniformly for 0<z≤1/16. Weighting proves the lower bound.

For the upper bound measure every critical or single-direction sector optimally and ignore remaining sectors. Each remaining informative sector has m≥3 and 1≤h<m, hence both strings in any derivative contain at least 2Q+4 particles. Every derivative entry requires two B transitions. Applying the diagonal comparison of SP2492D restricted to these blocks bounds the lost trace by C(d,Q) η^(2Q+4) B₀⁴. Consequently
    G = Θ(η^(2Q+4) B₀⁴) for d≥3.
This upper construction is unrestricted within a bundle.

## BG2493E · PROVED · Statistical interpretation
The lower bound occurs entirely in contrasts since the three-label block ignores a common shift. Its deficit annihilates the common direction and the remaining deficits are positive semidefinite. Thus even compressed to contrasts the same order holds. Relative to transverse J the fractional trace cost is Θ(η²) at fixed d,Q. Adaptive separate readouts add conditional Fisher matrices because conditional scores have zero mean. Hence the contrast deficit persists per bundle even with known reference and arbitrarily many pilots. With unknown reference, take coordinates t and ψ separately as in SP2492D. For regular locally unbiased estimation the classical inverse Fisher inequality follows by projecting centered estimates on the classical scores. On contrasts the target is just projected t. For average signal information I, the inverse penalty dominates J⁻¹(J−I)J⁻¹ by diagonalizing J⁻¹ᐟ² I J⁻¹ᐟ² and using 1/x≥2−x. Thus the contrast covariance trace exceeds the local functional by at least the lower trace deficit divided by N J_t² for nonsingular designs. Singular designs missing a contrast cannot be locally unbiased there, and missing only the common direction permits the same argument on contrasts.

## BG2493F · NO-GO · Weak commutation as a readout test
SP2492D's vanishing mean commutators coexist with D's strict loss. Even passive readouts with adaptive choices between bundles therefore fail exact simultaneous equality for d≥3. This does not establish a matching passive upper bound on the deficit, collective attainability, or a gap for two species under passive control.

## BG2493G · NUMERICAL · Controls
[Exact rational checks](checks/control.py) test the score equation, Fisher factors, commutator and sector split. They do not test device realizability or priority.
