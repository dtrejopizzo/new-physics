# CLOSED · A strictly necessary vacuum setting
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1502-4. Preserve the entire [1502](../phase-1502-common-experiment/FINAL-MEMO.md) experiment, including unknown isotropic bath weights after averaging, arbitrary common input phase, charge-sector resource preparation, protected ancillas, ideal spectral measurement and absolute survival loss. This is not a claim for independent orbital phases. The active face and numerical candidates were chosen after exploratory barrier optimization. All inequalities below use exact rational certificates.

## RA1503A · PROVED · A lower bound against adaptive allocation
Put T=.4 and t=T√g. For action k let P_kr(t) be its classical probability vector at bath charge r from 1502 B. Write P_k(w)=Σ w_r P_kr, suppressing t, and take a derivative in t with simultaneous bath velocity v of sum zero. Define

    J_k(w,v;t)=Σ_y [P'_k(w)+P_k(v)]_y² / P_k(w)_y.

Let C* be the limiting minimax risk times N for g. The 1502 C localized line bound gives C*≥25/max_k J_k(w,v;T) at any limiting witness with positive label probabilities, since dg/dt=5 there. In particular the line need not be feasible on a boundary face. Approach by interior weights and t<T first, localize at each interior point, and only then take the limit.

Use the exact decimal weights and velocities

    w=(0,0,0,.9864393724252646,.0135606275747354),
    v=(.06829997334024587,−.931936636008697,13.064550958646356,
       −11.047373572961721, minus the sum of the preceding four).

The [check](checks/) verifies positive label probabilities, both J₀ and J₂ below U=7.358550135914 and each other J below U−.37. Hence C*≥25/U. This is a feasible near-worst witness, not an exact uniqueness statement.

## RA1503B · PROVED · A uniform two-action certificate
Take λ₀=.0013446005624408734 and λ₂=1−λ₀. Let Y_k be the witness score [P'_k(w)+P_k(v)]/P_k(w) at T. At each t change Y₂ by subtracting Σ_{j=0}⁴ c_j(t) binom(Q,j), where Q=2−l+h is the measured output charge in 1502 B. Leave Y₀ unchanged. Call the adjusted arrays y_k. Choose c by the five linear conditions

    Σ_k λ_k P_kr(t)·y_k(t)=0   for every r.

These conditions cancel nuisance derivatives exactly. For a product bath with occupation p, the factorial moment of order j on action two is t^j times the elementary symmetric polynomial of degree j in (1+p,1+p,p,p), by the independent bit law for a fixed source word. The reference trace reduces to a mixture of such words with identical total law. These polynomials have distinct degrees and positive leading coefficients. Product-bath interpolation is invertible, so the five equations are nonsingular. In the uncorrected expectation the coefficient of p^i is divisible by t^i since bath dependence enters through tp, and total degree in t is at most four. Descending in i shows c_j is polynomial in t of degree at most 4−j.

With B=7.35855013591 define the five slacks

    G_r(t)=Σ_k λ_k [2 P'_kr·y_k − P_kr·(y_k squared entrywise)] − B(t/T)².

All have degree at most twelve. On t=T−z/500, 0≤z≤1, the certificate computes their exact degree-twelve Bernstein coefficients from thirteen equidistant values. The basis is independent by its increasing vanishing orders and sums to one with nonnegative terms. Every coefficient is positive. The first three charge rows have all coefficients above .02, and every row has coefficients of indices 1 through 12 above .0001. Derivatives in the code are exact centered five-point derivatives of quartics, not differences of noisy data. The interval covers the entire parameter range.

For any bath and any nuisance direction, applying u²/p≥2uy−py² componentwise and using cancellation gives

    Σ_k λ_k J_k ≥ B(t/T)² + Σ_r w_r G_r(t).

Since (dg/dt)²=25(t/T)², the allocation achieves C*≤25/B by the 1502 design argument. For clarity, one can use only these two actions even in initialization: action zero totals are binomial thinning of the bath, and action two raises their mean by 2t. Their two means identify t, then thinning inversion recovers the bath. Both actions receive positive proportions. The finite-cover and one-step construction of 1502 C therefore applies with this fixed allocation. Equivalently, at an interior point the centered adjusted scores have weighted second moment V and derivative pairing D with 2D−V≥B(t/T)² (centering can only reduce V). Scaling by (dg/dt)/D gives influence variance at most 25/B since D²≥V(2D−V). The same inequality keeps D away from zero on the boundary.

## RA1503C · PROVED · Necessity and scope
Together the rational endpoints give

    3.397408394078 < C* < 3.397408394081.

For the restricted experiment forbidding vacuum inputs, perturb v₃ upward by 10^−6 and v₄ downward by the same amount. At the witness the largest remaining information is J₂<B. This yields a strict lower bound above 25/B even with adaptive selection among all four nonzero charges. Thus the vacuum setting has operational value. The sign of the effect does not follow merely from small positive numerical optimizer weights.

For any fixed asymptotic allocation attaining cost ≤25/B, the average directional information at this witness must be at least B. The two opposite velocity perturbations give J₂ largest among nonzero actions and hence require

    .00134405 < λ₀ < .00134515.

Indeed the required crossing is (B−J₂)/(J₀−J₂), a lower or upper restriction according to the denominator sign. The original witness also forces λ₁+λ₃+λ₄ < 11·10^−12. This does not constrain every history of an adaptive design. The slack test further shows any sequence of asymptotically least-favourable parameters for the optimal local design has limsup mass on bath charges 0,1,2 ≤ (U−B)/.02, since the fixed allocation already provides the B bound plus this slack.

## Decision
A source-off aperture still sees the bath. It supplies information about a nuisance direction that the two-electron setting cannot entirely resolve at optimal cost. The protected common-phase price exceeds the clean price 3 by about 13.25 percent. Its separation from the best no-vacuum design is strict but the proof does not establish a large benefit. No exact real optimizer or finite-budget superiority of this allocation is claimed. Next test implementation of the resource spectral measurement with finite couplings and count the control cost before extrapolating to hardware. Priority and all global gates remain open.
