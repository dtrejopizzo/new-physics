# Direct control of recoil and launch energy

## Record check
[Design](DESIGN.md), [screen](bibliography/), [static transit](../phase-2990-static-transit/LAW.md), [orbital bound](../phase-2982-kinetic-pulse/LAW.md), [risk](../phase-2989-joint-budget/LAW.md). Reopen 2990-7 by differentiating the conditional bath orbit and pricing ideal mode transfer. Constants chosen after deriving bounds. No priority claim.

## TE2991A · CONDITIONAL · Contract
Keep ST2990A including both zero-temperature rings, common fixed nuisance parameters, independent resets and downstream boundary. Change a to 2·10⁻¹⁰ and β to 10⁻²⁰. Use χ=√(8/(3a)) sin²(π(x+a)/a) on [−a,0], zero elsewhere. Grant ideal extended mode couplings below. The four-rail disk is continuous but its hidden variable is rail coherence. Signal access includes the entire spatial output.

## TE2991B · PROVED · Two insertions
Write F=V/θ. Along a prescribed linear characteristic the occupied projector P evolves by one-body unitaries. KP2982B gives Tr(Pf)≤2w(1+θ)²<19 for both lines together (unit length support, each normalized orbital has local norm at most (1+θ) divided by square root of ring length). Thus F on the evolved determinant has norm ≤√(19²+19)<20 and produces only zero or one particle-hole pair relative to P. Subsequent path evolution transports that decomposition exactly.

On this two-sector sum F has operator norm into the full space below 40. Normal ordering in occupied and empty bases gives scalar Tr(Pf), particle and negative transposed hole diagonal blocks each of norm at most one on these sectors, and pair creation plus its adjoint. The coefficient (1−P)fP has Hilbert–Schmidt norm ≤√19 by f²≤f. Creation on j pairs tensors that coefficient vector with the input and antisymmetrizes separately in both factors with normalization √(j+1) per factor by exterior multiplication. Distinct j have orthogonal outputs. Hence creation costs ≤2√19 and annihilation ≤√19 by adjunction from vacuum. Summing proves the bound. Two ordered F insertions separated by path propagation therefore cost at most 800 independently of ring size.

## TE2991C · PROVED · Curvature
In moving coordinates u=x−t let B(u,t) be the selected normalized bath vector. Differentiating the bounded interaction-picture integral equation inserts θF times derivatives of q((u+t)/τ)/τ. The first two integrated absolute derivatives are bounded by 4/τ and 8π/τ² since q and q' vanish at the endpoints. Differentiation holds weakly by translation in W²,¹ at fixed particle number. The two ordered first derivatives carry factor two, canceled by integrating over a simplex. Thus

    ‖B'‖ ≤ L=80θ/τ,    ‖B''‖ ≤ D=(160πθ+12800θ²)/τ².

χ and χ' vanish at both ends. Integration gives unit norm and derivative norms 2π/(√3 a), 4π²/(√3 a²). Applying Duhamel to χB against the curved generator after stripping the common carrier constant gives branch norm error

    e ≤ β(τ+a)(24/a²+8L/a+D).

Indeed the residual is β times the second spatial derivative. Bath domain preservation follows as in ST2990C, or work in the free bath picture. The unselected branch obeys the same estimate with L=D=0.

## TE2991D · PROVED · Transfer without product approximation
Write v for the selected curved branch norm after projecting the bath onto the free terminal sea. ST2990B,D and contraction give v≤.032²+e on sufficiently large rings. The unselected branch still has exactly the free bath. Reflecting the opposite purification about that bath vector therefore gives overlap 1−v² directly for curved evolution. The same two-endpoint Bayes lower bound on disk minimax risk is (1−100000v²)² when the bracket is positive.

Use ST2990E's signed analyzer projected on translated χ. Rail control preserves the population cancellation and equal complex transfer in both blocks even for curved evolution. The selected versus unselected matrix element of the packet projector times product parity changes by at most 2e by contraction. Linear packet averaging costs at most La relative to the latest pulse by C. Hence the response modulus exceeds .997·.98³·.707(.573²−La−2e)/2 for sufficiently large rings by OA2988E and strict numerical slack. A common response is calibrated on real unit references.

## TE2991E · NUMERICAL · Paid risk
[Rational replay](checks/control.py), [output](experiments/control.txt). e below .00007 and response above .107 give signal risk above .77 and joint risk below .015 by JB2989B with 45000 references and 55000 targets (degree 20 lower sum for the exponential denominator). Ratio above 51. Mean incident energy in E₀ units is 1/(4β)+4βπ²/(3a²) by reality and C, within four of 2.5·10¹⁹. The carrier term drops by 10³⁸ relative to ST2990A. This compares sufficient designs, not minima.

## TE2991F · PROVED · Ideal transfer cost
For either incident or translated mode h, couple a degenerate auxiliary port to its free orbit h(t) with off-diagonal column λ(t)h(t) and adjoint, λ=(π/a)sin²(πt/a) over duration a. Anchor the orbit at preparation end or readout start. In the free picture the fixed swap generator integrates to π/2, giving exact transfer up to phase. Use parallel orthogonal copies to preserve rails. This assumes disconnected propagation outside transit. Peak norm π/a and derivative norm at most π²/a²+(π/a)(24β/a²+4/a+1/(4β)) follow by C and the free generator. The port supplies a prepared electron and the drive supplies energy. This construction prices operator strength and slew only. Free tails require extended access.

## TE2991G · OPEN · Localization
Can spatially local port couplings with bounded drive replace the free-orbit swaps at a specified error? No hardware or general Pauli reconstruction conclusion follows.
