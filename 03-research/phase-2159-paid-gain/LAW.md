# Pricing sign calibration against the full reference
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PL2158](../phase-2158-positive-loops/LAW.md), [CT2157](../phase-2157-complementary-turns/LAW.md), [SO2154](../phase-2154-shared-offset/LAW.md). Model comparison only.

## PG2159A · CONDITIONAL · Clock and gain
Divide 40000 uses equally into two epochs. In each, two separately driven frame-control banks have unrelated unknown baseline fractional gain errors b_j in [−.006,.006], allowed to reset between epochs. Each bank receives n known single-electron references before the epoch signals. Assign one reference the same shot debit as one unknown input, grant the reference comparator all 40000 unknowns and perfect controls. Retain SO2154B at |p−.5|≤.03 and fixed offset ≤.2, known capture .98, and PL2158 storage and blind downstream faults. The unknown incident qubit is constant across epochs.

For a data command assume fractional area error b_j minus the applied additive trim plus a command-specific offset ≤.002 in magnitude and a slot perturbation ≤ρ. Offsets may change between compiled gates but are common to repeats within one compilation. Use fixed schedules independent of the secret compilation branch and data outcomes except for selecting the command. Exogenous time paths may be arbitrary inside the envelopes. Conditional on paths and pilots, pairs are independent. The pilot-to-command transfer envelope, trim accuracy and pilot contrast are physical assumptions.

## PG2159B · PROVED · Sign test
Prepare a known +x orbital qubit on the control stage, apply 48 nominal π rotations around z and read y. Assume the pilot gain equals the baseline across this block and contrast C≥.92 including losses (missing returns zero). The expectation is C sin(48π b_j) by composing rotations. Require independent bounded readings in [−1,1]. For |b_j|≥.003 the signed expectation exceeds .4 since the argument magnitude lies between .45216 and 1 and sin x≥x−x³/6 there. The lower π estimate follows from π/4=4 atan(1/5)−atan(1/239) by tangent addition in the first quadrant and the alternating series. Use the sign of the sample sum, breaking ties arbitrarily, to subtract ±.003. If the sign is correct or |b_j|≤.003, the residual baseline is at most .003. Adding the command offset leaves the .005 bound before slot perturbations.

## PG2159C · PROVED · Failure price
For a bounded reading the second derivative of its log moment generating function is a tilted variance ≤1. Integrate twice after centering. Independence and exponential Markov with parameter .4 bound each large-baseline sign error by exp(−.08n). Union over four tests gives β=4 exp(−.08n). On failure projection to radius R=.15 bounds squared error by 4R² even for arbitrary miscalibration. No successful-run selection is made.

## PG2159D · PROVED · Slot drift
Within a compiled gate the total absolute nominal Bloch angle is at most 7π. A rotation perturbed by angle x changes in operator norm by at most |x| by integrating its generator. Telescoping contracts neither less nor more favorably than summing this bound, so the averaged operator estimate of PL2158C increases by at most 7πρ even for unequal errors on repeats. Consequently the conditional double-survival variation allowance is

    D=2R(max_m D_m + 7πρ).

Here D_m uses g=.005. The assumed .005 is a frozen-command bound. Pulse headroom must include ρ as well as the nominal trim.

## PG2159E · PROVED · Paid risk
Set N=40000, M=N−4n, and retain a,c,q from CT2157E with t=.04, z=.009 and w=.018 as extended in PL2158. Form the same projected estimate from M/2 pairs. Conditional on good pilots, every pair obeys the same moment envelope even when means differ. Sum independent variances and bound the average bias by its uniform bound. Unconditioning gives N times squared risk at most

    (N/M) 2(3+a²R²+t²+4D)/(c²q²)
    + N(R(a−c)+4D)²/c² + 4NR²β.

Compare directly with SO2154B using N, never M, in its denominator. This is a uniform comparison over the stated nuisance ranges. It does not price learning the model envelopes themselves.

## PG2159F · CONDITIONAL · Resources
For n=192 use 768 pilot electrons, 39232 signal electrons and at most 39232 spectators, total 79232. The pilot train uses 36864 rotation slots plus state preparation and analysis. At one ns per slot the pilot needs 48 ns coherence per reference before overhead. Under exponential transverse decay with otherwise perfect preparation, .98 detection and 50 ns exposure, rate .001 per ns suffices since .98(1−.05)>.92. Each pilot fits a 54 ns shot period if preparation, analysis and reset fit six ns. At 108 ns per data pair reserve the PL2158 waiting and processing windows within the period and put unused time after readout. This schedule assumes on-demand launch with the prescribed separation. All timings and the stability across each epoch require validation.

## PG2159G · NUMERICAL · Decision
[Replay](checks/control.py), [output](experiments/control.txt). Columns give n, M, slot perturbation in ppm, failure upper bound in parts per trillion and floored savings ppm. The exponential denominator is bounded below by its first 70 positive series terms. For n=192, ρ=.000010, savings are at least 7.7917 percent. At 50 ppm the same schedule still certifies 3.7174 percent. At 100 ppm this estimate is inconclusive. Increasing n to 384 improves the failure term but worsens this total upper bound at 10 ppm. No optimum is claimed.

## PG2159H · NO-GO · Pilot alias
Without a coarse range, b and b+1/24 induce identical pilot rotations since the extra angle is 2π. Even infinitely many identical pilot records cannot distinguish these baselines under equal contrast, and their .003 neighborhoods are disjoint. For the same reason baseline pilots alone give no information on a command-only offset absent from the pilot path. Next test calibration on actual commands across multiple repetition lengths. Priority and hardware gates remain open.
