# CLOSED · Unmasked two-rail reconstruction before terminal loss

## Record check

[757](../phase-757-spectator-array/FINAL-MEMO.md) assumes long hops and blind reported labels. Here all physical labels are available to both competitors. [754](../phase-754-interacting-loss-budget/FINAL-MEMO.md) is not a lower bound for this comparison. Use a separate estimation proof. [Search](bibliography/README.md) incomplete. Aspect ratio, error split, prior, numerical thresholds and use of the first surviving label are post-design. [Exact check](checks/risk.py), [receipt](experiments/risk.txt).

## UDR1 · CONDITIONAL · Six-electron transfer to adjacent rails

Use the confined Dirichlet continuum of [756](../phase-756-confined-collisions/FINAL-MEMO.md) and the fixed Coulomb kernel and units of SPA1. Six registers at pitch D, now only rails 0 and 1 separated by D per register. One electron per register, w/D≤.004, orbital ground states, register 0 carries the disk ρ=(I+xX+yY)/2 with Pauli matrices X,Y and x²+y²≤1. The other five start at label zero. All fifteen interactions remain on. Time is in ℏ/E and energy in E. Hopping is solely within adjacent doublets. The same bounded perturbation argument applies to the kinetic operator on the sine-series domain of CCG1.

At zero longitudinal displacement define b_r=1/r−1/√(r²+1). The energy difference of rail one relative to zero at site j with all others at zero is B_j=−Σ_{i≠j} b_|i−j|. Permanently bias rail one by −B_j−Δ_j where Δ_0=0 and Δ_j=2Σ_{r=1}^j b_r. Indeed changing a previous neighbor from zero to one reverses its contribution from −b_r to +b_r. Each b_r is positive. The check gives .58<Δ_j<1 for j=1,...,5, hence |B_j|<1 by splitting left and right sums. Bias magnitudes are below 2.

Apply a first resonant pulse of duration π/2 with Hamiltonian ±X/2 or ±Y/2 to map the requested coordinate basis onto labels 0,1, with 0 the positive endpoint. Then address j=1 through 5 in order with Ω_j X/2 for π/Ω_j where Ω_j=Δ_j/√3. In the square-pulse reference all earlier labels are s and later ones zero. The detuning is zero when s=1 and −Δ_j when s=0. Exponentiating the traceless doublet Hamiltonian gives rotation angle π for the first case and 2π for the second. Induction gives six copies of the basis label, up to phases on the two branches. Superpositions become correlated strings, not six independent qubits.

Use linear ramps of length .0005 at each end within every pulse slot. Hopping norm ≤1/2, slew ≤1000 in units E²/ℏ. The integrated norm difference from each square pulse is at most .00025. As in SPA2, all orbital perturbations together are bounded by h=15(.004)²/2. Write T for the last five reference durations. The check uses integer square roots at scale 10¹² with outward subtraction, π<22/7 and √3<1.733. Total duration T+π/2<42. Duhamel gives first-pulse vector error d₀≤π h/2+.00025 and later error d₁≤T h+.00125.

The first error can change branch probabilities by at most d₀ in total variation by pure-state trace distance. All subsequent Hamiltonians commute with register 0 label, as do occupation effects. Dephase that label after the first pulse without changing statistics. Given either label and any conditional orbital state the other registers are still on zero. The ideal later circuit maps this entire subspace into the correct string. Projecting the actual unitary onto its orthogonal complement bounds the conditional wrong-string probability by d₁², using the operator norm Duhamel bound. This distinction avoids treating a coherent error in the initial basis rotation as a squared probability.

## UDR2 · PROVED · Uniform risk in the stated experiment

Grant terminal independent common transmission q in [.09,.094], unknown to the estimator, on all occupied rails. No false clicks or register confusion. After survival allow a wrong binary label with conditional probability ≤.0005 for the selected survivor, uniformly over strings and survival sets. Use independent fresh trials with fixed response. All twelve outputs are available without masking. Take the sign of the lowest-index surviving register whenever at least one survives. The survival event has probability L=1−(1−q)^6 independent of the pattern. Thus even after conditioning the sign mean differs from the desired coordinate by at most 2(d₀+d₁²+.0005)<.001949. No pilot is needed to estimate q. The specified control and readout tolerances are assumptions, not inferred from these records.

