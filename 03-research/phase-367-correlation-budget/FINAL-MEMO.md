# CLOSED · A sharp entropy price for the signal cut

## Record check

[GS search](bibliography/). Priority OPEN. The [finite grid](../phase-354-global-constellations/FINAL-MEMO.md) already controls approximation of a classical leakage score. An effective exact switch count is unnecessary for the following different upper bound. Unlike [ES1](../phase-078-environment-stability/FINAL-MEMO.md) the input itself may correlate signal and background. Unlike [RR1](../phase-071-recovery-risk/FINAL-MEMO.md) we specify the simulator. All logs are natural.

## CUB1 · PROVED · Sharp cut inequality

Take finitely many fermionic modes split as S and E. Put signal first in the occupation ordering. Assume an even state ρ. Use the doubled one-particle correlation matrix C of annihilators and creators (entries ⟨b_i† b_j⟩, grouped by region), with diagonal blocks A,D and cross block B. Positivity of squares and CAR give 0≤C≤1. Let Gρ be the even quasifree state matching C and define J(ρ)=S(Gρ)−S(ρ), where S on states denotes von Neumann entropy. Then

    Iρ(S:E) = I_Gρ(S:E) + J(ρ)−J(ρ_S)−J(ρ_E),
    I_Gρ(S:E) ≤ 2 log(2) ||B||₁.

Here I is the sum of marginal entropies less joint entropy. In the gauge-invariant case the bound is 4 log(2) times the nuclear norm of the undoubled cross block. Neither coefficient can be decreased uniformly.

Indeed in the normalized Majorana basis the correlation matrix is half the identity plus i times a real antisymmetric matrix. Orthogonal block reduction gives pairs of eigenvalues p,1−p. The transformed Majoranas still generate the full matrix algebra by the same CAR and invertibility. In their occupation basis take independent occupations of probabilities p, choosing each orientation accordingly. This gives the matching Gaussian by factorization of distinct mode monomials and CAR reduction of repeats, hence Wick and the same construction on restrictions. Its entropy is Tr h(C)/2 with h(x)=−x log x−(1−x)log(1−x). Dephasing ρ in that basis increases entropy by scalar concavity applied to the doubly stochastic squared overlaps of eigenbases. Classical subadditivity then bounds the diagonal entropy by the independent sum (nonnegative classical relative entropy by log x≤x−1). Thus J≥0. Evenness makes the restricted states the ordinary tensor marginals in this ordering since odd expectations vanish. Subtraction gives the first identity.

For a positive contraction C let C₀=A⊕D. The trace gap for f(x)=−x log x equals

    Tr[f(C₀)−f(C)] = ∫₀^∞ log(det(C₀+t)/det(C+t)) dt.

Integrate log(x+t) explicitly with primitive (x+t)log(x+t)−(x+t). Equal dimensions and traces cancel the upper endpoint and continuity handles zeros at the lower endpoint. The Schur determinant gives integrand Σ_j −log(1−s_j(X_t)²) for X_t=(A+t)^(−1/2) B (D+t)^(−1/2). For s=s_j(B) in descending order,

    s_j(X_t) ≤ s/(s+t).

To see this restrict the right test vector to (D+t)^(1/2) times the orthogonal complement of the first j−1 right singular vectors of B. In the original coordinates the norm quotient is the supremum over unit u,v (v in this complement) of

    z / sqrt((a+t)(d+t)),   z=|u*Bv|, a=u*Au, d=v*Dv.

Here z≤s and z≤√(ad) by block positivity. The denominator is at least √(ad)+t. The claimed singular value bound follows since the restricted subspace intersects the first j right singular directions of X_t. Integrating the majorant log((t+s)²/[t(t+2s)]) gives 2s log 2 by the same primitive. Apply again to 1−C and divide by two. For a single occupied orbital equally split between two modes the joint state is pure, each marginal has entropy log 2 and the doubled cross norm is one. This saturates the bound, including at singular spectrum.

## CUB2 · PROVED · Simulation over a continuous family

For each label θ (including nuisance parameters) compare ρ_θ with σ_θ=ρ_{θ,S}⊗τ_E for one fixed even reference τ. For N independent preparations conditional on θ, any common record and any reward in [0,1], the absolute score change is at most

    min(1, sqrt(N [2 log(2)||B_θ||₁ + J(ρ_θ) + D(ρ_{θ,E} || τ)] / 2)).

