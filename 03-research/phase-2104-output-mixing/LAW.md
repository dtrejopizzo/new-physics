# A single two-port mixer attains a three-output minimax bound
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TI2103A–D](../phase-2103-triple-information/LAW.md), [SB2101C](../phase-2101-state-budget/LAW.md), [RL2102D](../phase-2102-rotated-loader/LAW.md). Reopen 2103-7 with coherent detection. The whole-filter certificate and the nuisance correction below were developed after design. Priority open.

## OM2104A · PROVED · Statement
Use the 2103 apparatus with e equal to .4, .9 or 1, programmable incident rotations, arbitrary one normalized filter in the second signal lead per shot, fixed bath shapes and the same unknown stationary g,b as in 2101. After the equal capture losses allow **any** POVM on the three retained modes per shot and adaptive classical history. No inter-copy quantum storage. The target is the entire incident Bloch ball under squared trace norm loss. Let J* be the alternate row of the coherent column in H at the chosen efficiency, using the exact expression in D. Then N times minimax mean squared loss tends to 9/J*. One fixed real mixing of ports 2 and 3 followed by occupation counts suffices with the alternate filter. Its classical decoder does not need a known value of gb. This statement charges the common capture efficiency and assumes ideal terminal mixing. It does not settle collective quantum estimation.

## OM2104B · PROVED · Output blocks
Evaluate the converse at g=1/2, b=9/80, v=gb. Take the loader direction as longitudinal Bloch coordinate x, with transverse coherence (s₁+i s₂)/2 up to orientation. Put α,β equal to the selected filter overlaps with h,h' respectively, so |α|²+|β|²≤1. Use the central probabilities and longitudinal derivatives from TI2103A–B, mixing endpoints and the discard setting with weights |α|², |β|² and the remainder. The following block notation refers to those probabilities after loss. In each charge sector split into first port occupied and vacant. At the center the density and longitudinal derivative are respectively
    diag(R,B),   diag(R,D).
Every first-occupied entry comes only from incident mode 1 and scales by 1+x. The transverse derivatives are off-diagonal blocks K and iK with their adjoints, up to a common conjugation convention. In charge one the order is 1 | 2,3. Write
    R=r, B=[[a,f],[f,c]], D=[[u,h₀],[h₀,w]],
    f=e v(1−L/2−e L/4), h₀=e v(L/2−e L/4),
    K=(k[α+(1−e/2)β], mβ), k=e g L/8, m=e² L b/4.
In charge two the order is 12,13 | 23. Here B,D are scalars, R has diagonal P,Q and off-diagonal e²Lv/4, and K=β(m,e²Lg/16)ᵀ. Remaining sectors have no transverse terms.
To verify, use K_ij=⟨a_i†a_j⟩ for the one-body convention, conjugating the whole list if needed to pass to density entries. The 23 hopping before loss is v[1−L(1−x)/2]. An occupied second source makes the two bath branches orthogonal after tracing the entire second signal lead since h and h' are orthogonal. Its first-occupied part after loss is e²Lv(1+x)/4 by independent transmission of source 1. Subtraction yields f,h₀. The signed 12 hopping derivative is k(α+β) by the two equiprobable spectator sectors. Its third-occupied part is e²Lgβ/16. The 13 hopping sums to zero by separate input charge symmetry. Its second-occupied part is −mβ by the exchange contraction of DR2099E. In ordered Fock coordinates the hop 23→12 by replacing 3 with 1 has negative sign, giving positive mβ in the matrix. Subtracting the occupied parts gives the remaining charge-one entries. These contractions account for all off-diagonals by charge conservation.

## OM2104C · PROVED · Sufficient test against every single-copy POVM
In either nontrivial sector it suffices to verify
    B−2D ≥ 4 K* R⁻¹ K.
Refine any POVM first by charge and then into rank-one terms. This cannot reduce Fisher trace by Cauchy applied to outcome derivatives. Continuous outcomes can use the scalar trace measure and the positive matrix density, split into columns of its square root. For a rank-one vector (z,y) put p=z*Rz, q=y*By, d=y*Dy. Its Fisher trace contribution is
    [(p+d)²+4|z*Ky|²]/(p+q).
The test bounds 4|z*Ky|² by p(q−2d)≤p(q−d)²/q, by weighted Cauchy. Consequently the contribution is at most p+d²/q, obtained by resolving first occupation, with zero denominators interpreted by continuity. Summing leaves only the scalar longitudinal problem on each block.
For charge one, the row K is a contraction applied to the matrix with rows (k,0) and (k(1−e/2),m). Bound K*K by the Gram matrix of these two rows. This stronger test is affine in the three filter weights since r is constant. For charge two K*R⁻¹K is proportional to |β|² and R fixed. Checking all three vertices thus suffices. The [exact check](checks/control.py) tests the two principal diagonals and determinant, the scalar inequality and strict invertibility at all three efficiencies. It also checks positivity of the charge-one B block. The remaining diagonal probabilities are positive by the j=1, bath 11 component of TI2103A.

