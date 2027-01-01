# Acquiring the common direction from zero-phase standards
## Record check
[Design](DESIGN.md), [search](bibliography/), [oriented experiment](../phase-2249-signed-risk/LAW.md). Reopen 2249-8 with no supplied frame. Allocations and tolerances were selected by analytical screening. Loose uniform worst-gain bounds overlapped. The proof uses mean squared gain across sectors instead. A larger shape error .01 from 2249 is not certified here.

## BO2250A · CONDITIONAL · Contract
Keep SR2249A, including visibility v in [.89,.91], independent common survival q=.85 and a stable signal quadrature reference. Nominal unit axes a_j have off-diagonal Gram entries +.4 or −.4, but their orientation in the tag laboratory is entirely unknown, including handedness. Actual fixed unit axes b_j differ from these unknown nominal vectors by at most ε=.0005 each. Thus absolute alignment is free to vary across experiments, relative shape tightly controlled. Assume access to a zero-phase standard traversing exactly the same tags and visibility, with one standard costing one preparation. All shots include the same seven electrons and shared gate resource as SB2246. The phase targets are three unrestricted angles. The loss is the mean of their squared unit-chord errors.

## BO2250B · PROVED · A direction without a frame fit
On 6000 standards, accumulate k=1538 surviving parity-times-tag reports along each of three orthogonal laboratory directions in succession, using signal angle zero. The tag measurement precedes sector knowledge. Ignore the label on these trials. Conditional on enough survivors, the three sample means are independent and form
    Y = m r + d + W,
where r is the unit nominal sum direction for plus, m=v√(3/5) in [.689,.706], d=v sum(b_j−a_j)/3 has norm ≤.91ε, and W is centered sampling error. Indeed each reported sign has mean the corresponding component of v sum b_j/3. Counts depend only on independent survival. Take Y/||Y|| as the common tag direction with arbitrary fallback at zero. Charge insufficient counts as failures. This estimates only the direction needed for the plus strategy.

## BO2250C · PROVED · Directional error
Put b=.689, H=.20, A=.14. For t=A,H,
    Pr(||W||>t) ≤ P(t)=3kt² exp(−kt²/2).
Each projection has moment generating function at λ bounded by exp(λ²/(2k)) by independence and the range-two Hoeffding bound. Averaging directions on the sphere gives sinh(λ||W||)/(λ||W||) by integrating the uniform cosine. Apply Markov at λ=kt and use sinh(x)≥exp(x)/3 for x=kt²≥1.

First omit d, writing r' for the direction of mr+W and s for its angle to r. On ||W||≤H, sin s≤||W||/m by distance to the ray and cos s≥1−.52 sin²s. Write X=r·W and Y₂=||W||²−X². Then
    sin²s ≤ Y₂/m² [1−2X/m+6(X/m)²]
by dropping Y₂ in the denominator and bounding (1+x)^−2 on |x|≤.3 by the bracket (multiply by (1+x)²). This polynomial is everywhere positive, so its expectation over the good event is bounded by the unrestricted expectation.

Each coordinate variance is ≤1/k and the third centered moment has modulus ≤2/k². Thus E Y₂≤2/k and |E X Y₂|≤4/k² by independence and sum |r_i|≤√3. For any unit directions r,l the fourth mixed moment of their projections is the sum of three covariance pairings plus sum r_i² l_i² times the respective coordinate fourth cumulants, by expanding independent centered sums. Each cumulant is ≤4/k³ by additivity and the fourth moment bound on a centered sign. For the two directions perpendicular to r combined, the covariance pairing term is ≤2/k²: writing the covariance times k as S≤I and a=r^T S r, it is bounded in scaled units by 2a+2(a−a²)≤2 since S²≤S. Hence E X²Y₂≤(2+4/k)/k². Also E||W||⁴≤(15+12/k)/k² by expanding the three squares. Consequently truncated second and fourth sine moments are bounded by
    D=2/(kb²)+8/(k²b³)+6(2+4/k)/(k²b⁴),
    D4=(15+12/k)/(k²b⁴).

## BO2250D · PROVED · Gain budget
Take g0=.707, V=.91. The actual gain g_j=v b_j·Y/||Y|| differs from v a_j·r' by at most
    L=V ε(1+V/(b−H−V ε)).
