# CLOSED · Calibration is a distinct inverse problem

## Record check

[926](../phase-926-slew-aperture-loader/) assumes known transfer. [327](../phase-327-transfer-ambiguity/) motivates separating upstream uncertainty. [924](../phase-924-harmonic-charge-paths/) prices the supplied pair phase convention, which does not calibrate an unknown transfer by itself. [Search](bibliography/), [exact controls](checks/pilots.py), [receipt](experiments/pilots.txt). No priority inference.

## PTTX1 · PROVED · Calibration theorem and model

Use the uncapped parity source, vacuum loss and anchored moment M>0 of 920. At resolution d take m=O(d) outputs and an unknown fixed contraction

    T = C R U,

where R is 926's time restriction on the compact band, C is a contraction from the aperture into m sites, and U is any unitary on the first d Dirichlet sine modes extended by identity. Global output phases are allowed. Assume publicly specified bounds: for each of the first d sines there exists a vector v of norm ≤L=exp(K d log(d+1)) with ||T*v−s_j||≤exp(−B d), B fixed sufficiently large for 923, K sufficiently large. Only the bounds are given, not these vectors. This class contains 926's loader with arbitrary such U: synthesize U s_j by linear combination at cost ≤√d times the previous norm and error, first choosing larger constants. It excludes dead channels. U is an upstream mode converter, not derived from a local slew error.

Use independent source shots and separate single-electron calibration calls. A pilot may coherently split one electron between the transfer and one trusted bypass of known unit amplitude in the output phase convention. Assume known pilot preparation, stable phase alignment, calibrated output processing and a fixed transfer throughout. All pilots including misses count. With total budget N and d=floor(c√(log N/log log N)) for sufficiently small fixed c:

* exp(O(d log d)) pilots suffice for worst expected source half trace error O(1/d), preserving the 924–926 span and order.
* For any fixed target constant A>0, achieving error ≤A/d uniformly requires exp(Ω_A(d log d)) pilot calls even with unlimited separate source shots. This converse uses upstream mixing.
* Without bypass or any input coherence between different transmitted charges, even infinite calibration can leave a constant floor.

Thus the pilot cost has matching logarithmic order in this model, and is N^o(1). There is no assertion about small N.

## PTTX2 · PROVED · Learning the relevant transfer

For unit output vector y, R*C*y is a Fourier integral on |t|≤a of a function of L² norm ≤1. Taylor truncation on the band at degree J has uniform error ≤√(a/π) a^(J+1)/(J+1)!. Applying U* adds a combination of the first d sines with coefficient norm ≤2. Their Taylor remainders are ≤(πd/2)^(J+1)/(J+1)! each. Thus every T*y is within δ=exp(−(K+2B+5)d log(d+1)) in L² of a polynomial of degree J=d² for all sufficiently large d. This holds uniformly without knowing U.

Choose real polynomials p_l orthonormal for weight w(x)=1−x² on [−1,1], l=0,...,J. Probe f_l=w p_l / ||w p_l||₂, which vanishes at the endpoints. The conversion from weighted to ordinary norm on degree J costs at most 3(J+1): a polynomial P satisfies ||P||∞≤(J+1)||P||₂/√2 by expansion in normalized Legendre polynomials. For completeness the ordinary Legendre bound |P_j(x)|≤1 follows for j>0 by differentiating P_j²+(1−x²)(P_j')²/(j(j+1)), whose derivative is 2x(P_j')²/(j(j+1)) by the Legendre equation (differentiate Rodrigues' polynomial, or differentiate (x²−1)((x²−1)^j)'=2jx(x²−1)^j a further j+1 times). Its endpoint values are one. Discarding two endpoint strips each of width 1/(2(J+1)²) therefore retains at least half the ordinary squared norm, with weight at least that width. This proves the conversion.

For a uniform pilot time moment one may attenuate each transmission amplitude to α=1/(10(J+3)^3) and place the remainder in the bypass. Indeed ||f_l'||₂≤(J+3)^3: in the ordinary normalized Legendre basis of degree n=J+2 the derivative matrix is strictly triangular, each entry bounded by 2n+1 by integration by parts (the interior term vanishes against the higher degree polynomial). Its Frobenius norm is ≤(n+1)(2n+1). Thus the transmitted contribution to the second moment is bounded. Assume a fixed finite-duration-moment bypass pulse. This is a count of pilots, not a circuit for preparing them.

