# Information leakage and noisy terminal controls
## Record check
[Design](DESIGN.md), [screen](bibliography/), [sphere](../phase-2943-spherical-challenge/LAW.md), [timing](../phase-2942-untrusted-flags/LAW.md), [risk](../phase-2941-late-axis/LAW.md). Reopen 2943-7 with classical setting leakage and finite gate noise. Constants chosen analytically before data.

## LF2944A · CONDITIONAL · Leakage contract
Keep SC2943's fixed 10000 pilot, 50000 target and 12500 validation attempts. At each past history, the fresh secret basis K is uniform and may emit a classical message L before the deadline, with mutual information I(K;L)≤I₀ nats under that conditional law. Include all pre-deadline classical side information in L. Its kernel depends only on K and public history, never on the sign, target parameter or quantum input conditional on K. No extra quantum copy or coherent side register. The immediate POVM can depend on L. The honest procedure ignores it. Keep trusted command timing and no quantum bypass. This is a conditional promise at each history, not a calibration result.

## LF2944B · PROVED · Exact continuous score frontier
For uniform spherical direction K and ideal antipodal qubit define f(k,m)=(|k·m|−c)₊, 0<c<1. The best immediate mean of ξB−c|B| under A, allowing perfect delivery and arbitrary omissions, equals

    inf over β>0 of [I₀+log Z(β)]/β,   Z(β)=c+[exp(β(1−c))−1]/β.

Indeed, given L, the POVM outcome averaged over the sign has its half-trace law independently of K. Its normalized Bloch direction M (arbitrary at zero) satisfies I(K;M)≤I₀ by data processing. The posterior score cannot exceed f by SC2943C. For each m, nonnegativity of relative entropy to the uniform sphere tilted by exp(β f)/Z gives β E f≤I(K;M)+log Z after averaging. The normalization uses uniform absolute projection.

Conversely draw L=m given k with density exp(β f(k,m))/Z relative to the uniform sphere. Rotational symmetry gives uniform marginal and expected f equal to (log Z)'. Measure along m and use the threshold rule after disclosure. Both measurement signs give the same attainable reward after sign correction. Leakage equals β(log Z)'−log Z. Its derivative is β times the tilted variance, strictly positive, and it grows as log β−1+o(1) by the explicit exponential expression (the relative remainder in Z is (βc−1)exp(−β(1−c))). Hence every finite positive budget is attained. At zero take β down to zero, recovering (1−c)²/2. This equality concerns the ideal continuous experiment only.

## LF2944C · PROVED · Finite directions and estimation
For the 512 by 128 grid, lift the selected cell to a uniform continuous direction inside it independently of L given the cell. The lifted information equals the cell information because the cell is recoverable almost surely. Conditional on the cell the chosen measurement direction is independent of this lift. Jensen and the centroid argument of SC2943D therefore add at most 1/512²+1/1024+(π/128)² to B. Add .001 for antipodal preparation direction error. Use β=.44 and log Z≤Z−1 for the certificate.

For the two-basis estimation shots, conditional on L the axis posterior is (p,1−p). In LA2941B the weighted sum of squared projections is ≤max(p,1−p). Pinsker followed by Jensen gives E|p−1/2|≤√(I₀/2). Thus conditional Fisher trace at the hard point is ≤s(.5+√(I₀/2))/(1−R²). This holds after granting pair survival and on the full immediate record. Reference and pilot-dependent validation scores carry no additional conditional Fisher information about z. Apply LA2941C with 50000 targets. No common attenuation ceiling is used for validation.

## LF2944D · PROVED · No commutation required during gates
Assume the honest stored pair has equatorial modulus at least .99 before a wait of at most .022T₂ in the UF2942B model, hence pre-gate modulus g₀≥.96822. Preserve each arm's charge during terminal operations. In units with Hamiltonian divided by ħ, let the generator differ from the designed unitary evolution by a Hermitian perturbation V and Lindblad terms with operators J_l (rates included). Assume independent fixed per-setting implementations with

    2 ∫ (‖V‖ + Σ_l ‖J_l‖²) dt ≤ .004

on each entire terminal sequence. On the finite occupation space take integrable norms and piecewise continuous controls. In the ideal interaction picture the derivative of the actual density has trace norm bounded by the integrand using the commutator triangle bound and the two anticommutator halves. Integrate and use unitary invariance. Every observable of norm ≤1 changes in expectation by at most .004. No commutation between gate and noise is needed. Assume exact final number reading and no loss into other sectors during gates.

For the ideal signed observable on basis K the success mean is ξ times the pre-gate component. The noisy mean is affine in that signed component, with slope at least .996 by testing the two pure endpoints. Its constant term cancels after multiplying by ξ and averaging. The same random basis law for both coordinates and tasks yields a common positive real multiplier, so pilot phase is unchanged and the modulus exceeds .96. The physical signed products stay bounded by one. LA2941D still applies. For validation the aligned pre-gate projection exceeds √(g₀²−.135²)>.954 on the pilot event because the effective pilot modulus is no larger than g₀ and has the same direction. Charge .002 direction errors and .004 gate error, giving correlation ≥.948.

## LF2944E · CONDITIONAL · Clock
With a 16-bit disclosure at W bits per time and other latency D require D+16/W≤.022T₂. For the five terminal slots of SC2943E at common duration τ, a sufficient gate condition for a uniform bound Γ on ‖V‖+Σ‖J_l‖² is 10Γτ≤.004. Simultaneously τ≥max(2π/Ω,√(2π²/S)) for the specified angular peak and slew. In the example of continued single-generator dephasing J=Z/√(2T₂), V=0 with a charge-preserving norm-one extension of Z, require 5τ≤.004T₂. These are design inequalities. No terminal gate time or leakage level has been measured.

## LF2944F · NUMERICAL · Joint certificate
[Exact replay](checks/control.py) and [output](experiments/control.txt) use I₀=.00032 nats, bound the exponential in Z from above by a positive series with a geometric remainder and use the prior thermal correction. The immediate validation score ceiling is below .029480. With stake .15 and threshold 100 the same conditional product proof as SC2943F gives false certification below .010009 and miss below .042957. Immediate minimax risk exceeds .000531 while the stored procedure stays below .000432. This charges 72500 attempts and 290000 occupation readings. No claim is conditional on having passed the test.

## LF2944G · NO-GO · Wrong leakage observable
If L gives ξ alone, basis information is zero but declaring ξ always attains 1−c. Even separate marginal secrecy of sign and axis is insufficient: label the even number of grid cells by a balanced public sign h(K), and leak ξ h(K). This is independent of each variable separately. After disclosure the reader recovers ξ exactly. Thus an audit of basis information alone cannot establish A. Next replace sign independence by a joint leakage bound on the complete preparation label.
