# CLOSED · Fixed receiver and fixed decision under background uncertainty

## Record check

[Design](DESIGN.md), [sources](bibliography/), [OWC3](../phase-058-ordered-window/FINAL-MEMO.md), [M2](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [G1](../phase-004-global-modes/GLOBAL-THEOREM.md). Reopen 058-2 with no sea-specific calibration. The exact saddle and the opposite decoder branch are post-design refinements.

## FRC1 — PROVED · One pair works throughout the class

Use OWC3 on a bounded reflection-symmetric time set. Fix a nonempty closed convex family of edge probabilities in the weak topology under the common moment ceiling. Require physical quasifree alternatives with midpoint C=A plus a correction supported on the fixed signal plane P and difference d times the difference of the orthogonal e,v projectors, d>0 fixed. Time reflection followed by conjugation exchanges e and v and preserves C. It preserves every restricted real energy multiplier A by Fourier conjugation. The two diagonal entries of C on e,v coincide, so the best calibrated plane TV is ηd by M1. For example use the conjugate profiles of 004 and a common admissible excess, restricting the family to physical inputs. The result does not require all possible fillings to admit that excess.

Put Q=1−P, r=QAv and L=QAQ acting on the complement. The possible (r,L) form a compact convex set in vector and operator norms. Indeed the step compression itself is norm continuous and bounded by OWC3 and the same tightness and step approximation proof applies. Every r is nonzero because conjugation gives equal residual norms and OWC1 excludes an invariant plane. The nearest r₀ to zero therefore has norm s>0, with Re⟨r₀,r⟩≥s² by the segment derivative.

Keep e. For x in the complement take the second gate (v−x)/√(1+‖x‖²). Guess plus exactly on word 10, meaning first occupied and second empty. The signed event probability difference by M2 is
$$
 \eta d[1+\eta F_A(x)],\qquad
 F_A(x)=\frac{2\operatorname{Re}\langle x,r\rangle-\langle x,Lx\rangle}{1+\|x\|^2}.
$$
Indeed the equal plane diagonals cancel after multiplying the second occupation by the normalization denominator. Both gates and this decision are fixed before the trial. At x=r₀ the numerator is at least s² since L≤1. Therefore the success increment over the best calibrated plane test is at least
$$
 \frac{\eta^2 d}{2}\frac{s^2}{1+s^2}.
$$
The gate does not require knowing η. This guarantee holds pointwise for every common positive transmission, with no positive uniform floor as transmission tends to zero. If s is known only through a candidate x, a certified lower bound on the minimum of Re⟨x,r⟩ greater than ‖x‖²/2 suffices. OWC4 applied to the full moment family gives a conservative construction even when the physical subset is smaller. No experimental claim of exact gate synthesis.

## FRC2 — PROVED · Exact saddle for the prescribed word

For γ>0 define
$$
 H_A(\gamma)=\langle r,(L+\gamma I)^{-1}r\rangle-\gamma .
$$
Its minimum over the family is continuous on the positive axis by compactness and norm continuity of the resolvent. It decreases at least at unit rate by spectral calculus. It is positive near zero by s²/(1+γ)−γ and negative for large γ by the uniform norm bound. Let γ* be its unique zero and choose a minimizing background A* there. Put x*=(L*+γ*I) inverse applied to r*, where stars mark the minimizing background.

For fixed A, H is the maximum over x of
$$
 J_A(x)=2\operatorname{Re}\langle x,r\rangle-\langle x,(L+\gamma I)x\rangle-\gamma
       =(1+\|x\|^2)(F_A(x)-\gamma).
$$
Completing the square gives a unique maximizer. Differentiating H at A* along any segment to A at γ* gives J_A(x*)−J_{A*}(x*) by the resolvent identity, since r,L are affine. The derivative is nonnegative by minimality and J_{A*}(x*)=0. Thus F_A(x*)≥γ* for every A and F_{A*}(x)≤γ* for every x. Equality on the latter side requires x=x*. Equality on the former requires vanishing segment derivative. All minimizing backgrounds give the same unique robust x*. Gates orthogonal to both e and v cannot beat the plane by M2 and all other second gates have the displayed form up to phase.

## FRC3 — PROVED · Best fixed decoder retaining one optimal mode

The other candidate guesses minus only on 01. Its signed advantage divided by ηd for a gate (v+x)/√(1+‖x‖²) is
$$
 1+\frac{2\eta\operatorname{Re}\langle x,r\rangle-\langle x,(I-\eta L)x\rangle}{1+\|x\|^2}
$$
by M2. Repeat FRC2 with r replaced by ηr and L by I−ηL, a positive contraction. Denote the corresponding root by γ₂. The optimum worst-case normalized advantage among fixed pairs retaining an individually optimal mode and fixed binary decoders is exactly
$$
 1+\max(\eta\gamma_*,\gamma_2).
$$
Indeed retaining v is equivalent by conjugation with exchanged guesses. Keeping e, the signs of 10 and 01 are fixed by M2, so optimal decoding can always include 10 and exclude 01 from the plus event. For a randomized decoder write p,q for the plus probabilities on 11 and 00. With k the squared v overlap and j the normalized 11 difference, the normalized advantage is 1+(p+q−1)j−q(1−k). At fixed p+q reduce q to its minimum. For sum at most one this interpolates between the first branch and 1. For sum at least one it interpolates between 1 and the second branch. The weights are independent of the background, so neither interpolation beats the larger worst-case endpoint. The same argument covers arbitrary fixed effects on these two modes by M2 diagonality. Random switching of the gates is outside this fixed-pair optimum. Choosing the winning branch can depend on efficiency.

## Limits and decision

Without a shared moment ceiling, the escaping physical steps of OWC4 force the optimal excess to zero. Zero efficiency erases the signal. Without conjugation, the plane baseline can itself depend on the filling and the cancellation in FRC1 is unproved. Routes 059-1 and 059-2 give a strict robust improvement and its exact retained-mode optimum. Next test whether abandoning both individual modes still gives strict improvement against this robust optimum when the sea is unknown.
