# Physical-time derivative audit and fixed-port bracket
## Record check
[Screen](bibliography/), [source](../phase-2777-source-geometry/LAW.md), [lift](../phase-2790-covariant-capture/LAW.md), [risk](../phase-2788-capture-action/LAW.md). Reopen 2790-7. Error discovered during local Bernstein pricing. Transmission, numerical thresholds and proof budgets selected after inspection.

## PC2791A · CONDITIONAL · Price
Use the PR2789 single prebiased port with magnitude b=3.5, constant in the aperture and for at least .0001 on each side. Charge the combined exterior norm as there. Bound the full normalized Hamiltonian peak h throughout, allowing jumps. The bank is finite and passive. Use the PV2778 source, static calibration model and 100000 attempts, with ideal final readout. Threshold .002035. Price peak only, not Hamiltonian slew.

## PC2791B · RETRACTED · Derivative certificates
2027-01-01. In FP2774E and SG2777D the code multiplied local Bernstein differences by the degree but omitted the inverse subinterval length 16. The text of FP2774E specified the right operation. The OLD squared hull outputs 5440 and 389 were local-time bounds. Corrected replays 2774, 2777 and 2778 give 1392448 and 99544 respectively, unchanged value and statistical lines. Conservative coupling slew replacements are 2454 and 662 by the old inverse formula using 2361 and 640 before the cubic term. The independent endpoint test uses the shifted Legendre derivative n(n+1) at one, hence differences of magnitude 4n+6. Reflection gives the same norm at zero. Raw combined derivative exceeds 315. Gram largest eigenvalue is below 4 by the trace, and the initial inverse multiplier is √(.8/.2)=2. Thus 62 actually fails for the original signal construction. The tighter 241 certificate is withdrawn without relying on its falsity.

## PC2791C · PROVED · Propagation and repair
Withdraw the old physical tolerances in TB2781F, PT2782B–D,F, GC2783D, DT2784D–F, EE2785B–C,E–F, WT2787D–F, PR2789F and CC2790F. Identities and conditional risk arithmetic independent of those tolerances survive. Old downstream replays are historical conditional calculations only. In particular 169 GHz and 2 THz are not certified successful designs. No replacement for either overlap protocol here.

For the original signal use PT2782's warp with strip .00008 and derivative cap 808. The same integral gives coupling error below .00017. The corrected second derivative bound before warp is 2·22·16·640+6·640+18·662<470000 by Bernstein differencing and PT2782C. Command peak ≤20 and slew ≤1400000 suffice. Use normalized pole error .0000003 for PT2782 and the serial GC2783, or .00000007 for delayed WT2787. Products of derivative and pole error are smaller than in both prior error budgets, and the exponential widths do not increase. Thus the same transfer and risk bounds follow at these revised costs including WT2787 reset. The delayed 40 fs pole at T=2 ps now needs ±.00014 fs in this certificate. This is not experimental evidence. For PR2789 and CC2790 the new warped v gives a sufficient full peak below 1620 by CC2790F (808/.5+3.5²/4). Their geometric constructions stand.

## PC2791D · PROVED · Uniform exclusion
Suppose h≤.76. Write z=VB and c=b²/2. Then ||z'−cz||≤bh and ||z'||≤(c+1)b by contraction. Exterior integration on each .0001 strip gives endpoint norms below e=.0032. Write a=||z||₂. Subtract the linear endpoint interpolant of norm ≤e. Its derivative is orthogonal to the derivative of the residual. The Dirichlet sine expansion of each residual component bounds its derivative norm below by π times its norm. Integration of the cross term now gives

    b²h² ≥ π² max(a−e,0)²+c²a²−ce².

Hence a<.391. CA2788C–E with distance ≤.112a²+2al+l² imply risk above .002048 for all such receivers. An initial test with a=.395 was insufficient (floor .002013467); the smaller cutoff follows from the displayed estimate at .76.

## PC2791E · PROVED · Altered receiver
Keep the SG2777 plane but change transmission to .776, ratio t=.97 to the original .8. With exact rows and no exterior response, signed slope is at least .04835t by TB2781. Thinning both occupations gives second moment at most t²·.07856+t(1−t)·.1 by the original single-sector and trace bounds. PV2778C's 39600 targets, 50400 standards and 10000 monitors then give the upper risk in F. The trial at t=.96 failed this sufficient test (upper .002037346). The stronger reference retains .8 transmission and WT2787's exterior allowance.

## PC2791F · NUMERICAL · Physical-time enclosure
For z the attenuated row, v=W⁻¹z and g=W⁻¹(z'−cz) by CC2790B–D. Since j=−Re(v*g)/u at fixed b, the attainable squared peak density is ≤||g||²/(b²−||v||²). Apply ||W⁻¹||²≤1/(1−.776) and the .999 Gram floor. On each of 32 subintervals multiply degree-23 first differences by 23·32, elevate to degree 23 by the adjacent convex weights, then subtract c times the value coefficients. The convex hull bounds numerator and denominator separately. Raw coefficients are those of SG2777. Endpoint values vanish so the constant-port lift can start and stop with zero exterior response. The Hamiltonian may jump there, unlike the warped implementation.

The [exact replay](checks/control.py) gives [risk below .002011](experiments/control.txt) and peak below 308. This is a certified bracket (.76,308] for the peak needed to meet the design threshold in the sense of excluding all peaks ≤.76 and exhibiting one ≤308. It is not proof of an attained infimum or of an improvement over the true optimum of the old response.

## PC2791G · OPEN · Next obstacle
The steep endpoint derivative is real. Optimize the plane with physical derivative constraints before fitting the lift, and require continuous switching for any hardware claim. No macroscopic advantage or universal ceiling follows.
