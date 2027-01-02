# Finite switching in a moving Fermi sea
## Record check
[Design](DESIGN.md), [screen](bibliography/), [box](../phase-2981-operating-box/LAW.md), [winding](../phase-2980-positive-zero/LAW.md), [threshold](../phase-2979-smooth-zero/LAW.md). Reopen 2981-7. Keep the conditional sector fixed during switching and propagate the full quadratic bath. Two sufficient durations were chosen after deriving the bound.

## KP2982A · CONDITIONAL · Drive
Use spatial unit T, energy E=ℏ²/(2mT²), time ℏ/E, filled ordinary frequencies [−w/2,w/2]. The signal is stored without sector mixing or relative free phase. Only the selected sector drives each independent line by

    H(t)=−∂² + φ(x) q(t/τ)/τ,   q(s)=2 sin²(πs) on [0,1], zero elsewhere.

Here φ=θ f with the OB2981A smooth ramp of dimensionless edge width h. The unselected line evolves freely. The bounded real multiplication perturbation preserves the H² domain. In the interaction picture the norm-majorized Dyson series defines unitary propagation (differentiate the inner product and solve backward). On H² the product rule bounds each multiplication, giving convergence there too. Peak potential is 2θE/τ and peak time derivative 2πθ E²/(ℏτ²). The pulse and derivative vanish at the ends. This is finite slew, not strict frequency support.

## KP2982B · PROVED · Uniform volume estimate
Put N odd occupied plane waves with indices symmetric about zero on a periodic ring of length N/w, containing the support. Let Ω be their normalized Slater determinant, K the free many-particle kinetic energy, K₀ its value on Ω. Compare the driven vector with exp(−itK₀) times Ω multiplied in each coordinate by exp(−ia(t)φ), where a is the accumulated fraction of pulse area. The potential cancels on differentiation. Conjugating the remaining kinetic residual back gives the sum over particles of

    D=2ia φ' ∂ + ia φ'' + a²(φ')².

Its norm on Ω is bounded by |Tr(PDP)|+‖DP‖₂ where P projects onto the occupied orbitals and the second norm is Hilbert–Schmidt: replacing one occupied column by D applied to it yields the trace along Ω and orthogonal single substitutions outside P. Symmetric momenta and integration give trace a² w∫(φ')². The unit ramp derivative is bounded by two and its second derivative by 16: differentiating the convolution gives twice a difference of shifted normalized bumps, whose peak is ≤4 exp(1/3)<8 by integrating over the middle half. Using the support of both derivatives, the filled density w and angular momentum magnitude ≤πw, Duhamel gives endpoint vector error at most

    δ=τ {4wθ²/h + √(2wh) [(16θ+4θ²)/h² + 4πwθ/h]}.

This compares to an impulse at the final instant, so the free bra only contributes a common phase. Every overlap or parity-inserted overlap changes by at most δ.

For each initially occupied plane wave times the square root of ring length, free evolution has modulus one. The driven minus free orbital has global L² norm ≤∫ q(t/τ)‖φ‖₂ dt/τ≤θ by variation of constants with the driven propagator acting on the free forcing. Thus its local driven norm is ≤1+θ. Integrating the expectation of ∂ₜH (energy derivative by the equation, or smooth orbital approximation) gives a volume-independent work bound 4wθ(1+θ)² E/τ since q has total variation four. This bounds the excess over the free ground state and includes switching off.

## KP2982C · PROVED · Infinite-line interpretation
For clarity the controlled overlap includes its phase. On the ring it is the determinant of the occupied compression of the interaction-picture propagator. Subtract identity. Each matrix entry is 1/(ring length) times a kernel evaluated on the occupied frequency grid. For the term with j≥1 insertions this kernel is an ordered time integral between unnormalized plane waves. The two ends localized by φ have L² norm ≤θ each, intermediate free propagators are unitary, and interior multipliers have norm ≤θ. The one-insertion term uses the L¹ bound. Hence the term is bounded by θ^j/j! including the time weights.
For each fixed term, after the first localization a plane wave times the smooth compact multiplier is Schwartz. Free evolution preserves Schwartz functions uniformly over the compact momentum and time intervals by Fourier differentiation. Ring free evolution of the periodization equals periodization of free evolution by Fourier coefficients. On the support of the next multiplier all noncentral translates tend uniformly to zero with all derivatives by rapid decay. Repeating for finitely many insertions gives uniform convergence to the infinite-line kernel. The same argument allows a final localized rank-one reflection for a counter parity: expand its identity and rank-one parts, using a compact smooth orbital first. A normalized L² window orbital follows by approximation since the difference of number projections on Fock space has norm ≤2 times the orbital difference by CAR. 
The finite determinant expansion in principal minors is a midpoint sum of integrated kernel determinants divided by factorials, with repetitions zero. At order j Hadamard bounds this by (w C √j)^j/j! for a uniform kernel bound C, a summable series. Thus the overlap is a continuous thermodynamic limit, also in w and θ (rescale the frequency integral to a fixed interval). The sharp-time comparison converges by the same argument with localized multiplier exp(−iφ)−1. This defines the continuum record as the limit on fixed field polynomials: finite products of number projections can equivalently be expanded in products of orbital reflections, and general equal-degree words follow by polarization and CAR. Odd line words vanish by charge symmetry. The finite-volume bounds pass to the limit without a volume factor.

## KP2982D · PROVED · Survival of the zero
For the OB2981 rectangle with τ=10⁻¹⁶ the sharp boundary margin exceeds the smoothing and motion errors combined by E. Thus winding persists and the entire rectangle has residual below .000047. For two independent lines this gives low-order TV below .043 at 100000 attempts by SZ2979F (apply on rings and take limits). For the larger [.4,.6] by [π−.02,π+.02] rectangle take h=.001 and τ=10⁻⁹. The sharp modulus exceeds .88·.0098 on the angular edges and .07 on the width edges. Smooth and dynamical errors together are smaller. Both rectangles therefore contain exact zeros. This argument does not locate their sign relative to π for finite τ.
The top-mode parity tag magnitude remains above .86 by subtracting edge, angular and motion errors from .88. At a zero, each independent line still requires two fields by number conservation and zero overlap. Measuring the top parity per line and the signal counter therefore gives the same exact r+1 threshold as SZ2979D. The complex-gain reconstruction of PZ2980E applies for two lines, assuming access to the prescribed final modes and independent trials. In particular the .27 radius is a sufficient statistical certificate.

## KP2982E · NUMERICAL · Replay
[Rational replay](checks/control.py), [output](experiments/control.txt). Outward square-root bounds give δ<.000002 and δ<.004 respectively. Duration is dimensionless. Physical runs varying T at fixed B must rescale the pulse duration with T² for this particular continuation. No measured time or energy scale is inferred.

## KP2982F · NO-GO · Fixed hardware cannot implement the impulsive limit
With physical duration d and zero endpoint potential at a plateau point, a nonnegative potential of area ℏθ requires peak at least ℏθ/d and slope at least 4ℏθ/d² by the tent envelope. Thus no fixed peak or slew caps admit this family as d tends to zero at fixed θ. The sufficient durations above are not necessary speeds for a zero.

## KP2982G · OPEN · Physical comparison
Find a lower bound on achievable duration at fixed overlap tolerance that avoids paying the global vector error for a local observable, or a separately certified finite-speed scattering solution. The signal selector and cryogenic apparatus remain unpriced. Independent priority remains open.
