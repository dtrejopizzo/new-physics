# Symmetric transverse wrappers

## Record check
[Design](DESIGN.md), [screen](bibliography/), [3015](../phase-3015-exchange-randomization/LAW.md). Reopen 3015-7 by keeping the active bit detuned during both physical wrappers. Unlike 1306 this controls the decoded score in a driven dissipative register.

## SW3016A · CONDITIONAL · Full-time bit offset
Keep 3015A with active bit error δZ/2 during the whole five-interval fold, |δ|h/2≤a. In the central interval include this term in the same a ceiling on the sum of integrated norms with any other frame-independent exchange errors. No other wrapper perturbations. Assume the bit offset is fixed within a fold, with the schedule independent of the private circuit choices. Waiting bits have the 3014 storage noise only. No correction of unknown offsets accumulated before addressing is assumed.

## SW3016B · PROVED · Equal-duration implementation
Use I=XX, Z=XY modulo phase, and X,Y as single pulses. Each letter denotes a transverse rotation exp(−i s θ A) for A=X or Y, independent fair sign s, θ rising from zero to π/2. In two-letter words use two symmetric 3014B pulses of duration h. In one-letter words stretch the same envelope to 2h at half amplitude. The wrapper always lasts 2h. Reverse letter order with fresh signs after the central pulse. Global signs cancel on density matrices. Maximal duration after routing is 2496h including final Fourier. At most six fair bits per fold suffice. No increased amplitude or slew is needed.

## SW3016C · PROVED · Exact first-order cancellation despite diffusion
For each wrapper temporarily replace the physical common charge by Q_0=Q−n_active. This costs at most 2020 D_c per unit time in induced trace norm since ad of the occupation has norm at most one and both charge diameters are at most 1010. In the logical frame restore Q at the same cost after removing detuning. With Q_0 both diffusion generators act only on spectators and commute with every bit operation.

In the ideal pulse frame the offset rotates to δ/2 times Z cos(2θ) plus a transverse Pauli times s sin(2θ) up to sign. The sign average kills the transverse part and symmetry θ(T−u)=π/2−θ(u) cancels the cosine integral. Earlier ideal letters contribute only a fixed conjugation independent of signs. The two-insertion estimate of 3015D therefore bounds the averaged channel difference per letter by 2(|δ|T/2)². The commutation above is essential to integrate the first insertion without nonconstant spectator weights. Fresh signs allow composition conditional on the Pauli word. This argument does not require the offset to turn off at pulse boundaries.

## SW3016D · PROVED · Joint exposure
In units of h² the summed squared letter durations per wrapper are 2,4,4,2 for I,X,Y,Z. By triangle inequality averaged over words each wrapper costs at most 6a² in trace norm. After those replacements the ideal logical wrappers are identical idle channels under fixed Q for all words. Thus central averaging still costs at most 2a² by 3015D, after its own diffusion replacement. Charge 4040 D_c per unit time throughout by C and 3015C. The total additional disk risk is bounded by

    2 × 499 × (4040 D_c 5h + 14a²).

The baseline is 3014E with fold duration 5h and final duration h. No linear detuning remainder or separate wrapper detuning tolerance enters.

## SW3016E · NUMERICAL · Comparison
At five percent independent erasure take D_c h=10⁻¹³, D_r h=2×10⁻¹², D_F=D_c+D_r and a=35×10⁻⁶ radians. The [replay](checks/control.py) checks the Pauli words modulo phase, mean squared durations and rounded risk [below .001592939](experiments/control.txt), versus .001604. These post-design sufficient conditions permit |δ|h=70×10⁻⁶ with no other central perturbation. They do not reproduce the previous diffusion rates or establish feasibility.

## SW3016F · NO-GO · Time variation
On a transverse pulse take δ(u)=ε cos(2θ(u)). The sign-averaged first insertion now contains ε Z times half the integral of cos²(2θ), strictly positive for ε>0 by continuity at zero. Its commutator on an X eigenstate is nonzero. Even a smooth phase-locked waveform can evade this pulse cancellation. This is a channel counterexample, not a risk lower bound for the full protocol.

## SW3016G · OPEN · Remaining exposure
Distinguish waiting-slot offsets from active-bit detuning. Determine which unknown phase patterns before the first interaction can be calibrated from the recorded data, without granting an independent phase oracle. The selective exchange and preparation assumptions remain.
