# CLOSED · A finite control region for one thermal line

## Record check

[Single line](../phase-201-single-sea-test/FINAL-MEMO.md), [inverse loading](../phase-200-occupied-line-loader/FINAL-MEMO.md), [compact modes](../phase-198-compact-sea-witness/FINAL-MEMO.md), [sources](bibliography/). Route 201-1 reopens with finite bandwidth, temperature and imperfect coherent preparation. Priority OPEN.

## FST1 · PROVED · Smooth compact control

Measure time in W units. Replace the real mode by f=√(8/3) sin²(πx) on [0,1], zero elsewhere. Its norm is one by integration and its zero extension is H² since both f and its derivative vanish at the ends. As in CSW1 use Jf, but taper by a half cosine (1+cos(πy/4))/2 at distance y in [0,4] beyond each end of [−4,5]. The normalized partner g remains orthogonal by reflection and the same tail proof gives normalization divisor at least ν=1−2/36. Thus the modes u,v have the SST1 zero-temperature defect bound. Both are supported in [−8,9].

Here ||f'||₂=2π/√3<4 and ||f''||₂=4π²/√3<24, also true for Jf. The whole-line bound sup |h|²≤||h||₂ ||h'||₂ gives sup |Jf|≤2 and sup |f'|, sup |(Jf)'|≤10. Consequently for the OLL1 row column R, sup ||R||²≤8/3+4/ν²<8 and sup ||R'||²≤100+((10+π·2/8)/ν)²<256. Thus ||b||<29 and ||b'||<13000 by the OLL2 derivative identity. Both vanish at the endpoints by the taper and H² regularity before tapering.

For independent componentwise first-order responses b'=1000(d−b) the precomputed command d=b+b'/1000 has norm below 42 and produces the prescribed b exactly from zero. Physical pole angular rate is 1000/W, physical peak command below 42/√W and output slew below 13000/W^(3/2). This prices one pole and the output derivative, not a brick-wall filter, bounded command derivative or measured electronics.

## FST2 · PROVED · Thermal defects

Use a stationary quasifree line with dimensionless angular frequency ξ relative to the edge and occupation 1/(1+exp(B ξ)), B=ℏ/(k_B Θ W)≥3000. For either normalized mode, the squared unitary Fourier transform is bounded by 17/(2π) by Cauchy–Schwarz on its support. The absolute occupation shift is at most 17/(π B) since the absolute Fermi-step difference is bounded by exp(−B|ξ|). The loaded defect bound can therefore be enlarged to p=0.0325+17/9000. The determinant argument of SST2 needs only these diagonal bounds. In particular it does not assume the two modes diagonalize the thermal covariance.

## FST3 · CONDITIONAL · Gate errors without diagonal score effects

Keep SST3 with the changed loader, 10000 trials and threshold 0.55. Permit each total charge gate angle to differ from π by at most 0.01 radians, with a fixed external error trajectory independent of settings and inputs. Keep both transmissions at 0.99. The two null bounds concern the post-preparation source and local analysis and do not use the gate calibration.

For λ=0.045 let M_i be the positive operator on loaded pair i giving the conditional moment of exp(−λ T_i) after averaging its independent settings and local ancillas. Its spectrum lies between exp(−λ) and exp(λ). Let M_i⁰ denote the ideal gate version. Immediately after the gate the moment observable has the same spectral bounds by unitality of adjoint measurement maps. Subtracting cosh(λ) I leaves norm at most sinh(λ). The gate error unitary, modulo global phase, differs from identity by at most 0.01/2 since the generator n_A1 n_B1 is a projection. Conjugating and then compressing gives

    ||M_i−M_i⁰|| ≤ 0.01 sinh(λ),
    M_i ≤ exp(0.01 λ/(1−2λ)) M_i⁰,

using 1+x≤exp(x) and exp(λ)sinh(λ)≤λ/(1−2λ) by the power series. No commutation with the ideal score is used.

For a sharp tail estimate handle the occupation defect event carefully. Let P be the diagonal projection onto strings satisfying both SST2 defect limits and let ρ be the joint loaded state. The rejection-failure effect E is positive and ≤I. On P the exponential Markov operator bound is

    P E P ≤ exp(λ n·0.55) P (⊗ M_i) P.

Indeed each record is weighted by the scalar exponential majorant of its failure indicator. Local settings and operations give the tensor product even on entangled inputs. Positive tensor order permits replacing all factors by their ideal versions with the displayed penalty. The ideal product is diagonal by SST1. On good strings the ideal mean is at least m=0.707·0.99²·0.88 and the bounded-score argument gives norm at most exp(n(−λm+λ²/2)) before the threshold and penalty. Since m−0.55−0.01/(1−2λ)>λ, the good compression has norm at most exp(−nλ²/2).

The actual state need not commute with P. Write δ=tr ρ(I−P). Applying the Hilbert–Schmidt triangle inequality to E^(1/2)ρ^(1/2) split by P gives miss probability at most

    (exp(−nλ²/4)+√δ)².

This square-root cross term is required for a coherent thermal state. The [check](checks/slew.py) prices it with the determinant tail and rational upper roots. The [receipt](experiments/slew.txt) gives miss probability below 0.000041. The preliminary additive tail calculation was replaced before certification because the imperfect effect can connect the two subspaces. The false issue bound stays below four millionths by SST3. This is a specified Markov interface and independent setting design, not experimental validation. Remaining dependencies include finite-temperature preparation of A, gate isolation, time of flight, peak electronics and locality.
