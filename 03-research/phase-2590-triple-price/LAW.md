# Calibrated phase information after ordered sea scattering
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ST2589](../phase-2589-sea-triangle/LAW.md), [CT2588](../phase-2588-calibrated-triangle/LAW.md). Price the two recovered edges on exactly the retained experiment. Audit the cost of discarding incomplete paths separately.

## TP2590A · CONDITIONAL · Model
Use ST2589D with p in (1/2,1), b=a², x=b(2p−1), y=2bp(1−p), D=diag(x,y). Each slot has retention w=η²/2. In each of n signal and m standard blocks add the same two unknown path offsets θ to the marked arms. Signals also carry β. Let N=nm/(n+m). Allow optional differential phase drift |δ_i|≤ε_i≤1 on signals only. All repetitions are independent. The exact Holevo comparison concerns zero drift. Occupation bit t of a retained slot is the A rail. Measurements have no bath access.

## TP2590B · PROVED · Quantum matrix and calibrated Holevo value
At zero offsets the normalized one-excitation block given triple retention is
     
    R = (1/3) [[1,x,y],[x,1,0],[y,0,1]].

The two-excitation block indexed by the hole has x replaced by −x and opposite phase orientation. Conjugation by a diagonal sign restores R. Both have mass 3/8 each. Writing u=2p−1 gives x²+y²=b²(1+u²)²/4<1. Thus R is full rank. Let h=(y,−x)ᵀ and H=2I−hhᵀ/2. The one-block symmetric logarithmic derivative information is

    J = w³ D H⁻¹ D + w²(1−w) diag(0,y²/2).

To verify, take the commutator derivative i[R,diag(0,g₁,g₂)] for direction g (reversing all signs has no effect on information). Write the Hermitian score as i times a real skew matrix of upper entries U,V,Z. The symmetric equation gives 2U−yZ=2xg₁, 2V+xZ=2yg₂ and 2Z=yU−xV. Thus (U,V)ᵀ=2H⁻¹Dg. Contracting the derivative with the score gives (4/3)gᵀD H⁻¹Dg. Both blocks together multiply this by 3/4. If slot 2 is discarded the 01 edge cancels. Only the retained pair 02 with missing 1 contributes additional information, from a qubit of conditional weight 1/2 and radius y. No single slot carries phase.

Local unitary conjugation restores the result at all angles. As in CT2588D the common-offset score projection gives efficient matrix NJ, since scores of the two groups transport to the same Gram. In the real basis all phase scores are imaginary antisymmetric and have real pairwise Gram. Thus the inverse efficient score estimators have zero imaginary penalty, meet the common-offset orthogonality constraints and attain the Holevo functional tr(W J⁻¹)/N for any positive cost W. Unknown common p,a,w add real symmetric tangents orthogonal to phase scores. This is a functional calculation, not a compiled collective receiver.

## TP2590C · PROVED · Fixed passive rate versus arbitrary retained POVMs
Independently choose one of two settings fairly. For 01 measure 2 in the path basis, require all three flags and multiply the two equatorial signs by (−1)^t. For 02 read 1 in the path basis and require only 0 and 2. By ST2589B the conditional sign means are cosines of the respective angle plus chosen offset with amplitudes x/2,y/2. Use independent fair cosine/sine quadratures per selected edge, orienting the sine sign toward positive phase. With P₁=w³,P₂=w² and d₁=x,d₂=y, report 8 times the selected sign (times i on sine), zero on other settings or failure. The mean is P_i d_i times the unit phase and the second moment is 32 P_i. At simultaneous zero angles the corresponding per-block fixed information from these statistics is diag(P_i d_i²/16). The factor is one half for edge choice, one half for quadrature and one quarter from amplitude.

For each angle subtract the standard empirical argument from the signal empirical argument. Normalizing an empirical vector to the circle costs at most twice its distance from truth divided by the true radius, including at zero by arbitrary convention. Using squared triangle inequality for three terms yields risk ≤ min(4,384/(N P_i d_i²)+3ε_i²) per angle, uniformly without known amplitudes.

Conversely H lies between (3/2)I and 2I, hence J_ii≤P_i d_i². Vary β_i by t and θ_i by −nt/(n+m). Product quantum information along the path is ≤N P_i d_i². Apply the integrated variation test of CT2588C at t=min(1,1/sqrt(N P_i d_i²)) to lower bound each coordinate's worst risk by t²/64. Compensating β_i=ε_i with δ_i=−ε_i yields identical laws and lower bound ε_i²/32. The larger of these bounds is at least min(1,1/(N P_i d_i²)+ε_i²)/128. For summed loss the maximum of the two coordinate lower bounds dominates half their sum. Thus fixed and collective rates agree up to constants on the retained experiment, with different powers for the two phases.

## TP2590D · NUMERICAL · Verification
[Exact control](checks/control.py) tests the score equation in both basis directions and their sum, including the off-diagonal term. It checks the strong- and weak-capture scaling and balanced calibration at 99996 electrons. This is an information calculation, not a finite precision forecast.

## TP2590E · NO-GO · The cubic power is not a hardware lower bound
Modify only the retention rule of the 01 setting. Omit mixing on slot 2 and read A's path even when B is lost or the two paths agree. Under the original matched independent capture model, a detected A identifies t; B is irrelevant to the controlled sea word. Its conditional frequency does not change capture probability because packet time moduli agree. The sign correction therefore still has amplitude x/2 but the usable probability is w²η rather than w³. This changes the small-η information order from η⁶ to η⁵. Thus a claim of universal triple cost from B would be false. Determining the optimal exponent on all available counts remains open.

## TP2590F · NUMERICAL · Replay
All checks are rational. The two-phase conclusion assumes the specific projected sea coupling and balanced time gates. No general interacting background or priority claim.
