# A common coherent environment with private routing
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CB2578](../phase-2578-coherent-bath/LAW.md), [FM2577](../phase-2577-frequency-memory/LAW.md), [earlier twirl](../phase-973-hidden-memory-drift/FINAL-MEMO.md). Reopen one-bank locality by averaging the two-bank interaction before giving either receiver access. The channel identity is a direct character calculation.

## SB2579A · CONDITIONAL · Interface
Keep CB2578's decoded inputs, fixed schedule, binary frequency flags, classical frequency memory, common delay, analyzer coins and detectors. Now the same persistent bath is controlled by both rail occupations in each slot. Write W_h for the bath unitary on rail word h in {00,01,10,11}, allowed to vary with slot but independent of frequencies and source phases. The bath is initially independent of all emitted banks and source randomness. Intervening bath dynamics may be included by dilation. There is no feedback or receiver intervention during the prescribed channel. In each slot choose two fresh independent fair bits m, apply X on each corresponding rail qubit, apply the shared collision, undo the flips and erase m. The mask log is unavailable even after the experiment. Delay routing remains independent. Assume

    G = (1/4) Σ_h W_h* W_(h xor 11) ≥ c I

at every slot. G is Hermitian by pairing complements. Here c>0. This condition concerns the average complement, not all path pairs. Local receivers may access both complete frequency banks locally after the prescribed processing, including quantum memory within each bank. They cannot deliberately use the bath as a communication device.

## SB2579B · PROVED · Full-history simulation
Combine all T slots before measuring, since their settings are fixed or drawn independently and previous outputs never return. Before masks the controlled unitary on the rail string H has bath word V_H, the chronological product including bath evolution. Expand with K_k=2^(−2T) Σ_H (−1)^(k·H) V_H. After undoing a mask string M the unitary is

    Σ_k (−1)^(k·M) Z^k tensor K_k,

where Z^k is the product of individual rail phase flips. Binary character orthogonality eliminates every unequal pair of indices on averaging M. Thus for any bank state ρ, including label and reference systems, with independent bath σ, the joint output is

    Σ_k Z^k ρ Z^k tensor K_k σ K_k*.

The weights Tr(K_k σ K_k*) sum to one by Parseval and do not depend on ρ. A classical draw followed by local phase flips therefore simulates the entire reduced channel, with arbitrary correlations across slots. Even handing the final bath to one side can be simulated by preparing its conditional state locally. Splitting an entangled bath between receivers is excluded. Consequently FM2577B still bounds the local comparator by allowing it to ignore these disturbances. The proof needs no product assumption on V_H, only the digit controls and independent masks. It is also a no-go for inferring a nonclassical origin of the reduced channel from this averaged record alone.

## SB2579C · PROVED · Conditional response
Condition on the frequency sequence and past analyzer records as in CB2578B. For the fresh 10,01 entry the multiplier before averaging is Tr(σ_k W_(01 xor m)* W_(10 xor m)), with σ_k the conditional pre-collision bath state. Its mask average is Tr(σ_k G)≥c. Populations do not change. Thus CB2578B–C applies unchanged, with the same martingale variance, radial bound and delayed gate allowance. Averaging the entire history for the local ceiling and only the fresh coins for the joint risk are compatible because neither receiver receives the mask log.

For example take W_xy=V^y U^x with U=(4I+iX)/√17 and V=(4I+iZ)/√17 acting on a single retained bath qubit. X and Z are Pauli matrices. The nonzero commutator follows from XZ=−ZX. Both Re(VU) and Re(V*U) equal 16I/17 by expansion, so G=16I/17 despite shared noncommuting dynamics. The two conditional rotations can each entangle a superposed path with a pure bath input not invariant as a ray. No reset is needed.

## SB2579D · NUMERICAL · Budget
Use d=128, a=.8, copy probability ≤.01, s=.98², B|τ|≤.003, BH=200000, 25000 signals and 25000 standards. Under G≥16I/17, the [certificate](experiments/control.txt) evaluates CB2578C with δ=.2. The squared chord minimax risk for β is below .00227, whereas every local PPT comparator has worst-case risk above .00398. This prices 100000 incident electrons in ideal banks and 100000 independent private rail-mask bits, excluding actuation errors and timing overhead. No full hardware budget is claimed.

## SB2579E · NO-GO · Public masks
Take W_11=exp(iπ/6)I and all other W_h=I. Then G=(1+cos(π/6))I/2 exceeds .85I. For each known mask the controlled gate puts the exceptional phase on a single computational basis vector. Acting on two balanced plus states yields a coefficient matrix of determinant ±(exp(iπ/6)−1)/4, hence an entangled pure state. This phase can also be mediated by a shared hidden qubit initially in zero: copy the A bit to the bath by controlled X, apply the exceptional phase conditioned on B and bath both one, then uncopy A. On the initialized subspace this returns the bath and gives the same phase (for bath input one the exceptional entry is permuted and G unchanged). Thus the flagged channel need not admit a local simulation even at positive contrast. This refutes a general public-key channel argument, not the specific risk bound for every possible restricted input.

## SB2579F · NUMERICAL · Replay
[Controls](checks/control.py) check the two-qubit character table, noncommuting bath matrices and the finite inequalities. No measured bath characterization or priority clearance.
