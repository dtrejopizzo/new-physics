# Exactly two capture settings and a common slew certificate
## Record check
[Design](DESIGN.md), [screen](bibliography/), [word law](../phase-2887-null-routing/LAW.md), [finite window](../phase-2882-uniform-design/LAW.md), [inverse drive](../phase-2699-priced-loader/LAW.md). Reopen NR2887G by grouping clicks before choosing the capture Gram.

## TS2888A · CONDITIONAL · Scope
Keep NR2887A with the same known effects, signal trace cap .195, two captured modes and uniform efficiency .8. Count a distinct capture Gram on the incident space as a setting. Allow setting-dependent terminal POVMs and classical decoding. One fixed Gram with variable output rotations is covered by NR2887B because the effective click effects simply average. For control costs assume a passive Markov register, vacuum reset, an exactly known scalar pole and arbitrary complex two-vector command. Time is in the Fourier units of UD2882R. The bounds concern capture, not the terminal analyzer, register reset or switching electronics.

## TS2888B · PROVED · Two settings
Let M=diag(.016,.179), m=.795, d=√(.005·.19), r=d/(1+m). Choose σ=±1 by an independent fair coin. Capture with signal Gram Cσ=M−σrP and write Nσ=I−Cσ. On a null give label 0 with probability 1−m and the signed label σ otherwise. Define

    H₀=F₀−(1−m)(I−M),    Hσ=Fσ−(m/2)Nσ.

Then H₊−H₋=(d−mr)P=rP. Since F_D+H₀+H₊+H₋=M, the click effects F_D,H₀,2H_{−σ} sum to Cσ. Assign them to D,0,−σ respectively. Averaging both settings gives exactly F_D,F₀,F₊,F₋ on every input. This is a common protocol for all tasks. The individual terminal effects are obtained by conjugating the click effects by Cσ^(−1/2) when the transfer is √Cσ. Each of three effects has rank at most two, so stacking their square-root rows and completing the isometry requires at most six terminal ports including the original two, with outcomes grouped by effect. The two-setting result does not restrict this terminal resource to two ports.

## TS2888C · PROVED · Positivity and minimality
The [rational checks](checks/control.py) give det Cσ>0 and tr Cσ=.195. At zero leakage H₀ is diagonal with entries .205−.205·.984 and .1701−.205·.821. Each nominal Hσ has diagonal

    (.795−m·.984)/2,   (.79+.19−2·.79·.19−m·.821)/2

and off-diagonal modulus r/2. At actual leakage fix P throughout the comparison. The double effect changes by at most ε=10⁻⁹ in operator norm because det A≤(.79+ε)ε and ‖B*adj(E)B‖≤.19ε. Thus vacuum and single effects change by at most 3ε from NR2887A. After subtracting 3εI the nominal H₀ has positive entries and the nominal Hσ have positive diagonal and determinant. F_D is positive by construction. One setting is impossible by NR2887C, so two are necessary and sufficient.

## TS2888D · PROVED · Smooth dual restriction
For either empty transfer append a zero spectator column to √Cσ to obtain C. In the notation of UD2882R replace the hard gate by multiplication Q with value one up to |t|=2400 and zero from 3000 onward. In between use 3v²−2v³ with v=(3000−|t|)/600. Its derivative is bounded by 1/400, second derivative almost everywhere by 1/60000, and its value and first derivative vanish at the outer endpoints. Set D=W*QW, K=C D⁻¹W*Q. Then KW=C, and Q²≤Q gives KK*≤C D⁻¹ C*. The same tail argument gives ‖I−D‖≤δ=300/(54·2400³).

Consequently the empty simulator reproduces even the original hard-gate target, since its spectator is vacuum. Separately a smooth filled comparator can use this tapered construction with the original three-column C from UD2882R. Its leakage is bounded by δ/(1−δ)<ε by the same orthogonal residual argument. Use its own actual transverse analyzer and recompute the decoder for that known leakage. No identification of the hard and smooth filled laws is assumed.

## TS2888E · PROVED · Capture dynamics
Write R(t) for the kernel column of K/√.8 before uniform loss. Let the terminal transfer U solve U'=RR*U^(−*)/2 backward from I. Then UU*=I−∫_t^end RR*≥γI, with γ=.75 for the empty settings and .006 for the smooth filled comparator by D. This bounds U and its inverse and ensures continuation. The coupling g=U⁻¹R gives U'=Ugg*/2, so the passive forward generator −gg*/2 with input column g realizes R. The derivative of log det(UU*) is ‖g‖², bounding integrated squared coupling by −2 log γ.

Put f=6π and L=√(6‖C‖²/.8)/(1−δ). Each of the three incident profiles has unit norm on a frequency interval of length two inside [−3,3]. Cauchy bounds its time derivatives of order j by √2 f^j. Thus R,R',R'' are bounded by L times 1, f+1/400, f²+f/200+1/60000 respectively. Write b≥L/√γ. Differentiating g gives

    g'=U⁻¹R'−gg*g/2,
    ‖g'‖≤s=b(f+1/400)+b³/2,
    ‖g''‖≤b(f²+f/200+1/60000)+b³(f+1/400)/2+3b²s/2.

The last bound follows by differentiating both terms and using (U⁻¹)'=−gg*U⁻¹/2. With pole equation g+g'/96=u the inverse command is Lipschitz. Both g and g' vanish at the gate boundaries, so either command may follow the other at a boundary without a jump or additional ramp. This assumes independent trials, perfect timing and no reset latency.

## TS2888F · NUMERICAL · Common bounds
[Exact replay](experiments/control.txt) gives sufficient dimensionless ceilings. The first empty slew trial of 40 failed the coarse derivative inequality and was replaced by 42.

| Capture | Coupling peak | Coupling slew | Integrated square | Command peak | Command slew |
|---|---:|---:|---:|---:|---:|
| Either empty setting | 2 | 42 | 1 | 3 | 53 |
| Smooth filled comparator | 33 | 19000 | 11 | 231 | 345950 |

The larger row is a common sufficient envelope. Different upper bounds do not establish a necessary cost ratio. A pole time constant of 1/96 in these units is neither a measured bandwidth nor an optimal one.

## TS2888G · OPEN · Remaining cost
The simulation changes the terminal measurement with the coin. Can two settings suffice if only two stored occupations may be read and no extra quantum output port is available? The existence of two capture Grams with unrestricted terminal POVMs does not resolve this.