This follows by integrating the derivative of vector normalization along the perturbation d. On ||W||≤t for t=A,H each gain is at least
    G(t)=.89[.7745(1−.52(t/b)²)−.633 t/b]−L,
since a_j·r=√.6 and the transverse norm is √.4. The mean transverse vector is zero and its mean outer product is .2 times the plane projector by the equal 120-degree spacing. Thus the mean nominal squared gain error over sectors at fixed W is exactly .2v² sin²s+(m cos s−g0)². Minkowski applied first to the longitudinal term and then to d and the individual axis errors bounds the sector-averaged expectation of (g_j/g0−1)² on ||W||≤H by
    E₀=[√(.2 V² D + (g0−b+.706·.52√D4)²)+L]²/g0².
This average is essential. Individual transverse errors need not vanish.

## BO2250E · PROVED · Phase pilot
Use 9000 new attempts, the first n=1100 survivors per sector on the cosine quadrature and the next n on sine. Estimate each phase by the argument of these means as in SR2249D. At fixed orientation with gain ≥g>0 denote pilot noise parallel and perpendicular to its mean by X and Y. Except with probability 4 exp(−ng²/16) the noise norm is at most half the true gain by SR2249E. Put z=1/(ng²). On this good event the truncated angular error moments of orders two, four and six are at most
    z(1+30z), 10z², 70z³.
For the first use |δ|≤|Y|/(g_j+X) and (1+x)^−2≤1−2x+10x² on |x|≤.5. As in C the polynomial is positive on the line, |E XY²|≤2/n² by summing the two third moments with coefficients bounded in absolute sum by one, and E X²Y²≤(2+4/n)/n² by the preceding mixed bound. Since g_j≤1 these give the stated constant. The other two bounds follow by inserting n into the radial fourth and sixth moments in SR2249E with multiplier 22/21.

## BO2250F · PROVED · Combining all errors
Use the remaining 85000 attempts for the SR2249D perpendicular correction with denominator g0. Set μ=85000q/3. The variance charge is (1/μ+3/μ²)/g0² by SR2249F. For mean squared relative gain error e, the mean squared bias charge from the sine remainder is at most
    B(e,g)=e z(1+30z)+√e·10z²/3+70z³/36.
Indeed the conditional absolute bias is at most |g_j/g0−1| |δ|+|δ|³/6. Average its square using E and Schwarz. On ||W||≤A use B(E₀,G(A)). On the remaining good shell use P(A)B(1/4,G(H)), since each relative error is below .5. Future samples are independent of the direction pilot.

As in SR2249F put C(h,k)=exp(−(h−k)²/(2h)) for a count shortfall. Charge four times
    C(6000q,3k)+C(9000q/3,2n)+C(μ,1)+P(H)
    +4[exp(−n G(A)²/16)+P(A) exp(−n G(H)²/16)]
for all failures in the averaged loss. For minus grant the actual frame and visibility, and allow all 100000 attempts to be signal. SR2249B–C gives the lower bound
    1/[1+100000 q V²(√(7/15)+ε)²/3].
Standards contribute no phase score. The lower bound allows adaptive individual measurements under the same delayed-label rule.

## BO2250G · NO-GO · Without a standard
For either sign geometry replace every b_j by −b_j and every unknown θ_j by θ_j+π. The Gram data stay fixed, and the conditional qubit after any tag outcome is unchanged because both the Bloch projection and the phase factor change sign. The same holds for adaptive histories by induction. If handedness is unrestricted and there are no standards or other orientation cues, two antipodal triples are indistinguishable. Their mean squared chord losses sum to four pointwise for circle-valued estimates, forcing worst risk at least two, attained by uniform guessing. This obstruction need not apply with a known handedness. A known zero-phase standard breaks the transformation.

## BO2250H · NUMERICAL · Decision
[Exact rational checks](checks/control.py) and [output](experiments/control.txt) give plus upper .0000903096 and minus lower .0000911879. Positive exponential series bound tails from above after inversion and integer square roots round up. The relative saving exceeds .96 percent. This small margin is model conditional. It prices 6000 zero-phase preparations and 9000 phase pilots. It does not price establishing the standard or verifying the relative shape tolerance. Next test source-only identification under known handedness.
