# Exact causal Volterra transmission
## Record check
[Design](DESIGN.md), [screen](bibliography/), [pole](../../02-foundations/POLE.md), [finite monitoring](../phase-2948-filtered-spill/LAW.md). Reopen 2948-3. Unlike the stationary pole, tune both ports during the aperture. Values below selected before data.

## CS2949A · CONDITIONAL · Interface
Use FS2948A with two Markov input rails x,y in L²[0,1] and one complex storage amplitude z. Time u=t/T is dimensionless, as are amplitudes after unitary rail rescaling. The reader path receives only the second outgoing rail via the trusted router. Hide all other outputs. Require physical rail couplings a/√T,b/√T, ideal boundary switching, and an isolated reset interval. Passive means number preserving, with external work for controls left open.

## CS2949B · PROVED · Dilation
Write c=(a,b) real and bounded. Use z'=−|c|²z/2+c·(x,y), output o=(x,y)−cz. Integrating the identity (|z|²)'=|(x,y)|²−|o|² gives an isometry including the terminal level. Given arbitrary o and z(1), solve z'=|c|²z/2+c·o backwards then restore inputs o+cz. Both equations have unique absolutely continuous solutions by integrating factors. This proves unitarity, also on each subinterval, hence causal fermionic implementation by exterior powers. For constant nonzero couplings the cross kernel decays exponentially.

## CS2949C · PROVED · Synthesis and limit
For desired gain 0<g<π/2 put w=tan(π/4+g(1/2−u)), a=√(gw), b=√(g/w). Then w'=−g(1+w²) and a'/a=−|c|²/2. With y=0 and z(0)=0 this gives z(u)=a(u)∫₀ᵘ x(s)ds. Reverse the output sign to obtain exactly g times the Volterra operator V. At g=1 the angle stays between 1/4 and π/2−1/4 since π>3. Thus 1/4<w<4 by tan t>t for positive acute angles. Both couplings lie between .5 and 2 with absolute derivatives ≤17/4 since |a'/a|=|b'/b|=(w+1/w)/2≤17/8.

No passive contraction can exceed g=π/2 since V sends cos(πu/2) to (2/π)sin(πu/2) with equal sine and cosine norms. At equality all incident norm on this input must exit the second rail. The first output would vanish, forcing x=az, hence z'=(a²−b²)z/2 with zero initial value, impossible for bounded couplings. Thus the supremum is strict for this architecture.

## CS2949D · PROVED · Reset
After each aperture decouple the rails. Couple the level to a fresh ancillary mode by the two-dimensional one-body Hamiltonian ℏJ times the exchange matrix, J>0 in radians per second. Exponentiation for π/(2J) gives minus i times swap. Discard the old level content privately. The new level is independent for an even fresh thermal input, including with correlated past records. Budget one fresh level per attempt including initialization and at most Nπ/(2J) extra time over N apertures. This does not extend a within-shot deadline. The sorter and switch must still fit that deadline.

## CS2949E · PROVED · Thermal transfer
Assume independent gauge-invariant Gibbs supplies for y with orthonormal modes j≥0 of energies relative to chemical potential (28+j)k_B Θ and fresh levels at 28 k_B Θ for fixed Θ>0. The diagonal energy operator has domain of square summable energy-weighted coefficients. These are prepared packet energies, not a stationary wide-band bath. Each occupation is ≤exp(−energy/(k_B Θ)). The joint thermal state is diagonal with vacuum trace distance equal to probability of any occupation. Summability ensures a normal Fock state by the finite expected count. Over all attempts the additional transcript TV is therefore at most

    N exp(−28) [1+1/(1−exp(−1))].

This follows by contraction through the entire adaptive protocol. Apply the enlarged TV once to validation events and bounded priced loss as in DS2947D. No continuity of Fisher information is assumed. Keep the comparison honest alarm assumption of 2948.

## CS2949F · NUMERICAL · Transfer
[Rational replay](checks/control.py), [output](experiments/control.txt). At g=1 added TV <130 parts per billion. For 72500 attempts, 256 monitored modes and inherited alarm price, size <.010009, miss <.006360, immediate priced risk >.000717 and stored <.000665. The thermal correction uses lower exponential sums through degree 109. No laboratory calibration follows.

## CS2949G · NO-GO · Flat occupation
For independent constant occupation f>0 on m auxiliary rail modes the distance from vacuum is 1−(1−f)^m, tending to one. Thus no small uniform vacuum replacement follows from low per-mode temperature alone. This obstruction concerns the input comparison, not every conceivable reduced output. Actual reservoir spectra, switching transients and timely sorting remain open.
