# A finite response window for global phase readout
## Record check
[Design](DESIGN.md), [screen](bibliography/), [global risk and comparator](../phase-2225-global-phase-stream/LAW.md), [earlier distinction between drive and readout](../phase-005-detector-response/ELECTRONIC-TEST.md). The following engineering assumptions are explicit model inputs. The lengths, thresholds and slow-response test were selected during analysis.

## RA2226A · CONDITIONAL · Dynamics and measurement
Use GS2225A with cell duration Δ, one electron per cell in two parallel rails with common normalized temporal envelope of even intensity about the cell midpoint, supported in the cell and identical across cells. This replaces temporally separated orbital bumps by a rail encoding of the same qubit. Take a complex analyzer vector z satisfying

    τ dz/dt + z = min(t/(2Δ),1) exp(iωt),    z(0)=0,    ωΔ=π/32.

Here τ>0 is the pole time constant and the input is Lipschitz with speed at most 1/(2Δ)+ω. The convolution kernel is positive with integral at most one, so |z|≤1. The output slew obeys the same bound by convolution of the input derivative extended from rest. This is a finite slew and response model, not strict Fourier support.

At time t the sign effects on the rails are (I ± η(Re z X+Im z Y))/2 with independent efficiency η in [.97,1], constant across cells. One realization at the POVM level chooses an equatorial analyzer of angle arg z with probability |z| and otherwise a fair sign. Replace an independent lost detection by a fair sign. This requires a clocked trial with known empty readout and no cross-cell dead time. Integration against pulse intensity defines a positive normalized one-particle POVM. Different cells have disjoint support, and their number-preserving readouts commute on the one-electron-per-cell sector. Conditional independence given brightness assumes separate detector noise. This specification does not derive a dot or an electrical transfer function from microscopic transport.

## RA2226B · PROVED · Startup and contrast
For the perpetual tone the response is exp(iωt)/(1+iωτ). After integration its vector at each midpoint has the same common lag and contrast

    ρ = η ∫ cos(ωs) |f(s)|² ds / sqrt(1+(ωτ)²),

where s is measured from pulse center. Since |s|≤Δ/2, the integral is at least 1−(ωΔ)²/8. For τ≤2Δ this gives ρ≥.95 by [rational comparison](checks/control.py). The lag cancels in phase differences. After the first two cells the true response differs from the perpetual solution by at most 2 exp(−(t−2Δ)/τ). Discard 64 cells. Couple each subsequent sign to its perpetual counterpart given the same path. Each mismatch probability is at most exp(−31), so any event probability changes by at most 100000 exp(−31). No state reset is used.

## RA2226C · PROVED · Schedule and moving quadratures
Repeat 32 signal cells, d guard cells, 32 reference cells and d guard cells. Ignore guards even if they contain data. Charge every slot to the stationary path. A role selector may interpolate linearly between its two endpoints during the guard, with speed 1/(dΔ) in normalized selector units. Require stable endpoint preparations on active cells and no memory from discarded cells beyond the given path. The analyzer rotates continuously through guards. Use windows of eight cycles, stride two cycles, so length L=16(32+d), chunk c=L/4. Ignore leftovers. Each role contributes 256 signs. Form the sum of sign times unit midpoint direction u=(cos ωt,sin ωt) separately per role. Require both lengths at least h=96 and report the first qualifying direction difference, otherwise a uniform random angle.

On any complete 32-cell role run, Σ uuᵀ=16I by the geometric sum at twice the drive frequency. Hence over one role in a window Σ uuᵀ=mI with m=128. In steady operation, conditional on the path, the vector mean is ρ Σ B_i u_i u_iᵀ v, with v the true direction shifted by the common lag. Every unit projection has centered log moment bound m t²/2 by summing weighted sign variances under tilting as in GS2225D. Thus a fully bright window fails either length test with probability at most

    e = 2 exp(−(.95m−h)²/(2m)).

## RA2226D · PROVED · Interrupted rotations
With j transitions inside the window, each role's forward mean is nonnegative. Its perpendicular mean has absolute value at most jD with D=1/(2 sin(π/32)). Indeed a partial contiguous bright segment contributes at most D by summing the twice-angle exponential and multiplying by one half. Complete role runs contribute zero. In a run with k≥1 internal transitions there are at most k bright segments, including either endpoint. Thus their total count across interrupted runs is at most j.

