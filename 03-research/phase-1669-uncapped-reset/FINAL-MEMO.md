# CLOSED · Finite separation without a pulse cap
## Record check
[Search](bibliography/). Reopen [1668 C](../phase-1668-midpoint-optimum/FINAL-MEMO.md) at unrestricted angle. The polynomial coefficient 1/2 and extra reading counts were selected after exploration. Priority OPEN.

## UR1669A · PROVED · A projection valid at every angle
Use [1666 A](../phase-1666-strong-control/FINAL-MEMO.md), with H=3/5. All expectations below condition on the past. From the three [1664 rows](../phase-1664-joint-ramsey/FINAL-MEMO.md) use attenuation a, phase derivative b, loss d=1−a². Simultaneously reversing a,b to make a nonnegative preserves all moments below. Put
    μ=E d, B=E b², C=E ab, D=E a²d, F=E abd, G=E a²d².
Then for every real pulse angle
    C² ≤ (H+μ/2)D,    (μ−B)D²+2CDF−C²G ≥ 0.
Consequently λ=C/D gives ξ=b−λad with E aξ=0 and E ξ²≤μ. When D=0 set λ=0 since C=0 and B≤μ by endpoint positivity.

Exact polynomial proof. Set x=cos(2θ/5), w=1−x², t=pq where p,q are the two strictly positive Pauli weights in sixteenths, Z=16t. In each row a is a polynomial divided by its weight and b is sin(2θ/5) times another such quotient. The flag uses denominator one and multiplicity four. Use T₅,T₃,U₄,U₂ as in 1664 C. The [verifier](checks/local.py) accumulates integer numerators M,B,C,D,F,G representing the moments in order as
    M/Z, wB/Z, sin(2θ/5)C/Z, D/(Zt²), sin(2θ/5)F/(Zt²), G/(Zt⁴).
Clearing positive denominators gives the two polynomials tested in code. For each dyadic interval [l,r]/2^depth the code substitutes (l+(r−l)y)/2^depth and clears the common dyadic denominator. Each resulting power coefficient c_i contributes c_i binom(n−i,j−i) to the jth Bernstein coefficient times binom(n,j), by multiplying y^i by (y+1−y)^(n−i). Nonnegative sums certify the interval including endpoints. [Replay](experiments/local.txt) covers [−1,1] in four and eight leaves. No angular grid or division at a revival is used.

## UR1669B · PROVED · Finite block bound
For a single block use the forward vectors P_i, backward tests and tangent metric of 1666. Allow arbitrary predictable pulse angles, qubit rotations, stopping and terminal decoding. Write n for expected block length conditional on the starting transcript. The horizon is bounded. Only the final memory instrument can read the qubit during this block. Electronic charge and Ly are available throughout. Decompose X injections b into ξ, (λ−λ₀)ad and λ₀ad, with λ₀ the projection of λ onto [−√(H/D),√(H/D)] for D>0, zero otherwise.

The first part costs at most one in root mean squared terminal tangent norm. Indeed the metric cross term vanishes conditionally by E aξ=0 as in 1665 B, and the squared increment costs ≤μ|P_i⊥|² in expectation. Summation uses the telescoping forward purity budget. For the second part the squared backward bound of 1666 A costs at most
    E Σ (λ−λ₀)² a²d |P_i⊥|² ≤ (√(H+1/2)−√H)².
Here (λ−λ₀)²D≤(√(H+μ/2)−√H)² and dividing this last expression by μ gives an increasing function on (0,1] by rationalization. Both arguments use predictable inclusion of the next slot.

For the last part use u_i=d_i h_i, with h_i the smaller squared transverse sine of the forward and backward vectors, and T=Σu_i. Put W_i=λ₀² a_i² d_i. The absolute normalized pairing is bounded by
    Σ √(W_i u_i) exp(−(T−u_i)/2)
by the projection and product inequality of 1666 B. Cauchy bounds its square by T exp(−T) Σ W_i exp(u_i). Since E W_i≤H conditionally and every row probability is at least 1/8, W_i≤8H. Use exp(u)≤1+(e−1)u on [0,1]. Uniformly over terminal tests the square is thus at most
    Σ W_i/e + 8H(e−1)·4/e² ≤ Σ W_i/e + 5
using max T² exp(−T)=4/e² and (e−1)/e²≤1/4. Taking expectation and adding the three root bounds yields an X root information ceiling
    √(Hn/e+5) + 1 + √(H+1/2)−√H.

Across at most M blocks with complete measure-and-prepare boundaries and N total uses, pad by empty blocks if needed. The electronic history has zero conditional X score within each block. Classical score energies add by conditional centering and Cauchy bounds the sum of the square roots using the total expected length N. Y costs at most NH by contraction of the input sum score. The per-use joint trace therefore satisfies
    tr I/N ≤ H + [√(H/e+5M/N) + (1+√(H+1/2)−√H)√(M/N)]².
There is no constraint on the magnitude of the controlled score rotations. The interaction generator and departing measurement are fixed.

## UR1669C · CONDITIONAL · 50000 uses
Use the [1668 C](../phase-1668-midpoint-optimum/FINAL-MEMO.md) lower .832576 for one partial reading and one final reading. The [outward bounds](experiments/local.txt) for complete readings including the final one are .828569 at M=2 and .831977 at M=4. Thus even three adaptive full resets plus terminal decoding cannot match the partial strategy at the center. Five readings give .833377, inconclusive. The code uses a lower Taylor sum for e and upper rational square roots, subtracting a verified lower for √H.

This is a local two-parameter comparison with the same ideal Bell channel, known half power and trusted controls. It does not handle arbitrary memory instruments, unrestricted reset counts, noncentral risk or device cost. Next test whether the separation survives a genuinely unknown signal away from the center. All gates OPEN.
