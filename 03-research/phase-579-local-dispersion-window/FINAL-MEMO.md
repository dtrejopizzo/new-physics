# CLOSED · A recorded exit screen protects the low band

## Record check

[578-1](../phase-578-scalar-entrance-screen/FINAL-MEMO.md) reopens with finite switched dispersion. [Search limits](bibliography/README.md). Radii, order and time hypotheses chosen after design. No priority claim.

## LDW1 · PROVED · Two directions of comparison

Keep SES1–3 on the signed line, h=Sg. Use the [OSL1](../phase-575-one-sided-localization/FINAL-MEMO.md) three-box taper m_R with plateau radius R=2·10¹⁷ and support radius 2R for charge and for the extra dispersion in [CPQ](../phase-572-charge-parity-query/FINAL-MEMO.md). During switched flight replace the doubled rail Hamiltonian by

    p(1+m_R)p/64 − 16m_R,   p=−i∂x.

The bounded potential and uniformly positive kinetic coefficient give a closed lower bounded form on H¹ by equivalence of shifted form norms. Its operator domain is H² since the distributional flux of any domain vector belongs to H¹ and the reciprocal coefficient is bounded Lipschitz. Conversely H² suffices by the product rule. Thus finite piecewise switching gives unitary propagation. Keep other controls unchanged.

Write W for this circuit and U for its global ideal, with records dilated. Require the [EAP2](../phase-576-entrance-aperture/FINAL-MEMO.md) analytic product budget 2·10¹² for **both** prefixes and reversed adjoint suffixes, total switched duration at most that much and integrated charge discrepancy coefficient ≤232π. Use common padded schedules. At exit before terminal apply the recorded multipliers M=m_R₀ and √(1−M²), R₀=2·10¹⁶. Count the second outcome as alarm.

Take K=50000, n=128. Smooth the indicator of |k|≤1.5K by n centered normalized boxes of width K/n to obtain χ. Differentiating distinct boxes gives weak derivative bounds (2n/K)^j through n. In fact for the transition of this construction the elementary box bound uses the factor two. Use 2n/K throughout.

For unit data supported in |x|≤B, after χ and any such ideal product V (allow extra SES2 free flight), the exterior norm beyond L of p^j Vχ applied to the data for j=0,1,2 is at most J^j T(B,L), where

    J=2K+1, r=n/(B+7·10¹⁵), T=2·3^n n!/(rL)^n.

Indeed on radius r around the cutoff support the analytic product grows by at most exp(7·10¹⁵r) by the quadratic phase estimate in EAP2. Cauchy on k^j V gives derivative order d bounded by J^j exp(7·10¹⁵r)d!/r^d. Leibniz with χ costs at most (1+2nr/K)^n<2. Data derivatives of order i cost B^i in L², hence a further sum bounded by exp(Br). Apply Plancherel to the nth spatial moment and use exp(n)<3^n.

Set D=2·10¹²+10⁶ and C=232π+D(16+(J²+6J/R)/64). Duhamel on the ideal bandlimited trajectory costs at most C T(B,R) because the kinetic discrepancy contains an exterior second derivative and a first derivative multiplied by m_R' of magnitude ≤6/R. All ideal test trajectories are H². The same argument works backwards with adjoints. Consequently

    ‖(W−U)χh‖ ≤ a=(π/2) C T(10¹⁵,R),
    ‖1_{|x|>R₀} Uχh‖ ≤ f=(π/2) T(10¹⁵,R₀),
    ‖Mχ(W−U)‖ ≤ b=C T(2R₀,R).

The first two integrate SES2 sources. The third tests arbitrary output vectors through M first in the adjoint direction. This avoids any derivative bound on unknown incident contamination.

## LDW2 · CONDITIONAL · Decision bounds

OSL1 and momentum diagonality of U give ‖χMWh−χUh‖≤δ=20n/(KR₀)+b+f. For z=MWh enlarge time to the full line with EAP3 accepted effect F. It commutes with χ and is bounded above by q=0.012 on |k|≥K since 132/K<q. Thus

    pass ≤ q + ⟨χz,(F−qI)χz⟩
         ≤ q + (1−q)‖P'h‖² + 2δ
         ≤ 1−0.988e + 2ℓ + 2δ.

Here the second line uses the ideal EAP3 guard on the input of U and the third uses SES1 with ‖P'h‖≤min(1,√(1−e)+ℓ). Neither screen is postselected.

On the SES3 clean branch the high remainder (1−χ)h costs c and replacing χh by the freely advanced packet after ideal evolution costs c. Compare both exit flags on Uχh to ideal transmission at cost ≤2f by exterior support. Hence transmitted-input error including exit flags is ≤2c+a+2f<0.000002. Entrance rejection still costs c² in probability. The SES3 clean ceiling remains below 5·10⁻⁷ under the same monitoring, timing and source assumptions. The [exact check](checks/window.py) gives [slack](experiments/window.txt) below 10⁻¹².

## OPEN

The switch plateau grew tenfold. The exit instrument is instantaneous and other rail rotations remain ideal. Can a finite pulse implement the exit decision while preserving the adjoint bound?
