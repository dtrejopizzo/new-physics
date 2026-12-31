# CLOSED · Pricing the geometry of the splitter

## Record check

[417-1](../phase-417-diameter-trimming/FINAL-MEMO.md) reopens for changed port geometry. [Search](bibliography/). Priority OPEN. The fractions, extension to eight jumps and converse for the design proxy were selected after inspecting bounds. No detector data were used.

## SPD1 · PROVED · Exact inverse sensitivity

Keep [PBT1–2](../phase-409-passive-band-tomography/FINAL-MEMO.md) for three separated continuum packets, same aperture, efficiency, thinning c=2/5 and port bins (5,3,1). Change the squared amplitudes, with port rows and band columns, to

    1   x   y
    0   u   z
    0   0   v       u=1−x, v=1−y−z.

Use positive square roots for the construction. Interior fractions are necessary for invertibility in this pattern by the triangular determinants below. Each column has unit norm. The occupied bands are disjoint so column mutual orthogonality at different energies is unnecessary. The argument for total acceptance ηc still holds. In [CBR1–2](../phase-410-causal-band-router/FINAL-MEMO.md) replace the column on each arc by its redesigned vector. The guard, kernel, norm bound one and intercolumn distance upper bound two are unchanged. Thus the same order-nine approximation with 198 sections, common delay 33T, maximum path 66T and clock allowance J=1/27000 has the same ε. The constant mixers must be redesigned. No bound on their fabrication tolerance is inferred.

Let A,B,C denote inverse squared sinc at π/5, 2π/5, π/3 respectively, with sinc(t)=sin(t)/t. The maximum squared Hilbert–Schmidt norm S of a retained nominal inverse column is the maximum of

    S₀ c² = 1 + 2A/x + 2B/y
    S₁ c² = (1+x²)/u² + 2C(1+y)/(uz)
    S₂ c² = [1+(z/u)²+(xz/u−y)²]/v²

after dividing each right side by c². Indeed the DC matrix above has inverse columns (1,0,0), (−x,1,0)/u and (xz/u−y,−z/u,1)/v. The first harmonic matrix has rows (√x,√(xy)) and (0,√(uz)), giving inverse squared column norms 1/x and (1+y)/(uz). The second harmonic is scalar √y. The PBT2 bin inversion contributes the inverse sinc and unit phases, with harmonic multiplicity two by Hermiticity. The norms remain identical with any known complex transmission phases by triangular inversion. DC inverse column sums are one so BRF1's trace calculation survives.

## SPD2 · PROVED · Global bracket within this family

For all such triangular designs S>112. The explicit choice (x,y,z)=(31/100,9/25,73/200) gives S<114. Thus its ratio to the infimum is below 57/56. This concerns worst column amplification, not minimax risk or all passive POVMs.

Here is the exhaustive interval argument implemented in the [check](checks/split.py). If S≤112 put K=112c². In each cell X≤x≤X+1/1000 use U=1−X. With lower enclosures A',B',C' define

    d=K−1−2A'/(X+1/1000),  e=K−(1+X²)/U².

Both must be positive by the first two constraints. Then y≥Y=2B'/d and z≥Z=2C'(1+Y)/(Ue). Necessarily Y+Z<1 and K(1−Y−Z)²≥1+(Z/U)² by the third constraint dropping a square. Every cell fails one of these necessary tests. For the upper certificate substitute the explicit fractions into SPD1. The code uses 3.14159<π<22/7 and monotone sinc (sin t−t cos t has positive derivative here), alternating Taylor truncations through powers eight and six for upper and lower sinc respectively. All retained terms decrease in magnitude. The exploratory exclusion test at 113 left a cell starting at .287 undecided.

## SPD3 · PROVED · Six to eight feedback resets

Use DTR2 with SPD1's new nominal inverse throughout, including the input to the selector. Its rounding analysis still applies because S<231. Keep the frozen-bias argument, private survivor draw and gain clipping. The [receipt](experiments/split.txt) uses rational upper bounds before rounding, N=100000, η≥.8, and the DTR3 squared distance allowance. The squared orbit risk is at most .086894 for six predictable jumps (34 blocks), .100425 for seven (40), and .113922 for eight (45 of length 2222). No binary promise is used. The marginal floor .125 from phase 414 includes constant paths. At nine the scanned certificate .127403 is inconclusive. The equal one-third design gives .125741 for eight, and the original one-sixth design .167056 for six even after sharpening its column estimate. These comparisons concern guarantees only.

## OPEN

A detector-level calculation still needs a click-to-state decoder with certified numerical errors, including phase-grid selection and physical projection. Independent loss, ideal excitation discrimination and phase-only feedback remain model assumptions. No comparison against all signal-subspace controls or hardware validation follows.
