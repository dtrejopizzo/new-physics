# CLOSED · Energy of a phase reversal from preparation uncertainty
## Record check
[Screen](bibliography/). Replace the Gaussian assumption of [1792 B](../phase-1792-squeezed-controller/FINAL-MEMO.md) by a characteristic-function test. The corrected sine score, fourth-level perturbation and drift grid were chosen during analysis. Priority OPEN.

## CU1793A · PROVED · A distribution-free controller bound
Use one mode X=a+a*, P=(a−a*)/i with the rotated multiplication domains of 1792. Work in the common form domain of finite number expectation n, so 4n+2=⟨X²⟩+⟨P²⟩ as forms. The state can be mixed or the marginal of an entangled preparation, independent of the input electron. With the fixed phase origin of 1792 the commanded reversal requires
    Re ⟨exp(i√B X)⟩ ≤ −λ,     0<λ<1.
This follows from the charge visibility factor when the desired amplitude is real negative. We prove a lower bound for the weaker real-part test, allowing any B>0. Write y=√B X, b=(1−λ²)/(π² λ) and f(y)=sin y−b y. Then
    n ≥ ((λ+b)/√(b+b²)−1)/2.

First, for every real t,
    t sin t ≥ (π²−t²)/2 − (π²/4)(1+cos t).
For t in [0,π] the difference vanishes at both ends. Its derivative is t(1+cos t)−(π²/4−1)sin t, changing from positive to negative once because t cot(t/2) decreases from 2 to zero (sin t<t). On [π,2π] the derivative is nonnegative. Beyond 2π use t sin t≥−t, then use evenness. By cosine variance, ⟨sin² y⟩≤1−λ². Expanding the square now gives
    ⟨f²⟩ ≤ 1−λ²−bπ²(1+λ)/2+(b+b²)⟨y²⟩ ≤ (b+b²)⟨y²⟩.

The form commutator of f and P is 2i√B(cos y−b) since P=−2i∂_X. Check first on Schwartz vectors and extend by approximation in the simultaneous position and derivative graph norm (smooth cutoff then convolution), using linear growth and bounded derivative. Mixed states follow by summing the form pairings in a spectral decomposition with finite total second moments. Thus the imaginary part of their preparation Gram entry gives
    ⟨P²⟩ ⟨f²⟩ ≥ B(λ+b)².
Cancel B and apply arithmetic-geometric mean to the two quadrature second moments. No assumption of a single spatial peak or small variance of X is needed.

## CU1793B · PROVED · The Gaussian infimum is strictly improvable at exact phase
Now require the complex expectation exactly −λ and put v=−2 log λ. A Gaussian needs mean √B⟨X⟩ an odd multiple of π and variance r=v/B for X. Minimizing the other second moment by preparation uncertainty gives
    n_G=min_B [π²/B+r+1/r−2]/4 = (√(1+π²/v)−1)/2,
at B=√(v(π²+v)), r<1, using a displaced pure squeezed vacuum. The minimizer exists within this class.

At that B replace the centered vacuum before squeezing by (|0〉+s|4〉)/√(1+s²), with real small s. Keep the displacement fixed. Let A(s,r) denote its real expectation of exp(i√(Br) X) before squeezing, equivalently the centered expectation after squeezing with exponent i√B X. Parity cancels the imaginary part. At s=0, A=exp(−Br/2), ∂_r A=−Bλ/2 and ∂_s A=2λ v²/√24>0 by normal ordering on number vectors. Matrix elements are polynomials times a Gaussian near the test point. The implicit function theorem therefore gives r'(0)>0 while A=λ. Both centered quadrature second moments before squeezing equal 1+8s²/(1+s²) since the squared quadratures connect levels at distance at most two. The mean occupation derivative is (1−r⁻²)r'(0)/4<0. This is strict improvement for sufficiently small positive s, not an assertion that the full non-Gaussian optimum is attained by this ansatz.

Both bounds scale as π/(2√v) to leading order as v decreases to zero: b/v→1/π² by the exponential derivative. The claim concerns incident mode occupation only. A free fixed π rotation would invalidate this choice of origin. Even a common π/2 offset lets two opposite commands be encoded at ±π/2, reducing the squared displacement cost by four. No protocol-independent minimum work follows.

## CU1793C · PROVED · Phase-lock obstruction and a sufficient tolerance
Assume the same state must pass the real-part test for every quadrature X_φ=X cos φ+P sin φ with |φ|≤δ. Let U,V be the unitaries at opposite endpoints. By the Weyl relation their relative exchange phase has magnitude of angle 2B|sin(2δ)| modulo 2π. State Cauchy bounds each of |⟨UV⟩−⟨U⟩⟨V⟩| and its reversed counterpart by 1−λ². Thus |⟨UV⟩|≥2λ²−1, and for λ>1/√2
    |sin(B sin(2δ))| ≤ (1−λ²)/(2λ²−1).
The Weyl identity follows from translations on the full line; no product-domain assumption is used.

At B=.1 and λ=exp(−.0005), a half-width of .0051 radians is impossible, as is any wider interval containing these angles. Conversely a displaced Gaussian with mean X=π/√B, mean P=0, variances .005 and 200 passes on |φ|≤.0048. The absolute phase offset from π is at most πφ²/2 and the exponent variance at most B(.005+200φ²). Multiply the lower bounds on cosine and Gaussian attenuation in the replay. This is a robust real-part guarantee, not perfect phase alignment. A squeezed controller tuned to exact equality at φ=0 with r<1 fails at arbitrarily small nonzero rotations because its exponent variance strictly increases.

## CU1793D · NUMERICAL · Decision
[Rational replay](experiments/local.txt) uses alternating Machin and exponential bounds and integer square roots. At v=.001 the exact-reversal infimum lies between 49.150627 and 49.175458 mean photons, with Gaussian excess below 0.1 percent. The robust example costs at most 74.175262 mean photons. The original 1792 leakage certificate assumes a locked quadrature. It does not automatically transfer to drift, displaced pump leakage or additional control modes. OPEN — price the phase reference jointly with the drive and test the recovery certificate under drift. No hardware or priority conclusion.