With input amplitudes α on f_l and β=√(1−α²) on the bypass, measure the two interference quadratures between output i and the bypass, by balanced mixing with phases 0 and π/2 and differencing occupations. Their means give real and imaginary parts of (T f_l)_i times 2αβ up to a known sign. Loss gives zero on a miss. Multiplication by ||w p_l||₂≤1 yields the weighted projection coefficients of T*e_i up to complex conjugation. Use Q=2m(J+1) settings with ceil(10d Q/(α²δ²)) repetitions each. Variance ≤1 per difference and a union bound give all real coefficient errors ≤δ except with probability ≤1/d for large d.

Synthesize the weighted projection from these estimates, giving rows of an estimated map T_hat. Compared to a polynomial approximant with ordinary error δ, each fitted polynomial has weighted distance at most δ+√(2(J+1))δ by orthogonal projection. The conversion above and summation over m rows give ||T_hat−T||≤poly(d)δ. Minimize ||T_hat* v−s_j|| on the radius L ball. By comparing with a promised witness the true residual is ≤exp(−Bd)+2L poly(d)δ. Fixed slack in B absorbs constants. This residual, not an assumed exact inversion of T, suffices in the normal-product replacement of 926. The fit can use finite nets at smaller error. Charge unit loss on calibration failure. The pilot count is exp(O(d log d)), leaving at least N/2 source trials eventually. The bypass uses one extra mode and supplies no total charge coherence.

## PTTX3 · PROVED · A matched logarithmic converse

Choose n=floor(γd) for fixed 0<γ<1/2 and take u=s₁. Choose a unit v in s₂ through s_(n+2) annihilating the first n monomial moments as in [601](../phase-601-moment-minimax/). Then ||Rv||≤b_n=√(2a/π) a^n/n!. Compare U=I with U'=I−2|v⟩⟨v| using the same cell loader C. For the two respective sources take weight w₀=min(1,M²/π²) on the pure electron √(1−p)u ± √p v with p=1/(n+2)², remaining mass vacuum. Their moment is ≤w₀π²/2 by form orthogonality, and their source distance is 2w₀√(p(1−p)). The transmitted source states are identical because the reflection cancels the sign. Thus unlimited independent source calls cannot help.

On the one-electron pilot space including the bypass, the two accessible amplitude maps differ in norm by ≤2b_n. The same bound holds after tensoring any ancilla. For a density on this space the difference between surviving blocks has trace norm ≤4b_n by telescoping contractions. The vacuum block difference is minus its partial trace on the transmitted output since the untouched ancilla marginal is common. Hence output half trace distance ≤4b_n. This bound applies to joint pilot processing and adaptive choices with one total electron per pilot including bypass, by replacing one channel at a time. For P pilot calls the minimax risk is at least

    w₀ √(p(1−p)) (1−4P b_n)₊

by integrating the triangle inequality over the common outcome mass. Choose γ so w₀/(2γ)>2A. For large d error ≤A/d forces P≥1/(8b_n), which proves the stated logarithmic order. This does not give that lower bound for an unknown scalar gain alone.

## PTTX4 · NO-GO · Number-diagonal transmitted pilots alone

Compare T and iT. For transmitted pilots block diagonal in transmitted particle number, including any retained side information within each block, the induced output states coincide by vacuum-loss covariance. Here require that condition on the joint input at every call, excluding coherent routing around the transfer. Take the two parity sources √(1−p)|vac⟩ ± √p |s₁∧s₂⟩ with p=min(1/2,4M²/(5π²)). The phase i on each electron flips the pair sign, leaving identical received sources as well. The error floor is √(p(1−p)) even with the same external pair reference at readout. The fixed-total-charge split pilot of PTTX2 avoids precisely this obstruction. A drifting or itself uncalibrated bypass, or a thermally occupied input, requires another analysis.
