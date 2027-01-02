# Full-record information of separated envelope counters
## Record check
[Screen](bibliography/), [2779 F](../phase-2779-thermal-marginals/LAW.md), [2777 E](../phase-2777-source-geometry/LAW.md). Reopen 2779-7. The shape inequalities and extension from width .4 to [1/3,.4] follow after design.

## LC2780A · CONDITIONAL · Access
Keep PV2778A with θ≤1/85. On a local trial count two disjoint interval modes in the unit aperture. Each is a real envelope f of unit L² norm times the common carrier exp(−2πi·1.05t), up to a constant phase. No coherent combination between windows. Observe both bits with equal .8 transmission, including all four outcomes. Allow classical history and choice of the later gate after the earlier count. The trial source command precedes both. For each envelope require ||f||₁²≤.30 and, in distance u from the edge facing the other window, require

    Q(f)=∫∫ |f(u)f(v)|/[2π(u+v)] du dv ≤ .134.

For feedback the first gate must satisfy the conditions for every allowed continuation. We bound even shapes meeting these two inequalities without charging control limits. B verifies a nonempty physical subclass. The switched alternative is the unchanged SG2777 device.

## LC2780B · PROVED · Movable finite-response family
Use a symmetric tent of base width w in [1/3,.4] and height √(3/w). Its squared area is 3w/4. The facing-edge form equals the unmodulated absolute Hilbert cross entry between two mirrored touching tents. By LC2771D with spacing w/2, index difference two and normalization 3/w, it equals

    (176 log 2 −108 log 3)/(8π) < .134.

Use a separate register for each disjoint pulse. With normalized cumulative mass P before t, the scalar CP2770C control amplitude is b=√η f/√(1−η+ηP). On the rising half with fractional height x, b²=(3η/w)x²/(.2+.4x³) increases to 4/w. On the falling half the numerator decreases and denominator increases. Thus b²≤12. The amplitude derivative is √η f'/√(.2+.8P)−b³/2. On the rise its absolute value is at most max(36,12√12/2) since the terms oppose. On the fall the sum of magnitudes is at most 2√(4/w)/w+12√12/2<42. Carrier phase adds an orthogonal derivative of magnitude below 23. The two registers are disjoint even when supports touch, so the vector peak is below 3.5 and slew below 62 almost everywhere, H=0. Endpoint kinks are admitted. The mode's rms angular frequency about zero is √(12/w²+(2π·1.05)²)/T <13/T by Parseval. This prices finite response, not hard Fourier support. A strictly time-supported nonzero envelope cannot have compact Fourier support by analyticity.

## LC2780C · PROVED · Sea bounds independent of positions
On each mode the sharp sea has occupancy at least .5−1.05||f||₁²≥.185 by reflection of the unmodulated spectrum and its uniform amplitude bound. For separated intervals with gap g≥0 the absolute off-diagonal entry is bounded by the integral with denominator 2π(u+v+g) and absolute envelopes. Write the reciprocal as a Laplace integral of exp(−s(u+v+g)). Cauchy–Schwarz in s bounds this by √(Q₁Q₂), even for g=0 by positive convergence. Thus for the thermal sea matrix A the diagonal floor is a=.185−b₀ and cross ceiling c=.134+b₀, with b₀=4πθ²/√6 from TR2772B. The symbol b₀ here denotes bath error, not coupling amplitude.

## LC2780D · PROVED · Four probabilities and slopes
In each endpoint state the unattenuated compression is A+uu*, a positive contraction. The double probability is at least η²(a²−c²) by determinant monotonicity. A specified single probability is at least η(1−η)a since the determinant is at most either diagonal times the other, and the empty probability is at least (1−η)². These floors survive mixing.

At zero temperature the two projected signal columns after demodulation are real. The endpoint rank-one difference Δ₀ has zero diagonal and off-diagonal magnitude at most the sharp contrast norm .1111 from SG2777C. At temperature θ its difference Δ obeys ||Δ−Δ₀||₁≤4s in trace norm: each outer-product change costs ≤2s by telescoping with vectors of norm ≤1 and displacement ≤s in SG2777E. For actual coherence y the two single-bit means therefore have derivatives bounded by h=2ηs. The derivative of the double probability is η² tr(adj(A)Δ)/2 by the rank-one determinant identity applied separately at the endpoints. Since ||adj(A)||≤1 its magnitude is bounded by j=η²(.1111c+4s), allowing slack. The exclusive singles have slopes at most j+h, the empty word at most j+2h. The midpoint covariance determinant is never substituted for the mixed probability.

## LC2780E · NUMERICAL · Uniform information
The [replay](checks/control.py) uses rational atanh tails for logs, the Machin π lower bound of 2769 and the exponential upper envelope of 2777. For every actual coherence allowed by the contract,

    I_y ≤ j²/[η²(a²−c²)] + 2(j+h)²/[η(1−η)a] + (j+2h)²/(1−η)².

The [outward result](experiments/control.txt) is below .018069 through 1/85 and .017608 through .01. Heralding only reduces this upper bound. In a feedback tree each leaf is the joint effect for the full pair on its branch because disjoint occupation measurements commute and the first operation acts only on its own mode. The four terms above are leafwise bounds, so different continuations for the two first-bit values are covered. No phase information is assumed absent from coincidences.

## LC2780F · PROVED · Paid consequence
In the PV2778E bias path each command has slope magnitude .4 or zero. The above y information is below .019, smaller than the signal-plane budget J used there. Thus the same conditional increment bound applies when the comparator can choose at each trial among these complete time records, TM2779 marginal draws and ideal signal-plane access. Independent copies and parameter-independent scheduling preserve the same integration-by-parts risk floor. At θ≤.01 it remains above .002044 against switched risk below .001931 with 10000 monitoring attempts. With no monitoring requirement the wider interval through 1/85 retains the .001816 versus .001747 separation.

## LC2780G · OPEN · Boundary
Complex envelopes with independent detunings need not have blind sharp diagonals. Overlapping modes, unrestricted coherent mixing and time-resolved many-body current detection are not covered. Neither a real detector transfer function nor a measured switching error was supplied. Next bound the switched protocol's tolerance to calibrated transfer errors before using the risk margin to assess hardware.
