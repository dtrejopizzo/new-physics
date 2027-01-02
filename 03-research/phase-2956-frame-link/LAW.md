# A single oriented direction for the auxiliary probe
## Record check
[Design](DESIGN.md), [screen](bibliography/), [aligned eraser](../phase-2955-aligned-eraser/LAW.md). Reopen 2955-7. Replace known probe orientation by paid reference transmissions. Counts and tolerances selected analytically before data.

## FL2956A · CONDITIONAL · Which link
Keep AE2955A–C including the trusted local X eraser on pilots and targets, raw modulus ≥.998, detector standards and trusted local rotations. Only the separate probe path has unknown frame. At its output let u,v be the unknown orthogonal unit images of source X,Y. Neither the orientation nor the sign convention of the receiving coordinates needs to be known at the source. This allows reflected coordinate conventions without postulating a physical antiunitary channel. Require a common stable path. Send 498 additional independent standards with received Bloch vector Lb, L≥.99, angle(b,v)≤d=.05 radians. This requires a source-side oriented preparation. Replace the old 6000 positive probes by 3000 per nominal charge sign. Allow independent classical charge reversals with fixed rates e₊,e₋≤.002. Keep the auxiliary plus preparation and the fixed target interaction. Then N=99998, including 69498 auxiliary readings, no hidden extra target shots. Retain AE2955 reset and timing assumptions.

## FL2956B · PROVED · Estimating a direction
Condition on the good local detector calibration so any requested direction has the same contrast w≥.993 after randomization. Use 166 standards per receiving Cartesian axis. The vector H of empirical means has expectation wLb. Put n=H/‖H‖ with arbitrary unit default. For E=‖H−wLb‖/(wL), m=166 and ρ=.98≤wL, independence gives

    Pr(E>.7) ≤ 6 exp(−mρ²·.7²/6),
    E_mean[E²] ≤ 3/(mρ²),
    E_mean[E⁴] ≤ (15/m²+12/m³)/ρ⁴.

The tail follows from coordinate Hoeffding and a union bound. Each centered sign has variance ≤1 and fourth moment ≤4 by boundedness. Expanding an independent centered sum leaves m fourth moments and 3m(m−1) variance products. Sum the three coordinate fourth moments and six cross products. Thus the RMS of E² is ≤.025 and that of E is ≤.138.

## FL2956C · PROVED · Rejecting the offset
Measure every probe along n. The two conditional mean Bloch vectors are u cos χ ± v(1−2e_±) sin χ. The half difference of sample means Y therefore has expectation w a sin χ with a=(1−e₊−e₋) n·v and variance ≤1/6000. The common cosine component cancels even for unequal error rates. On E≤.7 the angle θ between n and b is acute with sin θ≤E by perpendicular projection, cos θ>.71. Thus a≥.996[.71(1−d²/2)−.7d]>.66 and

    1−a ≤ .004 + .59 E² + d E + d²/2.

Indeed 1−cos θ=sin²θ/(1+cos θ), and the additional projection loss is at most d sin θ+d²/2. The RMS of (1−a) times the good-link indicator is at most B=.004+.59·.025+d·.138+d²/2. The population cosine is separately determined by the target X mean divided by the pilot contrast. At population alignment n=b, the positive projection fixes the sign of sine, hence identifies χ modulo 2π even though the gain itself need not be identifiable.

## FL2956D · PROVED · Circular loss
Use the argument of (X,Y), where X is the original mean target eraser bit among successful pairs. Use a fixed default if count or norm is zero. Conditional on calibration and target count k>0 the ideal vector is w(cos χ,sin χ), and the measured vector has expected squared distance from it at most 1/k+1/6000+w²(1−a)². With k≥3600 and both centered sampling errors at most .35 the distance is ≤√2·.35+.34w<w. Thus circular error Δ is acute and w sin Δ is bounded by the distance by projection. Use Δ≤π sin Δ/2 here and Δ≤π otherwise. Chernoff for the count and Hoeffding for the two sample errors give exceptional allowance J=exp(−32000s/8)+4 exp(−3600·.35²/2). Integrating the squared bound on good events using the unconditional nonnegative second moments gives

    E_mean Δ² ≤ π² { [(inv(32000)+1/6000)/.993²+B²]/4
                      + J + Pr(E>.7 | good detector) + f + ε }.

Here s=.225, f is AE2955B's detector failure bound, ε includes all supplies. The smaller geometric constant relative to AE2955D results from the acute-angle proof, not a claim of improved hardware.

## FL2956E · PROVED · Matched decision
The added standards and signed probes are disk independent at the fixed χ=0 hard point. Their observations cannot improve the immediate Fisher ceiling there. The stored disk procedure and validation do not use the frame estimate. Consequently only the total supply and alarm allowances change for those tasks. Add .01 times the circular squared loss to the priced disk loss as in AE2955E. No independence of the estimators is assumed.

## FL2956F · NUMERICAL · Joint certificate
[Rational replay](checks/control.py), [output](experiments/control.txt). Conditional link failure <14 ppm. Circular MSE <.002997 rad². Stored combined upper <.000705 and immediate combined minimax lower >.000738. Validation size <.010012 and miss <.006246. The comparison requires the same auxiliary access on both sides. No physical calibration of L,d or preparation errors is asserted.

## FL2956G · NO-GO · Broken link
Allow the probe frame after standards to rotate by π about u. Reflect χ to −χ while leaving the standards unchanged. This sends v to −v and preserves both signed probe laws, the X eraser instrument and all references. At χ=π/2 the two parameter values are antipodal. As in AE2955G any estimate incurs worst circular squared error at least π²/4. More standards before an uncontrolled change do not help.
