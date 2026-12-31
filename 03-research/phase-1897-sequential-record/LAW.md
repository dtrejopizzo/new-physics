# Population-weighted extraction without long suffixes
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ER1896A–D](../phase-1896-explicit-record/LAW.md), [ST1895A–B](../phase-1895-stable-record/LAW.md). Reopen 1896-2 to 4. Keep every hypothesis, normalization and constant of ER1896, including e=√δ, c₀,c₁, B and g. This changes the transfer map, not the decision tasks.

## SR1897A · PROVED · Reset one slot
For the i-th actual matrix units e_ab with e₁₂=E_i and probabilities p=(x_i,y_i), the parent splits as M₂ tensor its relative commutant by matrix units. In this decomposition D differs from the product of p and its spectator marginal by at most 6e/l₀ in functional norm. Indeed the modular identity for T_i gives

    |y_i D(E_i A)−x_i D(A E_i)|≤e/l₀

for contractions by ST1895A. Write the state as a two-by-two array of normal functionals. Testing the first diagonal corner bounds one off-diagonal norm by e/(x_i l₀), so deleting both costs at most 4e/l₀. Testing e₂₁ times spectator contractions bounds the difference y_i D₁₁−x_i D₂₂ by e/l₀. Resetting the two diagonal entries to p times their sum thus costs at most 2e/l₀. No trace on the parent is needed.

Let Z=diag(1,−1) on a canonical slot, z₁=1,z₂=−1, and Γ the parity automorphism on the remaining canonical slots (conjugation by their product of Z's). Recursively define a unital completely positive map Φ_i from canonical slots i through n to the actual algebra. Start with Φ_{n+1} on scalars. On a block matrix A set

    Φ_i(A)=Σ_{k,a,b} p_k e_ak Φ_{i+1}((Γ^(k−1) A)_ab) e_kb,

where Γ acts only on the tail. This is a convex combination of matrix amplifications followed by row compression, unital since Σ_a e_ak e_ka=I. Left or right multiplication on the first canonical slot intertwines exactly with the actual slot. The map is fixed before any question is known.

## SR1897B · PROVED · Mirror isometry
A state reset alone would leave correlations between k and the parity of a later test. Instead use the column isometry V_i with entries √p_k e_ka indexed by output a and stored k. Compare it on Ω with the commutant column W_i of entries √p_a J e_ak J. This is also isometric since Σ_k e_ka e_ak=I for each a.

    ||(V_i−W_i)Ω|| ≤ M e,       M=4(1+R)/l₀.

For the two off-diagonal entries, replace E_i and its adjoint by T_i/l_i and its adjoint. The weighted expressions then coincide by the Tomita identity, with total error per entry at most 2e/l₀. Without weights this gives |E_i Ω−√(y_i/x_i) J E_i* Ω|≤(1+√(y_i/x_i))e/l₀ and its reverse-ratio counterpart for E_i*. For the first diagonal, write e₁₁Ω=E_i E_i*Ω, replace the rightmost factor on Ω by √(x_i/y_i) J E_i J Ω, commute past E_i and use the first estimate. The resulting vector is J e₁₁ J Ω with error at most 2(1+R)e/l₀. The second diagonal follows by complement. Summing the four squared bounds proves the claim. In particular for any column B of parent operators,

    ||B V_i Ω|| ≤ ||B Ω|| + ||B|| M e

with B acting on the residual parent and retaining both indices, since W_i commutes entrywise with B and is isometric.

## SR1897C · PROVED · Linear accumulation of transfer errors
Implement Φ_i by a column U_i: apply V_i, then U_{i+1} to the residual parent, then conjugate the tail outputs by their parity unitary when k=2 (apply the unitary to the output vector). Retain stored indices. This gives precisely A by compression. Let G be either Majorana symmetry of a later actual slot j and G' its canonical signed flip with preceding Z factors starting at slot i. For j=i the intertwining U_i G=G' U_i is exact. For j>i,

    ||(U_i G−G' U_i)Ω|| ≤ (j−i)(K+2M)e,     K=2(c₀+c₁).

Indeed V_i G differs from the column with entries z_a z_k G √p_k e_ka on Ω by at most K e. Off-diagonal entries use the anticommutator with e_ka, a linear combination of two Majoranas with absolute coefficient sum one. For diagonal entries commute through the product of two matrix units using two anticommutators, with at most one suffix, as in ER1896B. Summing squared column costs with weights p_k gives the stated conservative K. The remaining discrepancy is the tail intertwining error column on V_i Ω, because tail parity reverses a signed flip and the preceding Z contributes z_a. Its operator norm is at most two, so B adds at most 2M e to the previous error. This proves the recursion without long suffixes.

Put F=(n−1)(K+2M). The proof of ER1896C now applies with U₁ in place of the signed word isometry and the canonical generators on its output register. Indeed the two Majorana estimates bound the matrix unit and its adjoint by F e. Thus the extracted state differs from the canonical product by at most 6n(F+1/l₀)e and the unrestricted normalized support is at least

    V−B(1+6n)(F+1/l₀)e.

This loss coefficient grows polynomially in n,R,1/l₀ since L≤2nR. This statement concerns unrestricted achievability. The earlier general calibrated converse still has a long suffix cost.

## SR1897D · PROVED · Two-slot calibrated converse
For n=2 use the left-toggle test of ER1896B on just the two X generators with subsets ordered first then second. The first left multiplication is exact. For the second, only subsets containing the first generator cost an error, at most c₀ e even with a trailing X₂ because {X₁,X₂} commutes with X₂. Thus calibrated support is at most 1+B c₀ e. Combining with C and ER1896A gives advantage at least g/2 whenever

    δ ≤ [g/(2B(c₀+(1+6n)(F+1/l₀)))]².

## SR1897E · NUMERICAL · Same control
The [script](checks/control.py) uses the rational parameters of ER1896D, R=2, L≤5, l₀=1/2. The [output](experiments/control.txt) compares sufficient rounded deficit thresholds for the identical margin. No bound on the actual critical deficit follows from the improvement factor alone.
