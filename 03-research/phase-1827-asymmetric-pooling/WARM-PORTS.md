# Occupied auxiliary lines at common chemical potential

## Record check

[Design](DESIGN.md), routes 241–242 and 246, [causal receiver](CAUSAL-DRAIN.md), [parity and capped loss](EDGE-TRAIN.md), [search](bibliography/). Reopen IK with three filled auxiliary reservoirs per rail. The contour height, width interval and offset tests were selected after analysis. Priority OPEN.

## AP1827IL · NO-GO · Passive equilibrium conditioning

For independent stationary gauge-invariant quasifree inputs with the same occupation f at every port, the covariance at frequency ω is f(ω)I. Any frequency-preserving unitary scattering leaves it unchanged. Wick determinants then give the identical outgoing state. In particular adding equilibrium stages cannot shorten the sharp sea's correlations. This rules out this conditioning mechanism only. It says nothing about the optimal estimator on the untouched sea.

## AP1827IM · CONDITIONAL · A temperature gradient suffices

Keep II–IK's experiment, with IF's local parity rule, 50000 pairs, period 12 and arbitrary independent temporal collection within the five-port budget. Only the auxiliary inputs and stationary filter parameters change. Use units ℏ/T for energy. On each line let the incident main occupation be S=1_{ω<0}. Independently supply each stage j=1,2,3 with f_j=(1+exp(ω/θ_j))⁻¹, 1≤θ_j≤2. All chemical potentials are zero. Shift both levels of each IK stage by c_j and use equal damping and hopping κ_j/√2 with 28≤κ_j≤36. These are fixed parameters, possibly different across stages and rails. Put

    r_j(z)=(z−c_j)^4/[(z−c_j)^4+κ_j^4],
    R=∏ r_j,   W_j=(1−r_j)∏_{l>j} r_l.

Flux conservation and independent inputs give output F=RS+Σ W_j f_j and R+Σ W_j=1. This is still quasifree. Its jump at zero is R(0), positive if every stage is detuned. Thus an exponential clustering assumption would generally fail. Indeed integration by parts on the two half-lines gives a term of magnitude R(0)/(2πs) at lag s>0 with o(1/s) remainder by integrability of the regular derivative and Riemann–Lebesgue (differentiate distributionally to handle the filled tail).

### Excitation cost

Since |f_j−S|≤exp(−|ω|/θ_j), the particle-plus-hole excitation energy flux on the conditioned line is bounded by

    ∫ |ω| |F−S| dω/(2π) ≤ Σ θ_j²/π ≤ 12/π

in units ℏ/T². At exact resonance F(−ω)=1−F(ω), so net excess particle current vanishes. More generally the absolute excess number flux is at most Σ θ_j/π. This counts the outgoing excess relative to the sharp line. It excludes the costs of maintaining the temperature differences, stationarity and resetting the apparatus.

### Correlation estimate including the residual jump

Use inverse transform exp(−izs)/(2π). Set h=5/2 and shift contours down by ih. In the strip, writing x=Re z−c_j and y=Im z,

    Re[(x+iy)^4+κ_j^4] ≥ x^4/2+κ_j^4−18h^4 ≥ (x^4+κ_j^4)/2.

Hence |1−r_j|≤2 min(1,κ_j^4/x^4), |r_j|≤3 and Σ∫|W_j(x−ih)|dx≤A=2·(8/3)·36·(1+3+9). The Fermi functions are analytic there with modulus ≤3: for t≥0, |1+t exp(iφ)|²≥1−.9² if |φ|≤2.5 since cos φ≥−.9. The latter follows from π>3 and the alternating cosine bound at .5.

For positive lag shift the negative half-line integral of R and the full lines of W_j f_j. To justify the former insert exp(εz) on the negative half-line and take ε down to zero after shifting. On the shifted horizontal ray separate R=1−ΣW_j. The constant half-line term requires care: its transform has magnitude exp(−hs)/s before the 1/(2π) factor. It is a rank-one integral via exp(−hs)/s=∫_h^∞ exp(−us)du. The remaining horizontal terms have total absolute spectral integral ≤4A. The vertical segment at zero carries R alone with modulus bounded by

    V=[(b²+h²)²/(28⁴−(b²+h²)²)]³,   |c_j|≤b≤10.

Between windows k periods apart each exponential factors into a rank-one kernel of nuclear norm at most exp(−u(12k−1)) for depth u. Thus summing future windows, the vertical term costs ≤17V/11 since Σ_{k<n}1/k≤17 by dyadic grouping. The constant horizontal term costs ≤Σ exp(−11hk)/11. Combining all eight lines and both directions gives the one-cut trace norm bound

    X=(16/6)[17V/11+(4A+1)·2/20⁹],

using exp(3)>20. The [check](checks/warm_ports.py) includes the constant term. By IF the record total variation from independent windows is at most nX². This applies before any adaptive choices since the local source registers have fixed charge and are independent, and the entire causal apparatus is even in each slot after tracing local ancillas.

### Risk

IJ gives scaled risk below 3.94 for the controlled estimator. On independent windows IK's attenuation simulation gives HH's lower bound B=10125/2546. At b=6 subtracting 4n²X² still leaves more than 3.97. For b=9, the [receipt](experiments/warm_ports.txt) checks nX²<.0000034. If scaled independent risk were at most 3.94, IG with L²=2000 would require

    U=3.94+2000nX² ≥ B(1−U/2000)²,

which fails strictly, also excluding approach to 3.94 by continuity. The same sufficient test fails to separate at b=10. This does not locate a physical threshold.

OPEN. No common temperature, unknown in-slot resonance drift or finite startup guarantee is implied by the unequal-temperature construction. Determine whether the unconditioned sharp sea itself permits a stronger independent receiver.
