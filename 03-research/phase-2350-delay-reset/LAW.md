# A delayed bypass and a finite cavity cycle
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DT](../phase-2349-dispersive-tag/LAW.md), [CD](../phase-2347-coherent-drift/LAW.md), [FC](../phase-2343-finite-comparison/LAW.md). Local record including context and routes searched for group delay compensation, finite reset and resonator reset. Unlike [704](../phase-704-thermal-threshold/), control a scattering path with a common shutter and a fresh dump. The swap duration and inequalities below are post-design choices.

## DR2350A · CONDITIONAL · Interface
Use DT's independent experiments, W≥10^6, and its perfect charge marker. Work on demodulated envelopes in x=time/T with κ=1000. A common shutter on the first upper input routes the part outside [0,1] to an inaccessible line before either arm. This is an orthogonal time split, not renormalization. Arm a delays the admitted signal by τ=2/κ, with carrier phase compensated. Arm b is DT's pole. Use a common delayed frame by delaying the other eleven signal rails by τ as well. Thus the upper matched probe is translated by τ and otherwise unchanged. Keep the output in the reserved band B by an ideal spectral port swap before adding the independent complement. This explicit interface dumps the out-of-band component created by gating. The source, output band sorting and other rails still use full-line modes. The shutter is ideal. Only resonator reuse is given a finite cycle here.

## DR2350B · PROVED · Cavity clearing
With zero initial amplitude and admitted input f, DT's equations imply d|y|²/dx=|f|²−|g|². Hence |y(1)|≤1. Keep the cavity coupled to empty input until x=1+20/κ. Its remaining amplitude is at most exp(−20)<10^(−8). Isolate and swap into a fresh empty fermion mode by hopping Hamiltonian ℏπ(c†d+d†c)/(2s) for s=.002T, c the cavity and d the dump. The one-excitation block is a π/2 rotation and the vacuum is fixed. This transfers even a correlated residual with a known phase and leaves an exact cavity vacuum. The generator norm is 250πℏ/T. Apply the same reset to the idle cavity. The active cycle lasts 1.022T. Truncating the infinite output and retaining the dump changes its one-particle isometry by at most √2 exp(−20) on a unit gated input: the omitted norm equals the residual amplitude by the energy identity and the dump is orthogonal. No conditioning on an empty dump is used.

## DR2350C · PROVED · Two different error metrics
Let L(ν)=exp(2iν/κ) be the bypass and D the sign-corrected DT multiplier. For y=ν/κ,
    |D−L| ≤ min(2, 2|y|³/3) ≤ y²,    |D−L| ≤ 2|y|.
Indeed integrate 1−1/(1+y²) to bound |y−arctan y| by both |y|³/3 and |y|. The quadratic bound follows by splitting at √2. For normalized input p_z the RMS detuning is below 6.001 by DT. Therefore the full norm discrepancy is ≤.012002. For the actual matched amplitude, the smooth unit test G from FC has detuning RMS below 40. Cauchy–Schwarz with one frequency factor on each side gives
    |〈LG,(D−L)p_z〉| ≤ 40·6.001/κ².
Do not apply the derivative bound to PG. Instead ||PG−G||≤.001 and ||PG||≥.999999 by FC, so against LPG/||PG|| the discrepancy is ≤(.00024004+.001·.012002)/.999999. Inserting B does not change this full-input comparison since both outputs are in band. The common shutter removes norm ≤9/W by OA's single-orbital comparison to a time-supported pulse. Its effect on the observed amplitude is at most that norm by contraction. The reset adds at most 2·10^(−8). Hence the corrected single-rail overlap b_s differs from the ideal FC cosine overlap by less than .00069, including FC's .00042. This is a weak measurement bound, not a claim that the full norm error is quadratic.

## DR2350D · PROVED · Hidden record
Grant the hidden receiver even the rejected shutter line, cavity dump and spectral rejects. Use the same final routing isometry for both arms, including their dump coordinates. Write A and H for the entire upper-branch one-particle output in arms a and b respectively before sign correction. The plus tag component is (A+H)/2. On the accepted component the sum compares L and D; replacing the ideal input by the gated one costs ≤18/W there. The common shutter reject contributes at most another 18/W. Thus
    ||A+H|| ≤ .012002+36/W+2·10^(−8) < .0121.
The lower branch has vacuum on these paths. Opposite constant phasors multiply every upper output, including rejects, by their respective scalars. Align the inaccessible minus tag as in DT2349C. The scalar Bayes bound over 100000 copies is at least
    .04² [1−100000·.08²·.0121²/8] > .00158.
Only the marker is hidden. There is no coherent side record of the command outside the modeled outputs.

## DR2350E · PROVED · Accessible record
After tag occupation readout, the admitted band orbital is generally subnormalized. With vacuum complement, complete probability still equals d^10(d²+|b_s|²)/2: all rejected branches lack a first-station particle and cannot complete. CD's first-order rotation term vanishes since tracing rejects leaves a mixture of fixed band numbers five and six. Its second-order count bound is unchanged. The sign harmonic has the same band term using b_s: within the six-particle block only the complete raising product bridges both branches, and the five-particle block has definite rail charges. The all-complement contribution is bounded as in CD. Thus no survival renormalization or postselection is needed.

The ideal real part is within .0048 of .6, with imaginary part at most .04 in modulus. Part C therefore keeps Re b_s≥.59 and |b_s|≤.61. DT's conditional scalar bias bound becomes .10|x|+.000760 by multiplying .00069 by 1.10 and including the tiny residual. The vector bias is at most 1.5·.10·.04+2.5·.000760=.0079<.008. CD's estimator, survival and witness bounds apply with 11800 copies per block. The tagged risk is below .001 and each test error below .002, using 94400 live slots and 5600 probe transition slots under the same trusted null assumptions.

## DR2350F · PROVED · Interpretation
This gives a sufficient pole decay time T/1000 versus the earlier sufficient T/50000 using a changed bypass and a refined proof. It is not a speed optimum. The hidden and tagged comparisons share the same dispersive device. Giving 100000 slots of length 1.022T would allocate 102200T to these cavity cycles including the transition slots. This is not a total laboratory runtime: finite source preparation, spectral sorting latency, detector readout, ideal switching and fresh dump preparation are unpriced. The exact reset requires a fresh empty mode, not an equilibrium lead.

## DR2350G · NUMERICAL · Controls
[Checks](checks/control.py) verify the new rational margins, not scattering hardware or priority. Independent audit is open.
