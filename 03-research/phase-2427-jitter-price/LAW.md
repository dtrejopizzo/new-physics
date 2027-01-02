# Independent errors and the price of suppressing split events
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CR2426F](../phase-2426-composite-revival/LAW.md) beyond its two-pulse example. The path argument was added after design to handle fractional pulses.

## JP2427A · CONDITIONAL · Control class
Keep CR2426A loading, independent trials, phase selection and exact counts. In the symmetric pair and separated basis pulse j has integrated generator
    θ_j(1+δ_j)(r_j I + n_j·σ),   n_j=(±√(1−r_j²),0,r_j).
The antisymmetric pair generator is 2r_j θ_j(1+δ_j). Use m preassigned pulses, 0≤θ_j≤π and 0≤r_j≤1/2, with no intervening free gates except hopping sign choices. Errors are independent, centered, common to both coefficients within each pulse, supported on [−1/20,1/20], each of variance v>0. Define leakage ℓ as mean transition probability from symmetric separated to symmetric pair, equal by two-dimensional unitarity to the reverse probability. Define contrast as the absolute imaginary part of the averaged relative symmetric pair return amplitude against the antisymmetric phase (CR2426C). It is a property of this signed readout.

## JP2427B · PROVED · Purity loss
Start the symmetric block in its pair state with unit Bloch vector e_z. Let p_j be the averaged vector after j pulses. Independence means each new rotation average acts on p_(j−1). Write a_j for the length of its component perpendicular to n_j. Rotation about n_j through twice the random pulse angle gives
    |p_(j−1)|²−|p_j|² = a_j² (1−|E exp(2iθ_j δ_j)|²) ≥ (16/π²) v θ_j² a_j².
Indeed use an independent copy δ', write the parenthesis as E[1−cos(2θ_j(δ_j−δ'))], and apply 1−cos x≥2x²/π² for |x|≤π. Also |p_j−p_(j−1)|≤(21/10)θ_j a_j by chord length. The summed purity loss is ≤4ℓ because the final z component is 1−2ℓ.

For a full last pulse θ_m=π there is a stronger floor independent of m. Pull e_z backward through its averaged rotation. The resulting norm squared is at most 1−16v(1−r_m²)≤1−12v by the same computation. The input norm is at most one, hence ℓ≥(1−√(1−12v))/2≥3v. Increasing the depth of the full revival word alone cannot remove this floor.

## JP2427C · PROVED · Arbitrary fractional words
Let h be the contrast in A. If some p_j is at distance at least 1/4 from e_z then Σ θ_j a_j≥(1/4)/(21/10)=5/42. Otherwise every a_j≥√3/2−1/4>1/2. Subtract the antisymmetric phase generator from each block to form the relative propagator. Each resulting generator has norm ≤(21/20)(3/2)θ_j. A telescoping product against identity, using the unitary integral formula, gives h≤(63/40)Σ θ_j since the identity has real return amplitude. Hence in both cases Σ θ_j a_j≥5h/42 as h≤1. Cauchy and B yield
    ℓ ≥ (4/π²)(5/42)² v h²/m.
This is a control lower bound, not a minimax theorem for every detector with leakage. In particular it does not assume SN2425A's isotropic noise.

## JP2427D · PROVED · Matching construction
Divide one RV2407B revival with r=1/2 and fixed positive hopping into m equal areas. Commutativity replaces the scale error by its sample mean d, with E d²=v/m. Thus
    ℓ=(3/4) E sin²(πd),    3v/m ≤ ℓ ≤ 3π²v/(4m).
For any nonnegative area weights summing to one the same bounds hold with 1/m replaced by the squared weight sum. Equal weights minimize that sum. For the single revival the relative coefficient of CR2426C is
    c=(cos θ+i sin θ/2) exp(−iθ/2), θ=π(1+d).
Its imaginary part is cos(πd) cos(πd/2)+(sin(πd)/2) sin(πd/2), at least 1−5(π/20)²/8>0.98. The sign is reversed from the even-length word. Use +i exp(−2iφ) S in the five-phase filter. As in CR2426C, phase averaging removes the pair-split terms and the mean split coefficient is ℓ. No jitter label is required.

## JP2427E · PROVED · Statistical and time budget
For D from FM2424E choose m=max(1,ceil(3π² v √D/4)), using a variance upper bound if necessary. Then ℓ≤D^(−1/2), and CR2426D's argument-only reconstruction preserves joint minimax order min(1,U) under the same matched pilots. C proves order max(1,v√D) necessary for this particular leakage target at contrast bounded away from zero. It does not prove necessity for attaining the rate by other estimators.

For a raised cosine per segment of duration τ, the CR2426E bounds on angular frequency and slew divide by m. With fixed positive caps Ω and Λ a sufficient duration per segment is
    τ=max(2π·1.05/(mΩ), √(2π²·1.05/(mΛ)), τ_refresh).
Here τ_refresh is an assumed minimum segment duration for independent scale errors. Total duration is mτ excluding loading and readout. Nominal hopping and repulsion areas are constant. The construction does not supply the independent refresh mechanism or justify arbitrarily short correlation times.

## JP2427F · NO-GO · Slicing alone
With general centered bounded errors the same commuting schedule has E d²=Σ_ij w_i w_j Cov(δ_i,δ_j). A single shared offset of variance v gives ℓ≥3v at all m. This refutes improvement by mere subdivision without refreshing independent errors. It does not contradict the sign-changing common-error sequence of CR2426B.

## JP2427G · NUMERICAL · Controls
[Controls](checks/control.py) enumerate independent signs, rational trigonometric bounds and sufficient subdivision counts. No device data.
