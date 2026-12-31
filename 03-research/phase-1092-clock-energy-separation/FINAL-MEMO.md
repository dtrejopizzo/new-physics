# CLOSED · Rare high modes protect a shared record

## Record check

[1091 CCT1–4](../phase-1091-common-clock-threshold/FINAL-MEMO.md) fix the Gaussian timing model and attain the tolerance exponent. Here we separate the mean and the largest available energy. [Search](bibliography/) incomplete. [Checks](checks/) are finite controls. Priority OPEN.

## CES1 · PROVED · Two costs

Write L=log(1/δ) and σ=b L^(−3/2) for fixed sufficiently small b>0. Keep CCT1's one wait and FTS5 asymptotics. In units of E₁ the minimum peak spectral cutoff for fixed-fraction gain has order L², while the necessary and sufficient order of mean energy is one. The same construction meets both. Peak means support in levels 1 through N, not the maximum expected energy over logical inputs. These are storage costs only.

## CES2 · PROVED · Finite frequency converse

It suffices to exclude N=o(L) on every subsequence. For N≥2 and f(x)=Σ_{j=1}^N c_j exp(i j² x), fix j and apply CCT2's normalized differences for every k≠j with independent shifts uniform on [0,h], h=σ/√N. Only j survives. Average the output square also over a starting point uniform on [0,h]. By convexity and total absolute coefficient weight one this is at most

    h^(−1) ∫_0^(Nh) |f(x)|² dx ≤ √(2πN) exp(N/2) E|f(X)|²,

where X is the Gaussian offset. On this subsequence hN²=σN^(3/2)≤1 eventually. The surviving expected squared multiplier is at least

    48^(1−N) h^(2N−2) ∏_{k≠j} |j−k|⁴
      ≥ [c σ² N³]^(N−1)

for an absolute c>0, by sorting distances (the l-th is at least l/2) and (N−1)!≥((N−1)/e)^(N−1). Summing over j gives a lower Gram eigenvalue exp(−O_b(N(1+log(L/N))+log N))=exp(−o(L)). For N=1 use the identity Gram matrix. The upper eigenvalue is ≤N. The bound of CCT3 now gives o(δ) gain since δ=exp(−L). This proves the peak necessity for arbitrary encoders confined to these levels.

## CES3 · PROVED · Localized weights with exponentially matched phase overlaps

For integer N≥4 define on −N≤j≤N

    a_j = 4^(−N) binom(2N,N+j),    w_j=a_j sinc(η j)^4,    η=π/72,

where sinc x=sin(x)/x with value one at zero. Use four disjoint positive level sets j≡±l modulo 9, l=1,2,3,4. The l-th code vector has amplitudes √(w_j/Z_l) on its set, Z_l the sum there. These weights are nonzero at the first representative l. Uniformly in N, Z_l≥c₀ a_0 because a_l/a_0 is increasing in N for fixed l and is positive at N=4. Since a_j≤a_0 and Σ j² sinc(ηj)^4<∞, all logical states have bounded mean j², including those entangled with other systems, by disjoint supports. The mean lower bound is the ground energy.

We claim there are absolute a,c₁>0 such that for |x|≤a/N the four characteristic functions

    f_l(x)=Σ_{j≡±l, j>0} (w_j/Z_l) exp(i x j²)

differ pairwise by at most exp(−c₁ N) for large N. Indeed sinc(ηj)^4 is the Fourier transform at j of the sum of four independent uniform variables on [−η,η]. For any nonzero ninth-root angle shifted by a point in this support, the distance to 2π times the integers is at least π/6. The entire polynomial in exponentials

    F(z)=Σ a_j exp(i j z)=cos(z/2)^(2N)

therefore has modulus ≤exp(−c₂ N) on every complex disk of a fixed sufficiently small radius ρ around these real angles, by periodicity and continuity. In the sum with the chirp exp(i x j²), expand through degree N−1 in x. By Cauchy's estimate the absolute k-th Taylor term is bounded by

    exp(−c₂ N) (2k)! |x|^k / (k! ρ^(2k)) ≤ exp(−c₂ N) (2a/ρ²)^k

for k≤N. The real-axis exponential remainder summed with weights a_j is bounded by (aN)^N/N!≤(ea)^N. Choose a with 2a/ρ²<1/2 and ea<1/2. Averaging over the uniform shifts retains exponential decay at each nonzero root. The root-of-unity filter on the nine residue classes then gives the same zero-frequency term for each positive paired class: symmetry gives half of the two-sided paired sum and zero is excluded. This holds also at x=0 for the normalizers. Dividing by Z_l costs at most a polynomial since a_0≥1/(2N+1), proving the claim.

## CES4 · PROVED · A common deterministic decoder

Let μ be the Gaussian probability law. In the dilation with environment L²(μ), mode j gets a unit vector e_j(x)=exp(−i j² x). The complementary output for code symbol l is ρ_l=Σ (w_j/Z_l)|e_j⟩⟨e_j| over that class. Cross-symbol complementary outputs vanish. Each kernel is f_l(y−x). For σ≤c₃ N^(−3/2) the probability of |y−x|>a/N for independent x,y is at most 2 exp(−a² N/(4c₃²)). Thus the squared Hilbert–Schmidt distance of any two outputs is exponentially small by CES3 and the bound two off the event. All act on the span of the first N environment vectors, so their trace distances are also exponentially small by the rank bound.

For clarity choose a basis of this common finite span and represent each joint pure output by its coefficient matrix C_l, rows on the physical system. Then C_l* C_l is the transpose of ρ_l. The row spaces in the physical output sense (ranges of C_l) lie in disjoint mode groups. By polar decomposition a single decoding isometry on those ranges maps the output matrices to the logical flag l times √(ρ_l^T) on a common syndrome. Extend isometrically with extra syndrome dimensions and discard the syndrome. This is independent of x. The Hilbert–Schmidt differences of the square roots remain exponentially small: for positive A,B with ||A−B||≤s one has √A≤√(B+sI)≤√B+√s I by square-root order and scalar calculus, and conversely. Conversion to Hilbert–Schmidt costs at most √N. Replacing every syndrome matrix by the first therefore incurs exponentially small vector error uniformly over logical superpositions with reference systems, by orthogonal logical flags. Partial trace does not increase trace distance.

Take N=ceil(C L) with C large enough to make this error o(δ), first fixing c₃, then choosing b small enough to obey the width condition. The decoded four-level channel can precede the reply correction of [1087 CFC1](../phase-1087-classical-feedback-cost/FINAL-MEMO.md). Bounded loss transfers the ideal leading gain. Combined with CES2 this closes the two orders.

## Limits and next decision

The construction uses exact control of very small amplitudes and an unrestricted decoder. It does not establish finite synthesis time, bounded dissipated work or robustness to independent level faults. Determine how much independent dephasing can coexist with the common offset before the constant mean-energy conclusion fails.
