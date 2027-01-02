# A bandwidth obstruction after the uncertain pole
## Record check
[Design](DESIGN.md), [screen](bibliography/), [raw obstruction](../phase-2857-clock-floor/LAW.md), [actuator](../phase-2851-filtered-drive/LAW.md), [uniform table](../phase-2854-uniform-clock/LAW.md). Reopen 2857-7 through a continuous test with bounded adjoint derivative. Exploratory scans selected half-cell spacing and order 64, including zero extension to the left. Only the final stencil is certified.

## FF2858A · CONDITIONAL · Delivered comparison
Take the same pre-gate bank class as CF2857A with global Euclidean peak 31. Compare the rounded UC2854 command u and gated bank through the same pole τ=(1+β)/500, |β|≤.0001, gain 1+α with |α|≤.000001, and shared translation. Use the ordinary integral of Euclidean delivered difference over the guard-inclusive clock. A tolerance of 16 millionths relaxes the spare additive budget (365 ppm minus the UC2854 bound, divided by 1.265). This is a sufficient-proof budget, not a necessary condition on statistical performance.

## FF2858B · PROVED · Cancellation bound
Put h=1/1280 and Ω=2700. A centered h-difference on globally bounded finite harmonic sums of angular frequencies at most Ω has sup norm multiplier at most 2 sin(Ωh/2). To see this, set a=π/(2Ω), c=h/(2a) in (0,1). On |x|≤π/2 expand sin(cx) by odd reflection and even reflection about π/2 in odd sine harmonics. Integration of the product of sines gives coefficient

    (4/π)(−1)^m c cos(cπ/2) / ((2m+1)²−c²).

The series converges absolutely and equals the function by [CF2857B](../phase-2857-clock-floor/LAW.md)'s uniqueness argument. Evaluating at π/2 sums the absolute coefficients to sin(cπ/2). At x=aω the multiplier 2i sin(ωh/2) is thus a combination of differences of opposite translates by (2m+1)a. The triangle inequality proves the bound for vector outputs regardless of coefficients. Each difference preserves spectral support, so iteration is valid.

## FF2858C · PROVED · Test
Let φ be the sum of triangular hats max(0,1−|t−t_j|/h) centered at t_j=−1/160+(j−24)h for j=0,…,64, weighted by (−1)^j binom(64,j)/binom(64,32). Its support lies strictly inside the unit-gain gate plateau. Linear interpolation gives |φ|≤1 and |φ'|≤2/h almost everywhere. Moving the 64 differences onto the bank b and integrating a single hat of area h gives

    ||∫φ b|| ≤ 31 h [2 sin(Ωh/2)]^64 / binom(64,32).

The bound uses the globally bounded ungated continuation, equal to the actual command throughout the test.

## FF2858D · PROVED · Pole transfer
Undo the common translation by translating the test within the guards. The delivered difference e satisfies τe'+e=(1+α)(u−b) on the plateau. Integration by parts against the compact continuous piecewise linear φ yields

    (1+α) ||∫φ(u−b)|| ≤ (1+2τ/h) ∫||e||.

Boundary terms vanish regardless of the earlier filter state. This controls the delivered difference directly without estimating a derivative of measured noise.

## FF2858E · NUMERICAL · Integration
The [script](checks/control.py) regenerates the quantized table and integrates hats over the first 22 cells. Negative grid indices see zero. In half-cell j the local cubic coordinate is (j+s)/2 for 0≤s≤1, j=0,1. Binomially expand its powers. The left and right hats integrate s^l with weights 1/((l+1)(l+2)) and 1/(l+2) respectively, then multiply by h. The rightmost hat ends at half-cell boundary 41 within the 44 computed. The sine upper polynomial through degree five follows from alternating terms at 2700/2560. The [last line](experiments/control.txt) gives target norm ≥214.982187 ppm, bank bound ≤32.898665 ppm and delivered integral ≥29.749691 ppm including worst gain and pole.

## FF2858F · NO-GO · Frequency
Thus angular radius 2700 or less fails the relaxed 16 ppm test uniformly over A. At T=47 ps the excluded range includes 9 THz. The former raw-command exclusion above 21 THz does not transfer by this proof. Neither exclusion prices every information-equivalent receiver.

## FF2858G · OPEN · Next decision
A generator discrepancy need not affect the captured rows. Test whether the passive bank admits a quantitative inverse from final capture rows to internal drive, or an explicit invisible perturbation. Keep the actual fixed input-output map and avoid identifying generator L¹ with statistical loss.
