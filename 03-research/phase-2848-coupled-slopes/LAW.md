# Full-ball recovery of the paid target
## Record check
[Screen](bibliography/), [leakage comparison](../phase-2847-leakage-risk/LAW.md), [guard test](../phase-2846-lossy-probes/LAW.md), [clock](../phase-2844-guard-clock/LAW.md), [moments](../phase-2842-polynomial-gain/LAW.md), [thermal source](../phase-2772-thermal-retention/LAW.md). Reopen 2847-7 with a common source derivative and a different fixed allocation. Coefficients, pads and split were selected after exploratory arithmetic. Some trial coefficients gave upper enclosures above target near the lower slope or the third normalized slope unit. Those inconclusive envelopes were not counterexamples. The final rule is independent of measured data beyond its five input totals.

## CS2848A · CONDITIONAL · Geometry
Keep GL2847A including the post-loss Hilbert–Schmidt radius g=.000365 about the ideal aperture map K and the same exterior cap for the rival. Let K'=K+E be the actual fixed map. Retain θ≤.01, common offset |z|≤.16, visibility .8≤v≤1, |x|≤.35. Allocate n=m=45000 targets and standards respectively, with m/2 of each sign at ±L, L=.8. Keep 10000 off shots. The PG2842 physical bounds before moment calculations depend on per-shot laws only.

## CS2848B · PROVED · Simultaneous endpoint control
Use the TR2772A accepted full-line orbitals U=[Lf₊,Lf₋]/√d, where in this formula L is the vacancy multiplier and d≥.99999 the common survival from LP2831. The incident rays are orthonormal by SG2777B, hence ||U||op≤1/√d. With Z=diag(1,−1), B=KU, the midpoint and half difference of the ideal accepted endpoint covariances are

    M=K F K* + B B*/2,    Y=B Z B*/2

for the common sea F. Use primes for the actual map. At each ideal endpoint the trace t is below .09 by TD2812F. Its single-sector probability is at least t−t²/2 and at most .060504/.99999 by PG2842 and reflection. Thus t<.063. It follows that ||B||HS≤√.126<.355, ||Y||₁≤.063 and the endpoint covariance trace-norm perturbation is at most (2√.063+g)g<.000184=h by product expansion. This also bounds ||M'−M||₁.

Crucially the common sea drops out of Y. Since ||EU||HS≤g/√d, expansion gives

    ||Y'−Y||₁ ≤ (.355+g/(2√d))g/√d < .000130=s.

This is an incident slope bound for the signed mean by trace duality with the signed counter matrix, also after label-independent rejection.

## CS2848C · PROVED · Mass slope
For two modes the nonzero signed mass is tr C−2 det C at each quasifree endpoint. Its half difference equals tr[(I−2 adj M)Y] by the quadratic determinant identity. Ideally this is zero by reflection. The actual midpoint is a contraction so ||I−2 adj M'||op≤1. For Hermitian two by two matrices adj is linear and swaps eigenvalues, preserving operator norm. Hence the actual absolute mass slope is at most s+2·.063h. The pilot mass difference is below 2L(s+2·.063h)<.000252, where L again denotes the command amplitude. Each mass lies between Q=.060214 and P=.060690 by the PG2842 intervals and h.

The minimum command slope is above b=.035025 by .03513−.8s. Its maximum is below a=.044008+s using GL2847's incident upper bound. The oriented pilot means have half sum below .0354 and gap below .0147 from 2a·.16+2h. Target mean modulus is below .023 by the ideal incident bound times .51 plus h. All signs and slopes refer to the common affine law, with zero on rejection.

## CS2848D · PROVED · Rule
Use PG2842B's A,S,T with q=.46 and the revised sample counts. Return the projection onto [−.35,.35] of

    (T−A) [28.18−.155u−.124u²+.00845u³],    u=1000(S−.03513).

The center .03513 is fixed even though the slope floor b changed. The [implementation](checks/control.py) takes raw signed sums for target, positive and negative pilots, then the two pilot nonzero counts. The scaled intercept error is bounded by 500q·.000252<.058.

## CS2848E · PROVED · Moment enclosure
Use PG2842C–E and GL2847C with the new inputs. A useful extra lower bound on Var N comes from the exact variance of each corrected pilot, p−μ²−2qμ(1−p)+q²p(1−p). Averaging and adding independent target noise gives

    Var N ≥ 10⁶[(Q−.023²)/n+(Q−.0354²−.00735²−2q·.0354+q²Q(1−P))/m] > 2.

This matters for negative coefficients of mixed moments. Centered single pilot contributions have modulus below .036 and variance below .00005 by the replay. For B the command slope, t=1000(B−.03513) lies in [−.105,9.01]. Set G to the new polynomial evaluated at t+W, H=BG−1. As in GL2847C expand the scaled error NG+1000xH+eG directly and charge both mixed terms with |e|≤.058. The resulting enclosure is uniform in the target, with no credit for final clipping.

## CS2848F · NUMERICAL · Full interval
The [output](experiments/control.txt) gives the interval endpoints and strict risk uppers in billionths. It covers 2327 nodes including ancestors with rational arithmetic. The maximum upper bound .002021337 is below .002028031. Against GL2847F's .002147799 lower bound the certified worst-risk saving exceeds 5.88 percent. The rival already had all 100000 trials with adaptive allocation, so balancing our trials requires no reduction of its budget. This is a guarantee for a different estimator and split, not a claim about the exact risk of the previous cubic.

## CS2848G · CONDITIONAL · Error allocation
Both devices of RA2845C lie in the ball. Identifying which is present is unnecessary for this accuracy claim. A separate sufficient example using GD2844D allows integrated capture Hamiltonian error 30 millionths, integrated error 7 millionths per routing layer and port L² error 28 millionths over the clock. Indeed 5.32+1.265(30+30·7+1.5·28)<365 in millionths. This example is an alternative allocation, not spare error to add after the discarded-mode fault. No compliance with the old guard, trial-wise drift tolerance, experimental feasibility or priority is inferred. Next attack the size and bandwidth of the capture bank rather than refining this risk margin.
