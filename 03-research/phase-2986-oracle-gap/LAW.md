# A fixed filter versus the best local parity readout
## Record check
[Design](DESIGN.md), [screen](bibliography/), [paid menu](../phase-2985-learned-parity/LAW.md), [tag](../phase-2984-parity-minor/LAW.md), [pulse](../phase-2983-overlap-speed/LAW.md). Reopen 2985-7. Use the even spatial drive to control the missing continuum directions. The menu comparison was added after the fixed-mode calculation.

## OG2986A · CONDITIONAL · Comparator
Use LT2985A. Let L(e) be the one-line transition parity for any normalized aperture mode, and M the supremum of its modulus. The oracle knows the channel and optimizes the two-line score modulus s M², where s=.997·.98³/(2√2). This includes different choices per identical line by factorization. It does not optimize all joint POVMs. Compare with the leading normalized sinc mode p at the true w and with one fixed mode p₀ at w=.5. All modes use the known unit spatial interval. No unknown parameter enters the fixed design.

## OG2986B · PROVED · Uniform rotation bound
Write a=π²(.6)²/36. On even functions the concentration operator is the integral from 0 to w of |c_t⟩⟨c_t| with c_t(x)=cos(πtx). The strictly positive sinc kernel on this interval permits p positive (taking absolute values improves the Rayleigh quotient unless the phase is constant). The weights ⟨c_t,p⟩ lie in [0,1]. Project λ₁p=∫c_t⟨c_t,p⟩dt perpendicular to p after replacing c_t by c_w plus its difference. The weight integral is at least λ₁ by the triangle inequality. Since ‖c_w−c_t‖≤π²(w²−t²)/(2√80) by the fourth moment of position, the perpendicular component of c_w is ≤π²w²/[3√80(1−a)]. Differentiating the eigenvector as in LT2985C and using gap ≥w(1−2a) gives speed below .31. Hence p₀ has projective sine distance ≤d=.031 from p, and a nearest menu member has distance ≤d/3.

## OG2986C · PROVED · Complement and cross terms
Let ρ bound the untagged overlap modulus. Throughout the three rectangles ρ=.30 suffices. Indeed .38<λ₁≤.6 by LP2978D, so the leading sharp factor is bounded by √(.24²+.09²) using its exact squared modulus. Add at most .024 smoothing and .007 dynamical error by OS2983E. At an exact zero set ρ=0 instead.
For a unit mode q perpendicular to p the incoming occupation is at most .06 by the trace tail. If q is even it is at most .046²: the trace off the constant in the even sector bounds the second even eigenvalue by min-max. Integrate the variance of c_t, bounded by π⁴t⁴/(4·180) as in LT2985C. Cauchy–Schwarz against the free bra gives |L(q)|≤ρ+2√⟨n_q⟩. Thus the odd ceiling is ρ+.49 and the even complement ceiling is ρ+.092. The parity quadratic form has no even-odd cross terms by reflection symmetry of the sea, aperture and drive, so the larger sector supremum suffices.
For an even q perpendicular to p absorb its relative phase into q. The mixed term in n_e for e=p cos t+q sin t is sin t cos t times X=a*(p)a(q)+a*(q)a(p). The sharp constant-angle regional phase has zero transition matrix element against X because the local density and sharp phase are diagonal in the occupation basis containing p. In the free bra ‖XΩ‖²=λ₁+(1−2λ₁)⟨n_q⟩≤.6 by Wick and the eigenmode property. The driven vector differs from this sharp reference by at most D/2+√(8wh), where D is τC of OS2983B and h is edge width. The smoothing term follows from twice the square root of the probability of an edge particle. Thus |⟨X⟩_transition|≤b=.775(D/2+√(8wh)). These estimates can be taken on the finite rings with their principal modes and passed to the limit as in PM2984C, using the limiting occupation bounds.

## OG2986D · PROVED · Regret and selection
Write l=|L(p)|≥l₀ from PM2984E. At distance d or less in the even sector the reverse triangle inequality gives modulus ≥l−f(d), f(d)=2d²+2bd. Conversely the even supremum is bounded by the largest eigenvalue of the real matrix with diagonal l,ρ+.092 and off-diagonal b by C. Thus M≤l+z where z is the larger of ρ+.49−l₀ and the nonnegative root of z(z+l₀−ρ−.092)=b². The fixed fraction of oracle gain is at least ((l₀−f(d))/(l₀+z))² by monotonicity.
For the paid bank LT2985D the selected gain is at least s(l−f(d/3))²−2√2·.029 with probability above .95. Its fraction is bounded below by dividing this expression at l₀ by s(l₀+z)²: the squared ratio increases with l and the subtracted penalty decreases. For the fixed mode use all 45000 known real references together and 55000 fresh targets. The LT2985D simultaneous estimate holds with M there equal to one and both tolerances .016.

## OG2986E · NUMERICAL · Matched certificates
[Rational replay](checks/control.py), [output](experiments/control.txt). Uniform bounds over each rectangle, rounded outward. Each design has its own confidence event. The fixed gain bound is deterministic. Radii and paid selection have coverage above .95.

| Pulse | Fixed gain fraction ≥ | Paid bank fraction ≥ | Fixed radius ≤ | Prior bank radius ≤ |
|---|---:|---:|---:|---:|
| Narrow | .9944 | .7021 | .180 | .324 |
| Intermediate | .7889 | .5210 | .225 | .408 |
| Slow | .5408 | .3059 | .307 | .580 |

The fixed mode at tuned zeros retains at least .9945, .8419 and .6233 respectively. Different lower bounds do not prove a ranking of realized gains. The fixed certificate also benefits from pooling real references instead of fitting three separate gains. No physical mode error is folded into these figures.

## OG2986F · NO-GO · Broken spatial prior
If a common unknown output unitary may arbitrarily permute aperture directions, even a perfectly rank-one transition at zero can have both singular vectors mapped into the orthogonal complement of any fixed finite menu. Every menu parity then vanishes while the optimum is unchanged by unitary invariance. This rules out extending the guarantee to unrestricted misalignment, not to a bounded fabrication tolerance.

## OG2986G · OPEN · Practical gate
Test whether the fixed mode can be synthesized with a causal bounded-slew detector and preserve the comparison at the same shot budget. The current analysis grants passive projections, known aperture and stable reference preparation. Independent priority remains open.