One can subtract both marginal J terms inside the bracket. D is quantum relative entropy, infinite for failed support inclusion. The bound covers arbitrary joint effects including adaptive processing of the copies. For independent nonidentical preparations sum the single-copy brackets in place of N times one. A calibration exposure also counts. This does not assume independent outcomes after processing.

Indeed D(ρ||σ)=Iρ+D(ρ_E||τ) by expanding the tensor logarithm, and relative entropy adds on products. For completeness let Δ be the joint state difference and X=σ+tΔ on the support of σ. The second derivative of Tr X log X for 0<t<1 is Σ |Δ_ij|²/L(x_i,x_j) in the moving eigenbasis, L the logarithmic mean. This follows by differentiating Tr X log X once to Tr Δ(1+log X) by trace cyclicity (local power series around a scalar larger than half the largest eigenvalue), then differentiating log via the integral of (1+s)⁻¹−(X+s)⁻¹ over positive s, giving the reciprocal divided mean. L≤(x_i+x_j)/2 by integrating weighted geometric means. Cauchy against sign Δ thus gives second derivative at least ||Δ||₁² since the weighted squared entries of sign Δ sum to at most Tr X=1 with arithmetic weights. Integrating with weight 1−t gives D≥||Δ||₁²/2 by endpoint continuity. Any reward effect changes by at most ||Δ||₁/2 by positive and negative parts. This proves the formula.

Average for a Bayes comparison or take the supremum over θ for a worst-case comparison. If a signal receiver can append τ independently and execute the same instrument, its optimal score trails the full optimum by at most this price. Arbitrary signal POVMs can simulate this by taking the τ expectation of each effect. A restricted passive architecture may lack that operation. For it add the positive part of the optimal simulated score minus the allowed benchmark score. The nuisance term cannot simply be dropped when the environment changes with θ.

## CUB3 · PROVED · Continuum and failure tests

Take separable one-particle spaces, a fixed signal plane of dimension k and the entire orthogonal complement in a bounded window. For even Gaussian families with common environment marginal, the same bound applies on the norm CAR algebra with the full doubled cross norm, at most k since rank≤2k and ||B||≤1/2 by compressing C−1/2. Indeed every finite environment compression decreases the nuclear norm (compress each rank-one singular term). Finite-mode effects approximate arbitrary CAR effects in norm by approximating their square roots with local polynomials and normalizing the squared products to contractions. This works on any fixed finite number of copies. For general even states use the supremum of finite-compression brackets, allowing infinity. No infinite-volume entropy subtraction is required.

For an undoubled chiral background F=Q P_F Q with time projection Q and energy projection P_F, let P≤Q project onto the fixed signal plane and take gauge-invariant covariances F+P H_θ P between zero and one. The price uses the singular values of (Q−P)FP, independent of the continuous modulation H_θ. Their squares are eigenvalues on P of

    P F² P − (P F P)² = P F P − (P F P)² − P P_F (1−Q) P_F P.

This follows by inserting Q=P+(Q−P). Thus discarding the last positive escape term can overprice the accessible correlation. The estimate covers arbitrary finite mode schedules in this aperture for fresh independent copies. For nonzero fixed cross norm it can become trivial at large N. Sharpness of the entropy coefficient does not imply sharp decision advantage.

## CUB4 · NO-GO · Covariance alone outside Wick

Take one signal and one environment occupation with probabilities [1+θ(−1)^(i+j)]/4 on i,j∈{0,1}, −1≤θ≤1. Both marginals are fixed uniform and B=0. Counting both gives parity Y with mean θ. For uniform θ and reward 1−(estimate−θ)²/4 with estimates in [−1,1], the posterior mean is Y/3 versus zero without the environment. Expected reward gain is 1/36 by the conditional squared-error identity. Embed in any two orthonormal compact-window modes with independent vacuum elsewhere. Thus no universal advantage bound vanishing at zero cross covariance survives even classical connected correlations. This is not a contextuality witness.

## OPEN

Test whether the excess over a physically matched passive benchmark can be bounded without free ancillary access and whether an information budget remains informative at 100000 shots. CUB2 is a bounded-reward result, not a pointwise Fisher bound. No gate closure.
