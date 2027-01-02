# Strong compactness and a two-resolvent search
## Record check
[Screen](bibliography/), [escape model](../phase-2652-essential-frames/LAW.md), [frame envelope](../phase-2745-real-graph/LAW.md), [parity cap](../phase-2746-parity-cap/LAW.md). Continue RG2745G using the finite signal rank to control distant graphs. This does not reopen the two-bit parity decision. Priority open throughout.

## TF2747A · CONDITIONAL · Experiment
Use real aperture columns W with W*W=I₄, signal projection P of real rank four and Q=I−P. Denote the real skew matrices of the normalized signal and midpoint forms by D=PDP and M, both contractions. Use the RG2745B singleton score F=(t+u+|p|)/2 with signed mixed Pfaffian p and skew block magnitudes t,u of W*DW. The result requires unrestricted real frames. At the Paper 02 efficiency the passive benchmark exceeds 1.11598 and PC2746G removes all competing event types except singleton and complement.

## TF2747B · PROVED · Limiting data
Take any maximizing sequence for this score with supremum f>1. Pass to weakly convergent columns W_n→W and convergent finite midpoint compressions. This follows by boundedness and a diagonal subsequence on a countable dense set. Put E_n=W_n−W. The limit signal compression is W*DW by finite rank. The defect Gram R=lim E_n*E_n=I−W*W is positive and the skew remainder N=lim E_n*M E_n satisfies |N_ij|≤√(R_ii R_jj) in every orthonormal basis. Mixed terms vanish weakly. Rotate the four indices to write W*DW=diag(tJ,uJ) with J having upper entry +1. Then |p|≤t+u by contraction. Thus t,u>0 and tu≥t+u−1≥f−1. In particular PW is invertible onto the signal. Also |p|>0.

## TF2747C · PROVED · Defect stripping
For 0≤s<1 replace the sequence by W+√(1−s) E_n and right-normalize by the inverse positive square root of its Gram. The limiting Gram before normalization is I−sR, the midpoint compression loses sN and the signal compression stays fixed. Every resulting limiting score is ≤f. Write i=R₁₁+R₂₂ and j=R₃₃+R₄₄. The derivative at zero of the normalized skew sum is (ti+uj)/2. Indeed the normalizer has derivative R/2. For an invertible skew matrix A the derivative of half the trace norm is half the Frobenius pairing with its polar factor, here diag(J,J). This follows by differentiating the positive square root squared and tracing after multiplying by its inverse. Repeated singular values cause no exception.

The mixed Pfaffian transforms by the determinant of the normalizer, with derivative (i+j)/2. Its raw derivative is −uN₁₂−tN₃₄. Thus the derivative of F is bounded below by

    [ti+uj+|p|(i+j)−ui−tj]/4 = [(f−u)i+(f−t)j]/2 ≥ (f−1) tr R/2.

This forces R=0. The extracted subsequence converges strongly and its limit attains f. This argument works even for a noncompact midpoint. It uses finite rank of the contrast essentially.

## TF2747D · PROVED · Endpoint control
At unit score compactness can fail. Take D with blocks J,J on the signal, zero elsewhere, M zero on the signal and repeated J blocks on the tail. These give valid skew contractions M±δD for 0<δ≤1. One signal block and a moving orthogonal tail block give score one. To see maximality, use the principal angles of PC2746C. Put A=c₁c₂, B=c₃c₄ for decreasing cosines. The skew sum is at most A+B because the squared entries of signal D mix the three perfect matchings (opposite entries have equal squares and row sums of squares are one). Hence t²+u²≤A²+B² by sorting and tu=AB. The mixed coefficient is at most A s₃s₄+B s₁s₂ by PC2746E with zero cross block. Since s_i s_j≤1−c_i c_j, F≤A+B−AB≤1. The moving frames have no strongly convergent subsequence.

## TF2747E · PROVED · Stationary tail
Choose a maximizing frame in the block convention of B. Let σ=sign p. Perturb just the two columns W₁ of the first block by arbitrary tail columns H and normalize all four columns. The raw D compression is unchanged. With R replaced by −(W*δW+δW*W) in the normalization derivative, the variation of twice the score is

    −(2f−u)〈QW₁,H〉 + σu〈QMW₁ J*,H〉

in real Frobenius pairing. The second term differentiates the raw first midpoint entry. Interchanging blocks gives the other equation. Set Z_i=PW_i, X_i=QW_i and q₁=σu/(2f−u), q₂=σt/(2f−t). Therefore

    X_i = q_i (I−q_i L)⁻¹ Q M Z_i J*,     L(H)=Q M Q H J*.

Here L is a contraction on pairs of tail columns. Both ratios have modulus at most 1/(2f−1)<1, so the geometric series converges in operator norm.

## TF2747F · PROVED · Compact search
In Paper 02 take b=1.11598. Search over real 4×4 Z with Z*Z≤I and two real q_i in [−1/(2b−1),1/(2b−1)]. Construct W=Z+X by E, identifying the signal with its orthonormal coordinates. Impose W*W=I and Z*DZ=diag(tJ,uJ) with t,u≥0. This closed subset of a compact box suffices exactly. Every feasible point is physical and B–E put a global optimum inside. One can also require the two ratio identities with the computed score ≥b and either sign consistent with p. Thus even the distant search requires at most 18 real parameters, with the continuum entering through two bounded resolvents. No uniqueness or equality with the passive optimum follows.

## TF2747G · NUMERICAL · Uniform truncation
Using powers zero through 159 of L, each tail pair has Hilbert–Schmidt remainder bounded by (3/2) q^161/(1−q) for q=1/(2b−1), since ||Z_i||_HS≤√2. [Exact arithmetic](checks/control.py) gives [less than 3·10⁻¹⁴](experiments/control.txt) and tests the derivative algebra. This is a tail error only. A certified global comparison must still handle moment evaluation, constraints and the neighborhood of equality.
