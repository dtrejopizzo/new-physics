# A finite signed separation with source-only calibration
## Record check
[Design](DESIGN.md), [screen](bibliography/), [fixed pilot proof](../phase-2252-finite-chiral-risk/LAW.md), [observation model](../phase-2251-chiral-frame/LAW.md). Reopen 2252-8 by stopping at balanced quotas and refining the coupled phase and gain bias. Quotas and correction gains were screened on analytic bounds, without simulated or measured data. The earlier 1.3 times squared noise bound left the intervals overlapping even with the stopping rule.

## SP2253A · CONDITIONAL · Protocol
Retain FC2252A exactly. In particular each signed design is known up to an unknown frame of known handedness, three sector angles are independent unknown parameters, visibility v lies in [.89,.91], survival q=.85, and the quadrature reference is stable. Every tag is measured before the current sector is known. Use 100000 independent preparations including all erasures. Each uses six signal electrons, one tag and the gate resource of SB2246. No zero-phase standards. The loss is mean squared unit chord over the three sectors.

On plus visit each of three orthogonal laboratory tag axes once in sequence. Stay on that axis until all three sectors have 2n surviving shots each, n=840. For each sector use signal quadrature zero on its first n survivors and π/2 on the next n. Erasures do not increment the counters. Once a sector is full use arbitrary settings on its excess shots, retaining no extra information from them. Abort if any axis needs more than 10000 attempts. Fit the oriented singular pairs and common direction of FC2252C–E. Measure all remaining attempts on that direction and use the pilot angle plus the mean perpendicular report divided by g₀=.703 in each sector. This shrinks the correction relative to .697 and retains the pilot angle. No independent copy of a pilot score is assumed. Arbitrary circle outputs cover abort, degeneracy and empty final counts.

## SP2253B · PROVED · Stopping charge
Pre-generate independent infinite streams per axis. Conditional on labels and erasure flags, the retained entries still have the independent centered errors of FC2252B because stopping ignores the signs. For an axis let T_i be the wait for sector i alone to reach 2n survivors, without truncation. It is a sum of 2n geometric waiting times with success q/3, so mean m=6n/q and variance σ²=m(3/q−1). The waits within an axis need not be independent. For three real numbers the maximum minus their mean is at most √(2/3) times the Euclidean norm after centering by their mean, by projecting a coordinate vector off the constant direction. Thus E max T_i ≤ m+√(2σ²) by Jensen. Also E(max T_i−m)²≤3σ² by bounding by the sum of three squares. The sum T of the three untruncated maxima has E(T−3m)≤3√(2σ²) and E(T−3m)²≤27σ².

Set R=100000−3m. On nonabort, 100000−T≥70000. Taylor expansion with exact remainder bounds the expected reciprocal remaining budget, with indicator of nonabort, by
    1/R+3√(2σ²)/R²+27σ²/(70000 R²).
Indeed with x=T−3m the pointwise majorant 1/R+x/R²+x²/(70000 R²) is positive everywhere (R>70000). The remaining shots are fresh. Applying SR2249F conditionally, multiply this bound by 3/q, add 3/(70000q/3)² and divide by g₀² for the variance charge. Empty-sector failures cost at most 4 exp(−70000q/3) in averaged risk. Abort probability is at most 9 exp(−(μ−2n)²/(2μ)), μ=10000q/3. Add the FC2252B matrix failure bound (x/18)^9 exp((18−x)/2), x=n(.32)². The simultaneous radius, sign-orbit proof and all good-event notation there apply unchanged.

## SP2253C · PROVED · Phase remainder
Use FC2252D coordinates on the good event. Write w=||W_j||_F≤.36, u+iy for the complex row along a_j of the normalized noise, s=|u+iy| and l=w²−s². Then the absolute pilot error satisfies
    |δ_j| ≤ |y|+w²/2+1.05w³.
