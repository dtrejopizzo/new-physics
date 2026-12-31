# CLOSED · A finite resolution bracket for stationary electrons

## Record check

[304-2](../phase-304-noisy-scan/FINAL-MEMO.md) reopens at N=100000. [Search](bibliography/). Priority OPEN. Retain RES4's unit aperture I, band [−1,1], dimensionless L²(du) error and independent stationary gauge-invariant quasifree inputs. Occupations m lie in [0,1] with Lipschitz constant at most one inside the band. Assume unknown constant gain G≥.8, offset d≥0, d+G≤1 and known empty and filled control preparations. This is a specified gain floor, not an experimental measurement.

## FRS1 · PROVED · Two orthogonal capture modes

On I=[−1/2,1/2] normalize 1−4t² and t(1−4t²) separately to unit L² norm, obtaining e and o. Extend by zero. Their respective normalization multipliers are √(15/8) and √(105/2) by integration. They have bounded weak first derivatives with suprema at most four times the first multiplier and twice the second. The modes (e±i o)/√2 are orthogonal so their number projections commute by CAR. Use separate copies to avoid any joint readout assumption.

Write A=∫e, B=∫t o so A²=5/6 and B²=7/120. Put C=∫e cos(ut)/A and S=∫o sin(ut)/(uB) with continuous value at zero. Direct integration gives ∫t²e/A=1/20 and ∫t³o/B=3/28. Alternating Taylor bounds and |t|≤1/2 imply

    1−u²/40 ≤ C ≤ 1−u²/40+u⁴/1920,   1−u²/56 ≤ S ≤ 1.

Thus W=C²+(B/A)²u²S² satisfies 1≤W≤1+.023u² (for the upper bound use convexity of the squared upper polynomial in u² and its endpoint chord). Also 0≤1−CS≤3u²/70. With P and D the half-sum and half-difference of ideal count probabilities, Fourier expansion gives

    P=A²/(4π) ∫m W,     D=AB/(2π) ∫u m CS.

In particular |D|≤AB/6. Estimate the orthogonal linear projection α+βu of m by converting P,D to 2πP/A² and 3πD/(AB). The deterministic biases are at most .023/3 and (3/8)(3/70), respectively, since α=∫m/2, β=3∫u m/2 and |m(u)−m(−u)|≤1. The factor 3π applies to the half-difference. An exploratory variance estimate using half that factor was discarded.

## FRS2 · PROVED · Unresolved spectral tail

Let p_j be orthonormal Legendre polynomials and w=1−u². The polynomial operator −(w p')' is symmetric by integration by parts and triangular with leading eigenvalues j(j+1), hence diagonal on p_j. Thus p'_j/√(j(j+1)) for j≥1 are orthonormal in weight w. If b_j are the corresponding derivative coefficients of m', the squared residual beyond degree one is Σ_{j≥2} b_j²/[j(j+1)] by integration by parts and polynomial density. Bessel gives Σ b_j²≤4/3. The second derivative-basis function is proportional to u, so b₂²≤(∫w|u|)²/∫wu²=15/16. Therefore the squared tail is at most 1/9+5/64.

## FRS3 · CONDITIONAL · End-to-end count guarantee

Take n=36000 shots per mode and k=14000 per control. Denote empirical half-sum and half-difference by U,V and control frequencies by Z₀,Z₁. If Ĝ=Z₁−Z₀<.75 return the constant .5. Otherwise substitute (U−Z₀)/Ĝ and V/Ĝ for P,D in FRS1 and clip the final profile to [0,1].

The fallback probability is ≤exp(−k·.05²)=exp(−35) by the independent bounded range argument of SHC3 applied to two control means. Its squared loss is ≤.5. On the other event the two noise numerators, after subtracting the ideal moments times Ĝ, are centered before event restriction. Their unconditional variances are bounded by

    1/(8n)+1/(4k),    1/(8n)+(AB/6)²/(2k).

Indeed the first combines independent control errors with coefficients −(1−P),−P, the second with D,−D. Restricting the squared numerators only reduces their integrals. Divide root bounds by .75, apply the conversion factors and add the biases by the L² triangle inequality. The [exact check](checks/finite.py) weights their squares by 2 and 2/3, adds FRS2 and the fallback allowance, and obtains root mean squared L² loss below .453. Clipping cannot increase it. Expected L² loss is also below .453.

For comparison, even exact access to the whole temporal **mean density alone** gives worst expected error at least 1/√3. The two profiles .5±clip(u,−.5,.5) have identical integral and thus the same constant covariance diagonal, and half their L² separation is 1/√3 by integration. Apply the triangle inequality. This excludes neither temporal coincidence data nor energy-resolving strategies. With no data the exact radius is 1/√2 by the constant zero and one profiles and midpoint estimator.

## FRS4 · PROVED · Stronger obstruction even with collective access

Set v(−1)=0 and v'(u)=sign(sin(8 arccos u)). Then v is even with v(1)=0. Indeed the derivative is odd. For 0≤j≤5, integration by parts reduces ∫u^j v to a multiple of ∫u^(j+1) v'. Substitution u=cos θ turns the weight into a linear combination of sin(lθ) for 1≤l≤7. Each integrates to zero against sign(sin 8θ) on [0,π]: extend to the full period by odd reflection of both factors and use the shorter period π/4. Thus m±=.5±v share their first six moments. The piecewise linear check below gives |v|<.25.

Write M_j=∫u^j v. In the RES3 kernel expansion refine the trace norm bound for (x−y)^j to

    T_j=2^(−j) Σ_i binom(j,i)/√((2i+1)(2j−2i+1))

by using the actual monomial norms on I. Odd moments vanish. By RES4 the trace distance of 100000 copies is at most

    (100000/π)[ Σ_{j=6,8,...,14} |M_j|T_j/j! + 3/16! ] < .017.

Here T_j≤1 and |M_j|≤1 suffice for the tail. Integrate the alternating slopes on the positive half between 0, √(2−√2)/2, √2/2, √(2+√2)/2, 1. The program bounds square roots by integer squares at mesh 10⁻¹⁶. Each inner node error is below 10⁻¹⁵ by the square-root difference formula. Replacing the three nodes changes the derivative only on intervals of combined length ≤3·10⁻¹⁵ on the positive half, so the uniform function error from integrating back from 1 is ≤6·10⁻¹⁵. The program's 10⁻¹² slack covers both moment and squared-norm errors (the approximated endpoint values are strictly within .25 with margin above .01 by direct evaluation). It obtains ||v||₂>.1334. Hence even an arbitrary joint measurement has worst expected error above .131 by the common-mass inequality in RES4. [Receipt](experiments/finite.txt).

## OPEN

The .131 to .453 bracket is not tight. The two-mode result does not recover arbitrary pure wave packets or establish an advantage over all marginal and signal-subspace comparators. Quantify improvements from additional compatible modes and test common-response drift. Finite mode slew is specified, but a device-level implementation has not been derived.