For j≤6 the unconditional probability of j transitions is bounded by

    M_j = binom(L−1,j) Σ_i π_i (1/9000)^r (1/1000)^(j−r),

where π_0=.9, π_1=.1 and r=ceil(j/2) from dark, floor(j/2) from bright. Drop all stay factors. For seven or more use the first seven locations, yielding R=binom(L−1,7)/(9000³ 1000⁴). By the three projection tests per role in GS2225D, the probability of any accepted window with either direction off by at least π/4 is at most

    n [ R + 6 Σ_(j=0..6) M_j exp(−max(0,h−√2 jD)²/(4m)) ],

where n=floor((100000−64)/c)−3. The common lag drops out, so outside this event an accepted contrast has error below π/2.

## RA2226E · PROVED · Full risk
Use the five-weight recurrence of GS2225E on the remaining stationary chunks with the c and e above. It computes an upper bound U on no acceptance by selecting disjoint fully bright windows privately from the path. Add U/2 to the union bound in D and the startup cost in B. This counts the same 100000 cells as the ideal unrestricted single-cut lower bound .45(2x^49999−x^99999), x=8999/9000. Allowing perfect switching and access to all slots on the comparator side only strengthens the comparison.

## RA2226F · NO-GO · Slow pole for the fixed decoder
Take d=4 and τ≥100Δ. The perpetual amplitude is at most 1/(ωτ)<.102. In any fixed role window its mean vector has norm at most .102m by 0≤Σ B_i u_i u_iᵀ≤mI. Startup must now be bounded differently. Missing the perpetual initial value contributes at most exp(−t/τ)/(ωτ). The two-cell ramp correction contributes at most (2Δ/τ) exp(−(t−2Δ)/τ) thereafter by convolution. Over all cells starting at 64Δ or later, the sum of these magnitude bounds is at most 1/(ωΔ)+2<13. Indeed for a decreasing exponential its sample at a cell start is bounded by the preceding interval average, and pulse integration cannot increase the supremum. Thus the total mean norm per tested vector is below .102m+13.

Test 16 evenly spaced directions. A length h implies a projection at least h cos(π/16)>.98h. For one specified role, the probability any window qualifies is at most

    16 n exp(−(.98h−.102m−13)²/(2m)).

Consequently the uniform fallback alone forces failure above .4999 by the replay. A preliminary four-direction projection bound was vacuous and used an inappropriate fast-startup estimate. The argument here supersedes it. For a fixed single analyzer axis with no rotation at all, reflection about that axis preserves all sign laws. Choose reference along that axis and signal at ±π/2. The two contrasts are antipodal, so the common output law fails on at least one with probability at least half. Neither obstruction applies to all possible multiport or adaptive receivers.

## RA2226G · NUMERICAL · Response certificate
[Code](checks/control.py) and [integer endpoints](experiments/control.txt) follow GS2225F with 10^−22 outward rounding. The six entries after each guard count are bright rejection, no acquisition, seven-transition union, directional union, steady risk and total risk. The angle enclosure uses π/4=4 atan(1/5)−atan(1/239) (double-angle tangents 5/12 and 120/119 give tangent one after subtraction within the first quadrant), alternating series and sin x≥x−x³/6 on the small positive interval. √2<1.415. For τ≤2Δ the upper risks for d=4 and 5 are respectively below .002925 and .003222 against a lower bound above .003471. At d=6 the computed upper bound exceeds the comparator lower bound. That comparison is undecided. The slow-pole result does not locate an optimal cutoff.

## RA2226H · CONDITIONAL · Engineering interpretation
For an illustrative Δ=100 ps, the sufficient pole time is at most 200 ps, or a first-order amplitude-response 3 dB frequency at least 1/(2π × 200 ps), about 796 MHz. The rotating tone is 156.25 MHz, the d=5 guard lasts 500 ps, and sign registration still requires 100 ps slots over 10 microseconds. These are different specifications. This is a hypothetical scaling holding transition probabilities per cell fixed. No measured platform, thermal background, positive-energy embedding, dead-time model or patent priority is certified. The benchmark remains a coarse angular loss against a restricted schedule.
