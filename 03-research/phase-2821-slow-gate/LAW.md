# Independent gate pole
## Record check
[Screen](bibliography/), [2820 B–F](../phase-2820-exterior-ramps/LAW.md), [2819 D](../phase-2819-port-shutter/LAW.md), [2815 B](../phase-2815-drive-table/LAW.md). Reopen 2820-7 by changing the gate time constant alone. Parameter choices are design examples, with no optimality claim.

## SG2821A · CONDITIONAL · Contract
Keep ER2820A with internal pole τ=1/96 and all errors unchanged. Replace the scalar time constant by γ in aperture units. Impose separate dimensionless absolute command and slope caps 31 and 2482 on this channel, including negative closing commands. These are model choices. Require absolutely continuous nominal opening from zero inside the preceding guard, 0≤F≤b=3.5, F=b on [0,1]. Test combined guard norm ≤6.5 ppm and paid risk ≤.002028031. The command is F+γF'. No new gain uncertainty.

## SG2821B · PROVED · Plateau
With relative gate error ρ in [0,h], h=10⁻⁵, the actual response is (F+ρH F)/(1+ρ) by substitution, H the causal unit-gain exponential filter of time γ(1+ρ) from rest. Throughout the plateau
0≤b−C(t)≤bh exp(−t/g), g=γ(1+h), and C≥b/(1+h).
Indeed the filtered deficit starts at most b and decays exponentially. For the monotone opening used below C≤F before zero. After one use only C≤b.

## SG2821C · PROVED · Energy-weighted lag
Launch a unit bright vector at zero with no further input. For the actual trajectory x the energy identity gives ∫ C²|x₃|²≤1 by skew symmetry of the internal drive. Compare with the same perturbed internal drive and constant b on [0,1]. Its backward dark-output bright column has norm ≤.4+10⁻⁸+D<.401 by PS2819D and Duhamel between contractions with integrated drive error D of ER2820. In the exact difference formula use this backward propagator and the actual forward state. The dark difference at one is at most

    .401 ∫ b²h exp(−t/g)|x₃| dt ≤ .401 b h(1+h)√(g/2) = L.

This uses Cauchy and B. The full difference is at most b²hg by contraction alone. Thus the norm entering the tail is below .012 using the nominal endpoint norm below .011 plus 10⁻⁸, D and b²hg (the replay uses the bright endpoint, with nominal dark residual below 10⁻⁹).

## SG2821D · PROVED · Necessary action
With command ceiling M=31, γF'≤M−F. Multiply by F²/(M−F) and integrate from the start of the guard to zero. Even nonmonotone openings satisfy

    J=∫pre F² ≥ γ∫₀ᵇ u²/(M−u) du ≥ γ Σ_{j=0}^5 b^(3+j)/[(3+j)M^(1+j)].

Use the primitive on the left of the differential inequality and the finite geometric sum. At ρ=0 this is actual action. The internal prehistory transfer starts purely bright. ER2820B gives its row norm √(1−exp(−J)). The adverse internal corner of ER2820D is independent of γ, and the post-window dark correction costs at most .012U for any closing waveform bounded by b. Thus increasing the lower action bound excludes all larger γ together.

## SG2821E · NUMERICAL · Bracket
Use ER2820B with S=108, e=.012, γ=1/4. Width 1199/27000, command peak ≤30.5 and slope ≤2358. With J from the exact ramp formula the squared guard bound is

    (8.441·10⁻⁶+E+L+.012U)²(1−exp(−J))+P²

using E,U,P of ER2820C–D, since the internal tail is unchanged. For γ≥1.9 take the lower action in D evaluated at 1.9 and replace the prefactor amplitude by 8.440·10⁻⁶−E−.012U, dropping P² and using ρ=0. [Exact replay](checks/control.py) uses Taylor orders 13 and 12 respectively by the signed exponential remainder. [Output](experiments/control.txt) gives upper norm below 5.747 ppm and excluded lower above 6.593 ppm. No monotonicity of optimal performance is assumed.

## SG2821F · NUMERICAL · Paid risk
In PS2819D the backward trial port column vanishes on both guards. On the plateau B gives L² port discrepancy ≤bh√(g/2) and L¹ damping discrepancy ≤b²hg. Hence two-row error ≤2·10⁻⁹+1.08D+.4[bh√(g/2)+b²hg]. The ER2820F pilot and drift calculation with this error gives endpoint variation below .000173543 and squared risk below .002019265. This uses the same calibration and shot accounting.

## SG2821G · CONDITIONAL · Physical scale
At T=2 ps the nominal gate time is 500 fs, corresponding to a single-pole 3 dB frequency 1/(2πγT) about 318 GHz. At 3.8 ps and above the time constant is excluded under A. The nominal opening takes only about 89 fs, with 24 fs slope transitions. This requires fast command generation despite the slow pole. Internal controls still assume T/96. No measured hardware feasibility follows. OPEN — can allowing a nonflat aperture reduce the required command slew while preserving the calibrated comparison?
