# CLOSED · A certified plateau and a rotated square

## Record check

[245-1](../phase-245-dephasing-price/FINAL-MEMO.md) reopens with a finite dual margin and a different decoder. Keep DPH1's qutrit cut, b=1/2, independent pilots, score f(v), C=3√3/8 and Q=1/√2. [Search](bibliography/). Priority OPEN.

## EPL1 · PROVED · A uniform replacement price

For an encoder E fix four antipodal estimates and let S be the sum of the three row maxima of the diagonal payoff matrices A_i(0) in DPH1. If S>5/8, the three maximizing labels chosen must be distinct since two give at most 1/2. Every row beats the unused label by at least 2(S−5/8).

To prove this, average the assigned and unused estimates in one row. If the two are opposite the average is zero and the other two are opposite, giving at most 1/2. Otherwise the remaining two estimates are negatives of the averaged pair's original endpoints. Up to rotation the resulting estimates in real coordinates are (±s,c),(0,−c), with s,c≥0 and s²+c²=1. Subtract (0,c/4) from all estimates without changing payoff, since the harmonic is traceless. The shifted points lie in the ellipse with semiaxes X=5s/4,Y=5c/4 by the 3-4-5 identity.

For any POVM with estimates in this centered ellipse the pre-pilot score is at most √(X²+Y²)/2=5/8. Indeed in the input basis consisting of the middle excitation, the symmetric outer combination and the imaginary antisymmetric combination, the two Hermitian harmonic quadratures couple the middle to one distinct other basis vector each with modulus 1/4, by the shift weights 1/√8. A common positive diagonal majorant for all payoff matrices has entries h,X²/(16h),Y²/(16h), by the Schur complement for h>0. Its trace is minimized at h=√(X²+Y²)/4. Zero axes follow by continuity. Pull the three storage rows back to a signal POVM to apply this estimate. The averaged score is S minus half the row gap, proving the claim.

## EPL2 · PROVED · No gain through v=0.01

Suppose a score above C at v=0.01. By affine interpolation with the ideal bound Q, S>C−δ with δ=v(Q−C)/(1−v). Select the three winning diagonal labels. Let Y be an optimal three-label dual at v as in DPH1. Its trace is at most C. Its diagonal exceeds or equals the row maxima because dephasing preserves diagonals, hence total diagonal excess is at most δ.

For row j choose its winning label i. Every A_i(1) has norm at most 1/4 since the input Hermitian payoff has positive and negative parts of trace 1/4 each and E preserves positivity and trace. In the positive slack Y−A_i(v) the j diagonal is at most δ and every diagonal is at most 1/2+δ. The two by two minors bound each off-diagonal in row j by √(δ(1/2+δ)). Consequently in Y minus the unused payoff the off-diagonals are bounded by v/2+√(δ(1/2+δ)), since each payoff off-diagonal scales by v. Every diagonal is at least 2(C−δ−5/8) by EPL1. The [rational check](checks/plateau.py) verifies strict diagonal dominance, hence positivity by bounding each cross term with the two squared coordinate moduli. Thus the three-label dual already bounds all four by C, a contradiction. Monotonicity from DPH1 covers lower visibilities.

## EPL3 · PROVED · Feedback of the cyclic matrix entry

Encode in the Fourier basis attaining DPH2's endpoint slope, then undo that basis change after storage. In excitation coordinates the signal harmonic becomes

    (a S + b |0〉〈2|)/√8,   a=(2+v)/3, b=2(1−v)/3,

where S sends 0 to 1 and 1 to 2 with unit entries. Indeed dephasing in the eigenbasis of the cyclic three-shift averages the three cyclic conjugates of S. The unrotated square ignores the corner.

Append a fresh fourth level after the cut. Let L be the forward cyclic four-shift. Put w=(|0〉−|2〉)/√2. Let U send |3〉 to c|3〉+s w and w to c w−s|3〉, fixing the orthogonal complement, with c²+s²=1. Measure the spectral projections of U L U* compressed to the qutrit. The four labels are square phases, implemented by the paired Bell decoder of MAL2. No fourth level is stored. Entries 10 and 21 are each (1+c)/2 and entry 02 is (1+c)s/√2 by multiplication. The achieved score is therefore

    (1+c)(a+b s/√2)/√8.

For any v<1 its angular derivative at zero is positive. Thus the DPH2 linear construction is strictly improvable throughout that range, though the classical strategy may dominate both. With t=3/20, c=(1−t²)/(1+t²), s=2t/(1+t²), the [check](checks/plateau.py) proves strict gain over C at v=0.6884. By continuity,

    0.01 ≤ v_c < 0.6884.

## OPEN

The ellipse and dual margin bound are sufficient. No global optimizer for intermediate noise is established. Compare general measurements on the Fourier-encoded harmonic with other encoders. Priority and the physical noise law remain open.
