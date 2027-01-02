# Connected rails with finite ramps
## Record check
[Design](DESIGN.md), [screen](bibliography/), [boxes](../phase-2972-coulomb-boxes/LAW.md), [encoder](../phase-2971-repulsive-encoder/LAW.md). Reopen 2972-7. The barrier now connects rails within each arm. The dimensionless geometry changes in physical scale. The first conservative b=.14 estimate gave only .0011. Tightening the same variance estimate to .125 after inspection suffices.

## TC2973A · CONDITIONAL · Connected confinement
Use CB2972 units but D=a/4, so kinetic coefficient ℏ²/(2mD²E)=2. Time is in ℏ/E. Each arm is one Dirichlet rectangular tube with transverse x,z widths L=.1 and x centers separated by 1. Its y interval is [0,√3+L]. The outer L at either end has zero potential, the middle has constant finite height 2(p²+100²), where p cot(pL)=−100 and π/2<pL<π (strict decrease and endpoint limits). Use one polarized electron per arm with the same wedge identification. Let H₀ be the two-particle kinetic plus barrier operator with the rectangular sine-series domain as in CB2972. Add f(t)V, V=inverse particle distance, 0≤V≤10/9. Bounded real perturbations preserve self-adjointness, and the interaction picture Dyson series converges on finite intervals by the bounded norm estimate. Assume ideal localized inputs and subsequent rail operations as in CB2972D. Interarm isolation and external walls remain ideal.

## TC2973B · PROVED · Localized inputs and residual
In y use sin(py) up to L followed by sin(pL) exp(−100s), s=y−L. Value and derivative match. Multiply the tail by a cutoff equal to one through s=.4, then 1−3w²+2w³ with w=(s−.4)/.2 up to s=.6, then zero. Normalize. Its normalization multiplier is ≤√20 since the sine integral is L/2−sin(2pL)/(4p). The function is in the operator domain by derivative matching. The reflected function has disjoint support. Their single-coordinate residual at 2p² is ≤2·5(150+200·8)exp(−40)<e=10⁻¹⁰ by cutoff derivative bounds and transition length below one. The actual connected one-body eigenvalues are simple in y by uniqueness from the left Dirichlet data and derivative. The localized input is not an exact stationary eigenfunction.
Take all four products φ_j with transverse ground factors, projection P and Q=I−P. Subtract the common approximate energy 2(2p²+4π²/L²) from H₀ to get K. Disjoint supports give ‖KP‖≤2e.

## TC2973C · PROVED · Resolvent gap and Coulomb variance
Insert Neumann cuts at both barrier faces in each y coordinate. Enlarging the form domain lowers eigenvalues by min-max. The two end pieces each have lowest squared frequency π²/(4L²), next 9π²/(4L²). The middle potential exceeds the latter times two. The fifth two-particle energy above the transverse ground therefore costs at least 2·(10/4)π²/L² (a transverse excitation costs an additional 2·3π²/L²). Thus λ₅(K)≥100π²>900. Adjoining any unit Q vector to P gives a five-dimensional trial space with maximum Rayleigh quotient ≤max(2e,⟨K⟩_Q)+2e by the off-diagonal norm. Hence QKQ≥900−2e as a form. Its self-adjoint compression follows by removing the bounded off-diagonal blocks.
Write μ_j=⟨V⟩_j. Relative to the nominal box centers the second moment of each y displacement is at most .05²+20∫₀^∞(.05+s)²exp(−200s)ds. The relative y second moment is at most four times this. Add four transverse variances from CB2972B. For separation vector R of length l=1 or 2 the absolute inverse-distance difference from 1/l is ≤|u|/.9 by the reverse triangle inequality. Thus ‖(V−1/l)φ_j‖≤b=1/8 by E. Both the mean deviation and standard deviation are bounded by b. Reflection and arm exchange give just two means μ_near, μ_far with Δ=μ_near−μ_far≥1/4. Disjoint support makes PVP diagonal.

## TC2973D · PROVED · Finite switching and leakage
Take linear rise and fall of duration one each with plateau π/(2Δ)−1 (positive since Δ≤10/9). Area π/(2Δ) gives diagonal phase contrast π modulo 2π after adding the two equal near phases and subtracting both far phases. Remove common and one-arm phases as in CB2972D. Duration T<8. The timing uses the geometry integrals, not the unknown input.
For each j set B=Q(K+f(V−μ_j))Q≥g=898 on Q and χ=−f B⁻¹ QVφ_j. The dressed path exp(−iμ_j∫f)(φ_j+χ) has the exact desired endpoints. Its derivative correction obeys ‖χ'‖≤|f'| b/g (1+(10/9)/g) by differentiating the bounded inverse, and ‖χ‖≤b/g. In the Schrödinger residual the Q forcing from fVφ_j cancels with Bχ. What remains besides the derivative is Kφ_j and P(K+fV)χ, of combined norm at most 2e+(2e+b)b/g since disjoint supports bound ‖QVP‖ by b. Duhamel on the two ramps and plateau, with total variation two, bounds the final error per column by

    2b/g (1+(10/9)/g) + 8(2e+(2e+b)b/g).

Errors need not be orthogonal. Multiply by two for the four-column operator norm by Cauchy–Schwarz. This includes tunneling through all orbitals with no fitted tunnel splitting.

## TC2973E · NUMERICAL · Joint margin
[Rational replay](checks/control.py), [output](experiments/control.txt). Positive exponential partial sums and 3<π<22/7 give full vector error below .00085. This leaves .00015 for other preparation trace distance and integrated bounded drive error under RE2971, including, for example, (10/9)∫|δf|. With the same lane, dump, noise and independence assumptions CB2972D thus transfers the .097 radius and joint rejection region. No physical units or empirical feasibility are inferred from the small ratio D/a.

## TC2973F · NO-GO · Insufficient dwell
For this projected phase prescription the invariant diagonal cross phase before wrapping is 2Δ∫f. If duration is below 9π/20 and 0≤f≤1, it cannot reach π even allowing arbitrary diagonal single-arm corrections. This is a restriction on the prescribed phase path, not a speed limit for general driven gates.

## TC2973G · OPEN · Calibration
The required area depends on an unmeasured geometry integral. Determine whether common static errors can be learned by the same trine protocol without requiring a separate high-precision phase calibration. External confinement, source resets and hardware efficiencies remain assumptions.