## OM2104D · PROVED · Attaining the longitudinal bound
Solve BS+SB=2D on the charge-one vacant block. With diagonal i,j and off-diagonal o,
    o=[2h₀−f(u/a+w/c)]/[a+c−f²(1/a+1/c)],
    i=(u−fo)/a,   j=(w−fo)/c.
For any vector y, d=Re(y*BSy), hence d²/q≤y*SBSy with equality on an eigenbasis of S. Thus the optimal trace is
    J=J_direct + ui+2h₀o+wj−u²/a−w²/c.
The other blocks require only resolving charge and first occupation. A real orbital rotation diagonalizing S on ports 2,3 acts also on 12,13, but the latter longitudinal score is identically one. No conditional quantum control is needed. As a supremum of scalar Fisher informations of affine probability and derivative pairs this longitudinal optimum is convex in the three filter weights by Cauchy. Its maximum is at a vertex. The exact comparison in H selects the alternate. This proves a central upper bound J* for every adaptive shot at the specified least favorable bath, including any incident axis.
On the radius-ρ ball about the center, every affine outcome probability is at least 1−ρ times its central value by positivity on the full unit ball. Its gradient is constant. Hence the trace bound there is J*/(1−ρ). The radial-prior argument of RL2102D gives squared minimax risk at least 9/[NJ*/(1−ρ)+42/ρ²]. Taking ρ=N^(−1/4) gives the lower half of A.

## OM2104E · PROVED · Correcting unknown bath coherence
Use the fixed eigenbasis computed at v_min=9/160. The actual ratio t=gb/v_min lies in [1,4]. For a longitudinal coordinate x the resulting probability vector is q_t+x d_t. Both vectors depend affinely on t since only the 23 coherences within fixed first occupancy enter. Define T as the eigenvalue in the special charge-one block and the central direct score elsewhere (one throughout the 12,13 block). Let I indicate the special block, μ=E_{q₁}(IT), and define the simultaneous classical score
    W=T²+(h₀/f−i−j)(IT−μ).
Write E₀,E₁ for summation against q_t,d_t, respectively, the latter a signed sum. Put A=E₀T, G=E₁W and D₀=E₁T. Then
    E₀W=D₀≥J,    E₀T²≤J,
    |A|<.01, |G|<.5, E₀W²−2E₁(TW)<−.02.
Here J is the coherent information at that vertex and v_min. These are exact affine checks at t=1,4 in H. For the identity, at one both sides equal J. Varying t changes the special off-diagonal of B by f times the increment and that of D by h₀ times the increment. Since (S²)₁₂=(i+j)o, the added term in W supplies exactly the missing slope. Other rotated entries carry constant scores within their block. No unknown parameter enters the decoder.

## OM2104F · PROVED · Uniform risk
For each of three orthogonal axes use n equally divided positive and negative settings, discarding at most five preparations overall. Average sign times T and divide by the average W floored at J/2. Their expectations before flooring are xD₀ and D₀. For equally frequent signs the mean variance per observation of sign times T minus xW is
    E₀T²−A² + x²[E₀W²−2E₁(TW)+2AG]−x⁴G² ≤ J.
Indeed the two signed means of this residual are ±(A−x²G), and E bounds the bracket strictly below zero. The sample residual has fourth moment O(n⁻²) uniformly by independence and boundedness after centering each term (only paired indices and single fourth powers survive). The denominator error has the same fourth-moment order. Flooring is Lipschitz and the event of flooring has probability O(n⁻²) by that fourth moment. On its complement replacing the reciprocal by 1/D₀ costs O(n⁻¹) in RMS for the ratio by Cauchy on fourth moments. On the exceptional event all estimates are bounded and the RMS cost is likewise O(n⁻¹). Thus each coordinate has MSE at most 1/(nJ)+O(n^(−3/2)) uniformly. Projection onto the physical ball cannot increase trace norm error. Taking n=2 floor(N/6) proves A. The same argument gives the corresponding fixed-original-filter constant.

## OM2104G · NO-GO · Limited size
Against the best direct-count endpoint the optimal information increase is below 1.7 percent at each of the three tested efficiencies. This excludes a large asymptotic minimax gain from any terminal single-copy POVM in this specific three-mode model. It does not bound collective measurements, arbitrary retained mode sets, other bath boxes or finite-budget differences. The conclusion is about the worst unknown bath, not the improvement at a favorable known bath.

## OM2104H · NUMERICAL · Replay
[Code](checks/control.py), [output](experiments/control.txt). Rows within each efficiency are original, alternate and discard. Entries after efficiency are direct and coherent J rounded down in billionths and their ratio rounded down in millionths. The alternate optimum gives .131715687 at .4, .337543939 at .9 and .384759804 at 1 to the displayed downward precision. For E the replay reduces polynomials of degree at most four modulo the characteristic polynomial of S using the Newton basis. This avoids numerical eigenvectors. All comparisons use exact fractions. Independent mathematical and priority review open.
