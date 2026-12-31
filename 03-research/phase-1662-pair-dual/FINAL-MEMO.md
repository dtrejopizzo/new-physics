# CLOSED · A collective Gaussian program beats disjoint Bell pairs
## Record check
[Screen](bibliography/). Reopen [1661 C](../phase-1661-one-qubit/FINAL-MEMO.md). Adaptive extension and reported square selected during analysis. Priority OPEN.

## PD1662A · PROVED · Dual certificate
Use the ideal product Bell channel at t=1/2 of [1660 A](../phase-1660-separable-ceiling/FINAL-MEMO.md). A flag F (combined probability 1/4) carries a corrected qubit. The Pauli block P (3/4) has center D=diag(9,1,1,1)/12 in normalized I,Z,X,Y coordinates. Its whitened derivatives are right multiplications by X,Y. For F they are ordinary Pauli matrices. Refine by the two independent charge labels. FF has central trace at most 8/3 by 1661 A. For FP and PP order P first. Let A be the sum of the two whitened X derivatives on their separate factors, and similarly for Y direction. The product derivative rule gives exactly these sums. Each normalized posterior ensemble member from 1660 A now has score vector s of expectations of these sums. Its norm is at most two by testing unit directions.

Seek a Hermitian majorant K commuting with simultaneous axis rotations and satisfying
    K + z² I − 2z A ≥ 0,    0≤z≤2.
Rotating toward s and taking z=|s| bounds |s|² by the expectation of K. Averaging costs tr(D_pair K). Use the P basis I,Z,(X+iY)/√2,(X−iY)/√2 and F basis spin up, down. Under conjugation by exp(−iθZ/2) on matrices and its ordinary action on F, twice the phase weights are (0,0,2,−2) and (−1,1) respectively in units of iθ. Both X derivatives rotate into the same transverse direction. Only equal total weight entries of K are needed.

[Exact verifier](checks/local.py). Congruence scale each of the last two P basis vectors by 1/√2. In scaled coordinates the identity is diag(2,2,1,1)/2 and right X links I to the two last indices with entries 1/2, Z with 1/2 and −1/2 since ZX=iY. F needs no scaling. Product identity and derivative become M/4 and X/4 in code. The trace weights after inverse scaling are (9,1,2,2)/12 and (6,6)/12. Witness entries are lower triangular within equal weights, lexicographic product order, in millionths. They were located by exploratory log determinant barrier search on eleven nodes. No optimality or floating point accuracy is assumed.

At z=l/5 for l=0,...,10 the code tests the pencil for this witness plus 0.0001 identity, multiplied by four million. Fraction-free elimination checks exact divisions and all positive leading minors. Between nodes linear interpolation overestimates the quadratic by at most .01 identity. Adding .0101 to the original witness therefore suffices throughout. [Fractions](experiments/local.txt) give per-use trace upper
    J=(8/3+6 FP+9 PP)/32=1324273973/1536000000 < .863.
This excludes matching the Gaussian collective limit 10/9 of [1652 B](../phase-1652-coherent-partner/FINAL-MEMO.md). The certificate need not be tight.

## PD1662B · PROVED · Adaptive transport
For each fixed pair POVM pull back to the two input spins. Relative to the center each likelihood is 1+z with z=s·r+rᵀBr, B symmetric, r=(x,y), ρ=|r|<1. For continuous records take the effect density relative to the center. For unit n, nᵀBn is an expectation of σ_n tensor σ_n in the normalized input effect, so ||B||≤1. Positivity at ±n gives |s·n|≤1+nᵀBn, hence ssᵀ≤2(I+B) by squaring. Therefore ||2B−ssᵀ||≤2 and ||4B−ssᵀ||≤4. Also 1+z≥(1−ρ)² by the input eigenvalues.

With d=2Br the exact Fisher integrand is
    |s+d|²/(1+z)=|s|²(1−z)+2s·d+|d−sz|²/(1+z).
The linear part is sᵀ(4B−ssᵀ)r. The remaining numerator norm |d−sz|≤2ρ+2ρ². Average at center, use E|s|≤√(2J), and divide by two. The per-use trace is bounded by
    J + 2√(2J)ρ + [2+(2+2ρ)²/(2(1−ρ)²)]ρ².
This is uniform over all settings chosen from previous classical results. Conditional scores have zero mean so their energies add. Singletons satisfy the same proof with B=0, E|s|²≤2/3 and linear coefficient at most (2/3)/2 since |s|≤1. Thus arbitrary adaptive choices of one or two fresh outputs per batch are covered at fixed total N, without quantum links across batches. This excludes delayed matching after inspecting a pool of flags or retaining a quantum carry while processing other copies.

## PD1662C · CONDITIONAL · Finite comparison
Apply the product cosine prior of 1656 A on [−R,R]². Eρ²=(2/3−4/π²)R², Eρ≤.512R, ρ≤1.415R. The code integrates the preceding bound using √(2J)≤1.33, then applies integration by parts as in 1656. Compare to the actual collective meter upper of 1652 B with H=5/9, s=500, capture 1−10⁻¹² and register error ≤101·10⁻⁹. This Gaussian designation describes the bath program with retained partners, not a restriction to Gaussian measurement operations.

For N=50000 and R=.08, scaled worst squared error is at least 3.840709 for every disjoint Bell batch policy versus at most 3.645530 for the Gaussian collective strategy. This saves at least 5.0818 percent relative to the pair optimum under the trusted assumptions. At R=.17 these bounds overlap. This separates resources, not hardware feasibility or general one-qubit memory. Next test larger batches or overlapping memory. All gates OPEN.
