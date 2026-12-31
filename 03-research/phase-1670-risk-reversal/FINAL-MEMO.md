# CLOSED · From Fisher separation to a risk reversal
## Record check
[Screen](bibliography/). Reopen [1669 C](../phase-1669-uncapped-reset/FINAL-MEMO.md). Radii, alias integer and slower angle selected during analysis. Priority OPEN. Throughout use N=50000 independent equatorial sources, ideal known half-power Bell outputs, full classical records and summed squared error on the square of half-width R in Bloch units. The fixed midpoint is [1668 C](../phase-1668-midpoint-optimum/FINAL-MEMO.md), r=.32 with the optimal rotation there.

## RR1670A · PROVED · A small-square transfer
Every protocol induces an input POVM. Relative to center, its likelihood is the normalized effect expectation of (I+xX+yY) tensor-powered N times. For a general outcome space use the effect density relative to center probability. This map contracts normalized Hilbert-Schmidt norm into classical L² by state Cauchy and completeness. Distinct Pauli words are orthogonal before contraction. Write v=(x,y), t=NR² and T for the classical score vector at zero, F its second moment. The likelihood decomposes into 1+v·T plus even and odd remainders of L² norms at most 1.5t and 1.2t^(3/2) respectively: squared tails from degrees j=2,3 are bounded by (2t)^j/[j!(1−2t)] by the binomial expansion. Use t≤.000125.

For the uniform four-corner prior the mixture likelihood is ≥(1−2R²)^(N/2)≥1−t. Indeed opposite input tensors commute and their product is scalar, so their arithmetic mean dominates their geometric mean. The sign-weighted likelihood averages for the two coordinates have vector L² norm at most R√tr F+1.2t^(3/2), by orthogonal projection onto the two sign functions in the prior variable. Conditional expectation minimizes integrated squared error. Thus any experiment with tr F≤NJ has minimax risk at least
    2R²−NR⁴ (√J+1.2t)²/(1−t).

For the fixed midpoint use estimate R²T. Its Fisher matrix is diagonal and its score is odd under global sign reversal. Indeed rotating both spin frames by π about X flips y and the departing signed Ly outcomes while preserving the X control. Rotating about Y flips x and the controlled generator. Conjugating the memory by its initial polarization Pauli exchanges paths, flips both quadrature signs and conjugates the feedback angle to its negative. These relabelings preserve the Bell channel by the conjugate rotation on the retained partner. Thus even remainders have zero pairing with T and odd ones with |T|². Also tr F≤2N and E₀|T|⁴≤12N²: each component is an effect expectation of a sum of input Pauli spins with normalized fourth moment 3N²−2N, so apply scalar Jensen in its spectral basis.

The leading risk is |v|²−2R²vᵀFv+R⁴ tr F, maximal at corners since diagonal entries are at most N. Odd likelihood errors add at most 2R²√2R√(2N)·1.2t^(3/2), and even errors at most R⁴√12 N·1.5t. Their sum is below 11t NR⁴. Hence the worst risk is at most
    2R²−NR⁴ (.832576−11t).
[Exact check](experiments/local.txt) separates this from the 1669 lower at R=.00005 for two full readings and R=.00002 for four. These are extremely small improvements relative to the zero-estimate risk. The result is a strict minimax comparison, not a practical precision claim.

## RR1670B · PROVED · A phase alias survives the departing record
Take R=.09 and y=0. Let L=N/2, z=2θ with z²=.86/(.6L) as in 1668. Put c=E cos(z Lx), b=E Lx sin(z Lx) at center. Select
    x₀=(c/b) tan(3π/L).
Using 1−Hz²/2≤c≤1, Hz−z³/6≤b≤Hz with H=.6, and 3.14<π<22/7 gives .082937≤x₀≤.083016 by the check. The average segment coherence (c+i b x₀)^L is real. Both signs therefore give exactly the same memory-only record.

For the full record use [1664 A](../phase-1664-joint-ramsey/FINAL-MEMO.md). The departing record on this line has identical iid weights under either sign for any incoming memory. Conditional on it each segment preserves populations and multiplies coherence by Z=Π(a_j+i b_j x₀) or its conjugate. Single factors have modulus at most one by positivity. Their variance is at most
    V=(4.24 θ²)²+2θ²R²
since 1−4.24θ²≤a_j≤1 and 0≤b_j≤2.8θ by the table, using the range-squared over four bound. Independence and difference of Lth powers give E|Z−E Z|²≤LV. Thus E|Im Z|≤√(LV). For any common input qubit the trace distance after the two conditional channels is at most |Im Z| by the off-diagonal difference. Replacing one segment at a time and using trace-distance contraction through the midpoint instrument including its classical sign bounds total variation of the entire record by 2√(LV)≤.153589. No restriction on classical decoding is needed.

For the two equally likely signs, posterior mean squared divided by x₀² averages to at most total variation because squared posterior imbalance is bounded by its absolute value. Worst squared error on the square is therefore at least x₀²(1−TV)≥.005822089 for every estimator on this fixed design.

## RR1670C · CONDITIONAL · One slower reading wins on the broad square
Use a single Ramsey segment with z=2θ=1.4/(HNR), initial transverse polarization and terminal phase quadrature S. Tracing the departing records gives E S=Im(c+i b x)^N independently of y by the X symmetry. For x≥0 the accumulated argument lies between 1.39 x/R and 1.41 x/R by the same Taylor bounds and u−u³/3≤arctan u≤u. The modulus is at least 1−NHz²/2. Concavity of sine up to 1.41 gives E S≥.9 x/R, with odd symmetry for negative x. Thus estimating x by RS/2 costs at most .35R². The departing Ly sum divided by its known total y slope is unbiased with variance at most 1/[N(H−z²/2)²] by the conditional mean and unit norm in 1667 A. The total upper .002890556 is less than half the fixed midpoint lower.

This reversal concerns the center-tuned design. It does not exclude retuning a partial intervention, prove global nonidentifiability of the full record or certify hardware. Next test multiscale controls with explicit ambiguity resolution and unknown gain. All gates OPEN.