Average successful signs separately for N=50000 preparations per coordinate, returning zero on an empty sample, then project the pair onto the unit disk. For K binomial successes use conditional variance ≤1/K for K>0. For integer k≥1,

    1/k ≤ 1/(k+1) + 3/[(k+1)(k+2)]

by clearing denominators. The expected first term is at most 1/[(N+1)L] by binomial integration. The expectation of 1/[(K+1)(K+2)] is at most 1/[(N+1)(N+2)L²] by shifting each binomial coefficient up by two and summing. The empty event costs at most one per coordinate. Therefore, with L₀=1−.91⁶, total squared risk is bounded above by

    2 { 1/[(N+1)L₀] + 3/[(N+1)(N+2)L₀²]
        + 4(d₀+d₁²+.0005)² + (1−L₀)^N } < .000102.

Disk projection only decreases squared distance to the true point. The bound uses 100000 signal electrons and 500000 ancillary electrons. Physical labels are informative even singly. This leaves the blindness hypothesis of CARL1.

## UDR3 · PROVED · Collective and separate passive minimax floors

Grant the passive comparator the same input budget M=100000, arbitrary independent ancillary states in orthogonal modes, parameter-free passive linear mode mixing before the same uniform loss, all raw records, exact calibration, no label errors and any measurement after loss. No pre-loss measurement, nonlinear coupling, protected output rail or parameter-bearing ancillary preparation. Allow global fixed passive mixing across copies. Uniform vacuum attenuation commutes with the passive unitary by rotating the vacuum ports. The single-electron inputs in disjoint register spaces therefore independently become either vacuum or the original qubit, with orthogonal erasure flags. Grant the flags and arbitrary joint measurements of the survivors. Ancillas independent of the signal after commuting loss cannot improve this already unrestricted measurement experiment. Even products of fermionic density matrices on disjoint fixed-number registers have ordinary tensor statistics via ordered wedge embedding. This also bounds protocols using separate fresh passive shots with classical feedback, since those can be simulated on flagged inputs.

Here is a direct information argument for arbitrary collective readout. Put r=(x,y,0), and write σ for the Pauli triple. On the interior, for coordinate i the self-adjoint score operator

    L_i = σ_i + r_i (r·σ−I)/(1−|r|²)

has zero mean and (ρL_i+L_iρ)/2=∂_iρ by Pauli multiplication. Its mean square is 1+r_i²/(1−|r|²). On k copies the sum over sites solves the product derivative equation and its mean square is k times the single-copy value by the zero means. For effect A the probability derivative is Re Tr(A L ρ_product). Hilbert–Schmidt Cauchy–Schwarz bounds its square by Tr(Aρ_product) Tr(A Lρ_product L). Sum over effects to obtain the classical information bound, also valid by integration using the trace measure of a general POVM in finite dimension. Thus for |x|,|y|≤a the classical Fisher trace after averaging flags is at most 2Mq/(1−2a²).

For separate single-copy measurements sharpen the factor two to one. Write effects as w(I+v·σ), |v|≤1, Σw=1, Σwv=0. Their total Fisher trace is at most Σw/(1+r·v) ≤ Σw(1−r·v)/(1−|r|²)=1/(1−|r|²). Conditional score increments have zero mean so the same factor applies to adaptive separate trials. This sharper result excludes joint quantum memories across inputs.

Use independent prior densities cos²(πt/(2a))/a on [−a,a] with a=1/5. They vanish at the boundary and each has score second moment π²/a² by differentiation and integration. For any estimator first project into the disk. Integration by parts in each coordinate gives expected dot product of estimation error with the combined prior and likelihood score equal to two. The score cross term vanishes by conditioning on the parameter. Cauchy–Schwarz therefore bounds worst-case total squared error below by

    4 / [c M (.094)/(1−2a²) + 2π²/a²],

where c=2 for collective and c=1 for separate readout. The respective floors exceed .00019 and .00037. These are minimax bounds, not pointwise inequalities. In particular the uniform upper bound for the interacting protocol is strictly below both floors.

## Limit and next dependency

The resource is transfer of a selected basis label into several carriers before erasure. Direct ideal measurement before loss followed by classical repetition also works. The advantage says nothing about exceeding the input quantum information, intrinsic uncertainty or contextuality. It uses stationary confined rails, ideal loading, a static geometry with known detunings, independent terminal losses and no intrinsic decoherence. It does not establish a device-level advantage for free incident packets or close gate IV. Next price deviations from exact detuning, correlated loss and an early physical readout at matched resources.
