# Common charge noise

## Record check
[Design](DESIGN.md), [screen](bibliography/), [3010 B–E](../phase-3010-distributed-reference/LAW.md). Reopen 3010-7 by specifying the noise channel.

## RD3011A · CONDITIONAL · Channel
Use the parallel reference contract of 3010. After preparation and before erasure allow a random rotation exp(iX N) of total rail-one count N. Before decoding allow exp(iY N_surv) on survivors. These describe common energy splitting fluctuations integrated over storage time in units of ℏ and an analyzer phase offset. Allow correlated X,Y independent of phase, probe and erasures. Partial trace cancels the rotation on lost slots, so only δ+Z with Z=X+Y enters. No side information about Z. This model excludes errors within the preparation recursion.

## RD3011B · PROVED · Robust value
Let H be the closed convex hull of all allowed E exp(iZ), h its closest point to zero, a=|h| and R the noiseless optimal chord risk including erasures. The minimax unit phase risk equals

    2 − (2−R)a.

Indeed against uniform δ the shifted angle is uniform independently of Z. The complex mean score E exp(i(estimate−δ)) thus factors into the noise moment and the noiseless uniform score. The latter has modulus at most 1−R/2 by rotating the output and applying 3010B. Nature can mix laws to approach h since worst risk dominates every mixture average. Conversely 3010C gives real score 1−R/2 at every shifted angle. Subtract arg h from its output. Differentiating squared distance on every segment from h to z in H gives Re(z conjugate(h))≥a², proving attainment for a>0. At zero use a uniform random answer. This also works for a fixed erasure cap by the same uniform-subset converse and nonnegative conditional scores of 3010C.

## RD3011C · PROVED · Drift and memory
For unknown fixed |Z|≤b≤π/2 the endpoints average to cos b and every moment has real part at least cos b. For centered Gaussian Z with variance v the moment is exp(−v/2), by integrating the characteristic function derivative by parts to obtain f′(t)=−vt f(t), f(0)=1. Independent Gaussian stage variances add. For Brownian phase with increment variance 2D per second and other independent variance v0, the budget v≤s² requires 2Dτ+v0≤s² for storage τ. This prices collective diffusion without assuming a hardware D.

## RD3011D · NO-GO · Attribution
The pairs (δ,b) and (δ+2b,−b) give identical states for every parallel probe, even with loss flags. A reference alone cannot locate the source of a fixed offset for 0<b≤π/2. An imaginary mean can couple to graph bias, so the next comparison uses centered Gaussian errors only.

## RD3011E · NUMERICAL · Nominal transfer
Use independent reference and graph noise as in 3010E. With five percent independent erasures, replace the reference term there by B=2−(2−R)exp(−v/2). For v=s², the [replay](checks/control.py) brackets the rounded additive expression .001441−(22/7)²/502²+B using 1−x≤exp(−x)≤1−x+x²/2 for x=v/2≥0 by Taylor remainder. At s=6.16 mrad it is below .001603807. At 6.18 mrad it exceeds .001604. These post-exploration points bracket failure of this certificate alone.

## RD3011F · PROVED · Residual operations
If actual preparation and readout channels differ from the modeled ones by summed half diamond distances ε per station, telescope through the unchanged channel and contract trace distance under measurement. For either station the disk squared error ranges over [0,4], so the marginal risk increases by at most 4ε assuming local processing and unchanged graph data. At 6.16 mrad, ε=4×10⁻⁸ suffices by E. The first trial 5×10⁻⁸ failed the rounded test since .001603806320+ .000000200 exceeds .001604. This is a sufficient budget only.

## RD3011G · OPEN · Device
Determine whether a decoder restricted to available electron interactions can achieve the required score without demanding uniform channel accuracy on irrelevant inputs. No measured gate errors or timing data were supplied.
