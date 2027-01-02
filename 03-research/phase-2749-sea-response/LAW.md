# Uniform control of the opposite-sign response
## Record check
[Screen](bibliography/). Resume [2748](../phase-2748-charge-test/LAW.md) with the actual spectral moments from [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), Appendix A, and [2746](../phase-2746-parity-cap/LAW.md). Priority open.

## SR2749A · CONDITIONAL · Setting
Use CT2748A–C at f≥f₀=1.11598 with efficiency 0.8. Fix column j of magnitude b and let the other magnitude be a. Put q=a/(2f−a), p=b/(2f−b), so |h_j|=q. In the two rows of sign opposite to j the moduli of h are p and q respectively. Denote the signal-to-tail coupling by R=QHP. In charge sectors the bath B and R come from ±(1−1.6A) where A is the aperture sea. The injected midpoint term is supported entirely on the signal. The conjugate sector has conjugated matrix entries. Both signs are covered.

## SR2749B · PROVED · Single row
Write X_i,V_i,Z_i for the columns of CT2748, and let m=|h_i| for an opposite row. Absorb the sign of h_j into B and R. Then V_i=(I+mB)⁻¹ R Z_i up to sign. Set x=||X_i||²=m²||V_i||². Orthonormality gives ||Z_i||²=1−x and x≤1−|d_i|. Define G(m,q) as the larger of the two sector traces of

    2m² R* (I+mB)⁻² (I−qB)⁻¹ R.

Each positive block has norm at most its trace. Thus 2m²(A_j)ii is at most both G(m,q)(1−x) and 2x/(1−q). Intersecting yields the bound

    U(m,q,l)=min{2(1−l)/(1−q), G(m,q)/(1+G(m,q)(1−q)/2)}

for any lower bound l≤|d_i|. The second denominator matters. An initial independent-endpoint trace estimate exceeded one (about 1.092 for m=.812,q=0 in one sector).

## SR2749C · PROVED · Opposite compression
For the two rows the reciprocals of k in CT2748C are p² times [1+q(q−p)/(p+q+2pq)] and q² respectively by substitution. The trace after diagonal cost normalization bounds the largest eigenvalue of the positive compression of 2A_j. Hence its ratio to k is at most

    [1+q(q−p)/(p+q+2pq)] U(p,q,a) + U(q,q,b).

This includes the repeated case. The weighted sum across columns obeys any common upper bound since the weights are positive.

## SR2749D · PROVED · Bath moments
In one sector write T=1−1.6A, B=QTQ, R=QTP and M_n=PTⁿP on the signal. By first return to the signal,

    S_n=R*BⁿR=M_{n+2}−M₁ M_{n+1}−Σ_{j<n} S_j M_{n−j}.

For M_n use the interval routines and profiles of [2746](../phase-2746-parity-cap/checks/control.py). With z=log(λ/(1−λ)), the integral of (1−1.6λ)ⁿ exp(tz) over unit Lebesgue measure on [0,1] equals the logistic generating function times F_n(t). Integrate the derivative of λ(1−λ) exp(tz)(1−1.6λ)ⁿ for |t|<1 to obtain F₀=1 and

    5(n+2) F_{n+1} = [2(n+1)−8t] F_n + 3n F_{n−1}.

All weights have modulus ≤1, so the same profile truncation error applies. The other sign multiplies the trace moment by (−1)ⁿ.

## SR2749E · NUMERICAL · Uniform enclosure
[Control](checks/control.py) uses outward integer intervals and exact fractions. Both ratios lie below r=102/125. For fixed spectral λ in [−1,1], m²/(1+mλ)² increases and 1/(1−qλ) is convex in q. Thus each box takes the upper m and both q endpoints for G. Expand the two inverse factors by power series. The coefficient at degree n is Σ_{j=0}^n (j+1)(−m)^j q^(n−j). After degree 75 bound the omitted trace before the factor 2m² by

    .241 r^76 binom(78,2)/(1−79r/77),

using PC2746B and the decreasing successive ratios of the majorant. The 102² boxes have width 1/125. Use a≥2f₀ q_low/(1+q_low) and likewise b from p_low, with q_high in the loss denominator. The bracket in C is at most one for q≤p and otherwise increases with q and decreases with p, so use the larger of one and its upper-q lower-p value. The [output](experiments/control.txt) bounds the ratio strictly below 0.939057. This is an upper bound on the opposite block only.

## SR2749F · PROVED · Consequence
If the same-sign portion of Y vanished, CT2748C would force Y=0 by C–E. In particular t=u cannot improve the passive score because same-sign h then coincide. A strict gain needs unequal magnitudes and nonzero same-sign transport. More quantitatively, in the weighted k norm let y and z be the same and opposite portions. Writing the positive normalized response as T, its opposite compression has norm ≤ρ=.939057. The identity ||y||²+||z||²=〈y+z,T(y+z)〉 and positivity give ||y||²+||z||²≤(√〈y,Ty〉+√ρ ||z||)². Completing the square implies 〈y,Ty〉≥(1−ρ)||y||².

## SR2749G · OPEN · Coupled test
The opposite block can now be eliminated by the convergent inverse of identity minus that block on the weighted symmetry subspace of CT2748C (the entry split respects transpose pairing). Bound the resulting same-sign response including the cross terms. No full symmetry exclusion follows yet.