Indeed the angle of 1+u+iy differs from y by at most s²/2+s³/[3(1−s)] by the logarithm series. The positive remainder in the right Gram matrix adds at most half arcsin(l/(1−s)²) by the double-angle argument of FC2252D. For 0≤z≤1/3, arcsin z≤z+z³/4 by comparing derivatives and squaring. The argument is at most .36²/.64². Hence this term is bounded by l/2+2.01sl+.10w³ using ((1−s)^−2−1)/2≤2.01s and l³/[8(1−s)^6]≤.10w³. For w>0 put t=s/w. The remaining cubic coefficient .522t³+2.01t(1−t²) is below .95 by maximizing the cubic on [0,1]. At w=0 the claim is immediate.

## SP2253D · PROVED · Sector-specific correction
Let N(k,d) be the kth probability norm envelope for a d-dimensional projection in FC2252F, now through order 24. Write N(k)=N(k,1), ρ_k=N(2k,6)²/2+1.05N(3k,6)³ and D_k=N(k)+ρ_k. C bounds the pilot angle norm by D_k. For estimates involving different sectors one can bound the absolute angles by these pointwise single-sector functions even though signs are aligned jointly. After replacing by the functions the good-event indicator can be dropped and independence applied.

In the notation of FC2252E, H is the mean of three corrections H_i to the linearized pilot direction. Fix output sector j with transverse unit vector u_j. Since
    H_i=(a_i+X_i)(cos δ_i−1)+Y_i sin δ_i
in the true phase basis, the absolute projection |u_j·H_i| is at most c_i δ_i²+|u_j·Y_i||δ_i|. Here c_j=.18 by orthogonality and c_i=.5 otherwise since |u_j·a_i|≤√.4 and ||X_i||≤.36. By Hölder within a sector and independence across sectors, the second norm of (u_j·H)δ_j is bounded by
    J=[(.18 D_8²+N(8)D_8) D_4 + 2(.5 D_4²+N(4)D_4) D_2]/3.
The normalization remainder is still bounded by 1.6||L||² from FC2252E, now keeping the linear projection u_j·H until the last step.

## SP2253E · PROVED · Assembling the bound
Use the notation of FC2252G with A=g₀−.689, B=.91·.633/.7745 and the same leading mixed-moment bound P. The true central gain v√.6 lies in [.689,.705], so A suffices for all checked gains at least .697. With L8=N(8,3)/√3+1.6N(16,18)²/3, a bound for the second norm of conditional phase bias is
    [P+Aρ_2+B(ρ_4 N(4)/√3+J)+.91·1.6 L8² D_4]/g₀ + D_6³/6.
To see this, multiply the absolute affine gain error by the phase bound in C. Its product with |y| has exactly the same square as the signed affine error times y, giving P, not the sum of two independent root errors. For the excess over |y| use C and Hölder. Apply D to the remaining gain error, then add the sine Taylor term. Squaring this envelope and adding B's variance and four times the failure probabilities gives the upper bound. Every shot is charged exactly once. The minus lower bound is 1/(1+100000 q (.89)²·7/45) by SR2249C at the least visible endpoint, even with full orientation and visibility supplied and adaptive individual measurements.

## SP2253F · NUMERICAL · Decision
[Exact rational replay](checks/control.py) gives the [budget table](experiments/control.txt). For n=840 and g₀=.703 the plus upper is .000094711930 and minus lower .000095471571. The relative minimax saving is at least .7956 percent. The mean pilot duration is bounded above by 18308 attempts. The same stopped allocation with the original .697 gain also separates. The result does not isolate shrinkage as necessary.

## SP2253G · NO-GO · Disclosure order
If the label is supplied before each tag and the geometry is known, both readers measure their current axis and correct the sign. Conditional on the recorded sign the signal is then the same equatorial qubit in either experiment. Any other tag effect gives a real contraction of its transverse vector and can be simulated by a random sign flip followed by the desired readout. Thus the calibrated early-label experiments have equal optimal risk. No strict advantage follows in that class.

## SP2253H · OPEN · Interpretation
The finite signed gap is small and concerns two different source geometries within an individual-record model. It does not pass the macroscopic hardware gate, validate an interacting device, or establish separation against collective tag measurements. The next structural question is whether a quantum memory smaller than a full tag register changes the simultaneous retention law across repeated sectors.
