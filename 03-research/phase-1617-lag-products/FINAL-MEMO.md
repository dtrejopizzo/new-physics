# CLOSED · Product-limited temporal correlations
## Record check
[Screen](bibliography/). Reopen [1616 B](../phase-1616-hidden-resets/FINAL-MEMO.md) for J=0. The sensitivity normalization below was chosen during analysis. No priority claim.

## LP1617A · PROVED · Overlap cost
Use the same independent bounded calibrated vectors W_i of mean exp(iφ_i)z with fixed path, second differences bounded by κ radians per slot squared. Write X=zz*, s=||z||²≤2, Y=sX. In m slots take every (a,b,c,d)=(i,i+h,i+k,i+h+k) fitting with 1≤h<k and hk≤P, integer 2≤P≤m/2. Average the Hermitian parts of
    W_a W_b* (W_c* W_d)
to get H. Independence gives mean ρY with ρ the average cosine of φ_a+φ_d−φ_b−φ_c. Hence 1−ρ≤κ²P²/2 by telescoping.

Write L(P)=P log(eP). There are Θ(L(P)) shapes by summing floor(P/h)−h through √P (restrict to h≤√P/2 for the lower bound at large P). Each has ≥m−P−1 translations. Thus M=Θ(mL(P)) rectangles for m≥6. A fixed slot occurs at most four times per shape. A specified pair occurs O(P) times since assigning roles fixes one of h,k,k−h,k+h and leaves at most P choices. A triple has ≤3 completions by equal pair sums. Four slots fix the rectangle.

Expand into centered errors. Different nonempty error supports are orthogonal in mean square by independence. For size j each contribution before averaging has second moment ≤C s^(4−j), by bounded errors. Cauchy within each support costs its maximum multiplicity, and total incidences are M times binomial(4,j). Consequently
    E||H−ρY||_F² ≤ C[(s³+s²)/m + 1/(mL(P))].
This accounts for reuse of the very same data.

## LP1617B · PROVED · Adaptive reconstruction
For N slots, no cuts, 0≤κ≤1, put B=min(N,1/κ) with infinity at zero. Uniform expected squared Frobenius risk for X is achievable at order at most
    A = 1/N + κ⁴ + 1/√(N L(B)).
For example at κ=N^(−1/3) this improves the 1616 upper bound by order √log N. This compares guarantees.

Write a=√A. Use I for A above a small fixed threshold. Otherwise split in nearly equal halves, with P₀=floor(B/10) on the first. Then ρ₀≥1/2 and pilot variance ≤C(s²/N+A²). Set d=max(a,min(2,√||H₀||_F)). Jensen gives E d²≤C(s²+A) since s/√N≤(s²+A)/2. For s≥a, Chebyshev gives
    Pr(d<s/2)≤C(1/(Ns²)+A²/s⁴).
On the second half use P=max(2,floor(P₀√(a/d))). Then ρ≥1/2. As L(P₀)/L(P)≤(P₀/P)²≤4d/a, the expected conditional variance is ≤C(s²/N+A² E d/a)≤C(A s²+A²).

Project H onto the positive cone and map B' to B'/√||B'||_F (zero at zero). By [1615 B](../phase-1615-affine-span/FINAL-MEMO.md) squared distance from √ρ X is bounded by a constant times the fluctuation norm, and also by its square divided by s² when s>0. Use Jensen for s<a and the second bound otherwise to obtain O(A). Squared attenuation bias is ≤C s²κ⁴P⁴. For s<a use bounded attenuation. For s≥a the bad pilot event costs at most C s² Pr(d<s/2)≤C A. Else P≤2+P₀√(2a/s), giving cost ≤C(κ⁴+a²). This proves the assertion without a strength oracle. It does not extend independent splitting automatically to a correlated thermal stream.

## LP1617C · PROVED · Sharp fourth-order sensitivity
On the incident product family of [1615 A](../phase-1615-affine-span/FINAL-MEMO.md), z=(u,0), 0<u≤1 real, consider real statistics with null variance ≤1 whose first moment operator on the input is a sum of terms each supported on at most four slots. Optimize the minimum mean increase over null across allowed paths. For 1/N≤κ≤1/4 and N≥40 this optimum is
    Θ(u⁴ √(N L(B))).
Indeed use H_11 with P=max(2,floor(B/10)) on all slots. Its mean is ≥u⁴/2 and its null variance ≤C/(N L(B)). Products of local record functions have the required support under independent local readout.

Conversely average φ_j=α+jβ+γ j²/2 with independent uniform angles α,β and uniform γ in [−κ,κ] (zero if κ=0). Against normalized trace the input likelihood operator is a tensor product of identities plus u times two oppositely phased off-diagonal matrix units per site. These three local factors are orthogonal, each of norm ≤1 in normalized Hilbert-Schmidt norm. Center the first moment operator at null. Its squared norm is ≤1 by POVM second-moment domination (compressing a squared multiplication operator dominates squaring its compression). It only sees likelihood terms up to support four. Offset averaging balances signs and slope averaging enforces equal index sums. Thus only rectangles survive after removing identity, with two orientations and coefficient u⁴ sinc(κhk), sinc(x)=sin(x)/x extended at zero.

The squared norm of this projection is ≤C u⁸ N L(B). Sum min(1,(B/(hk))²) over h,k≥1. For h≤B the inner sum is O(B/h) by splitting at B/h, and the remaining h contribute O(B). Cauchy bounds the minimum by the averaged response. Extending this expression unchanged to κ=0 fails because all shapes survive. More generally replace B in the sensitivity law alone by the exact shape count scale
    D = sum over 1≤h<k≤floor(N/4) with hk≤1/κ of 1
in place of L(B). To see this for κ<1/N, write R=1/κ. If R≥N² the count is Θ(N²). Otherwise h≤R/N contributes at most R pairs and larger h≤N contributes O(R log(N²/R)+R) by the same inner sum. Matching counts follow from h≤min(N/8,R/N) with k up to N/4 and from 4R/N≤h≤√R/2 with k up to R/h. In the latter range the harmonic sum supplies the logarithm when N²/R is sufficiently large. For the lower response use these D shapes directly, each with ≥N/2 translations and cosine ≥cos(1), and use only the four-error term at null. Thus the corrected general sensitivity is Θ(u⁴√(ND)). The extra sensitivity below 1/N cannot improve the regular 1/N risk floor.

This restricts the first moment operator, not the size of the apparatus. Nonlinear inversion or higher-order tests need not obey it. The unrestricted intermediate minimax converse remains OPEN.

## LP1617D · NUMERICAL
[Enumeration](experiments/local.txt) checks small layouts exhaustively. At 100000 slots and cap 1000 there are 351077415 rectangles versus 46485120 with both lags ≤31. These are dependent terms, not additional shots. Next test whether smooth randomized phase paths can suppress the full high-order likelihood. All gates OPEN.
