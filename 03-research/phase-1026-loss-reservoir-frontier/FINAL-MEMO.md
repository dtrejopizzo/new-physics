# CLOSED · Transmission alone does not set the phase frontier

## Record check

[1025](../phase-1025-rms-aperture-frontier/FINAL-MEMO.md) route 1025-2 reopens under attenuation. [1024](../phase-1024-complex-aperture-information/FINAL-MEMO.md) supplies the spectral swap proof. [Design](DESIGN.md), [search](bibliography/), [checks](checks/loss.py), [receipt](experiments/loss.txt). The affine reservoir family and the equal-transmission comparison were fixed during analysis. Priority OPEN.

## LRF1 · PROVED · Lossy local experiment

Keep CSP1 and CAI1 notation. Before analysis mix each aperture mode with its independent-of-source bath counterpart by the same passive two-port rotation of intensity transmission η. The bath is gauge-invariant quasifree with arbitrary aperture covariance E between zero and identity, possibly correlated across modes. Independently mix the memory with vacuum at transmission μ. Discard both unused outputs without heralding. Assume known μ,η in [c₀,1] for fixed c₀>0 and fresh independent uses. A common phase offset remains unknown. This describes loss before readout. Equal vacuum losses commute through any passive analyzer by invariance of joint vacuum, so equal inefficient output counters without dark counts are included for passive readout.

Put u=μm, A₀=ηA+(1−η)E, γ²=μηmn. At zero phase the retained covariance is

    C = [[u, γv*], [γv, A₀+ηnvv*]].

Indeed the input is a product of even quasifree states with block diagonal covariance (mixed moments factor by the determinant expansion). Linear rotation and restriction preserve the determinant moments. The phase remains a memory rotation in this reduced model.

For one unit mode g let r=|⟨g,v⟩|², y=⟨g,A₀g⟩+ηnr. Double occupation is uy−γ²r. Subtracting it from each marginal gives one-charge weights with sum

    w=⟨g,Bg⟩+ηnr,      B=uI+(1−2u)A₀.

The coherence modulus is γ√r. Thus for any preset class of admissible modes the optimal per-copy information in the retained pair is

    J=4γ² H/(1+ηnH),    H=sup |⟨g,v⟩|²/⟨g,Bg⟩.

This follows from CSP1 quadrature and monotonicity. For all modes H=⟨v,B⁻¹v⟩ with optimizer proportional to B⁻¹v. Indeed B≥min(u,1−u)I≥nI eventually. This formula requires no joint diagonalization of A and E.

## LRF2 · PROVED · Full aperture and paid calibration

Uniformly over the stated channels the full accessible leading information is 4γ²⟨v,B⁻¹v⟩. To prove the upper bound, compress to any finite bank and use CAI2 with memory spectral random variable X of C, mean u and variance σ²=γ²||v_bank||². Denote full-port variance scale by V=γ²||v||², of order n b² by CAI1. In particular V/n^k tends to zero for every fixed k. For independent spectral draws X,Y write d(x,y)=x+y−2xy. The swap formula is twice the expectation of (X−Y)²/d(X,Y), assigning zero at common singular endpoints.

Split at |X−u|≤n². In the core pair d differs from d(u,u)≥n by at most 2n². The integrated squared difference there is bounded by twice the core second moment about u. For one tail and one core, d(X,Y)≥(1−n)d(X,u) when Y is core since d(X,u)≥n. Integrating the numerator over all Y gives (X−u)²+σ²≤(X−u)²(1+V/n⁴) for tail X. The two-tail contribution is at most 2(V/n⁴)²=o(V) by d≥|X−Y|. Hence the information is at most

    4(1+o(1)) E[(X−u)²/d(X,u)] + o(V).

The expectation is the inverse form of uI+(1−2u)C on (0,γv_bank). Replacing C by diag(u,A₀) costs O(√V+n||v||²)=o(n) in operator norm, while the replacement denominator is ≥nI. Inverse order and the restricted Rayleigh supremum bound the expectation by (1+o(1))γ²H_full. Since B≤I this absorbs the additive error. CAI2 bounded-column approximation and directional product additivity extend the bound to arbitrary collective aperture records, including noncommuting bath covariances. Conversely nH_full≤||v||²=o(1), so LRF1 attains the leading bound.

For balanced total sample N with NJ diverging the minimax squared chord risk is asymptotic to 4/(NJ), both for full access and for the separately optimized single-mode RMS experiment. In the latter comparison only the retained pair on each copy may be processed. CSP3 periodic integration applies to the product direction and CAI3 rare-event quadrature works unchanged because Z still has second moment w and J≤w. This prices the phase offset. It assumes known channel parameters and waveform, not blind bath estimation.

## LRF3 · PROVED · Joint vacancy and bandwidth law

Take E=ρA+τI, ρ,τ≥0, ρ+τ≤1. These are covariance parameters, not a classical mixture of many-body states. Set

    d₀=η+(1−η)ρ,   ℓ=(1−η)(1−ρ−τ),
    z=1−u+(2u−1)ℓ,    k=(2u−1)d₀.

Then B=zI+k(I−A). For unrestricted capture the constant-profile quotient equals ∫₀¹ dx/(z+kx), i.e. log((z+k)/z)/k or 1/z for k=0 by the uniform interval measure. Replacing 1 by v/b costs at most 1/(8L√n) in the square root of this quotient, uniformly even under the RAF1 RMS cap.

If z tends to zero, u tends to one and ℓ tends to zero. Indeed z=uℓ+(1−u)(1−ℓ) with u bounded below. Then k is bounded away from zero. For D and L diverging,

    J_D ∼ (2/π) e L (μη/k) min(log(k/z), πD/2).

To see this, factor k and apply RAF1–2 with auxiliary n'=z/(k+2z), so zI+k(I−A) is k+2z times the RAF denominator at n'. The constant-profile proof uses only n' and D. The actual packet still uses n and b. The two logarithms differ by o(1). Fixed D instead gives the finite constant F(D,0) in place of the minimum. If z is bounded below, B has a uniform positive floor (its other endpoint is ≥min(u,1−u) and for k<0 directly ≥u). As D diverges the unrestricted integral is recovered uniformly: the normalized inverse images of 1 form a compact set by continuity on the compact parameter closure with positive floor. Approximate a finite net by normalized compactly supported smooth modes and take the largest required derivative bound. At fixed D the optimum stays of order eL by testing the first sine mode and using the floor.

## LRF4 · PROVED · Equal transmission stress test

Set μ=1, η=4/5 and take D/log L above 2/π in the limit. In units of (2/π)eL the leading information is

* Empty bath E=0 — log 5, since z tends to 1/5 and k to 4/5.
* Matched sharp sea E=A — (4/5) log L, since z=n and k tends to one.
* Filled aperture E=I — log L, since z=n and k tends to 4/5.

The last case is a mathematical control with no finite bath energy claim. For any fixed μ<1 the memory vacancy alone instead imposes a positive floor even for a matched bath. For μ=η=4/5 with vacuum replacements, z tends to 8/25 and k to 12/25. Consequently equal 80 percent counter efficiency cannot retain the growing gain in this passive experiment. This is not a statement about an upstream matched channel with ideal counters. Nor does losing the growing factor imply zero phase information.

Next test a finite-temperature Fermi replacement rather than an affine covariance. The decisive missing estimate concerns its vacancy form on the optimizing modes. This result does not establish a hardware advantage within 100000 trials or a universal ceiling.
