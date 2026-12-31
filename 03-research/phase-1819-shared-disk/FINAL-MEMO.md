# CLOSED · A joint decoding advantage for the entire disk

## Record check
[Design](DESIGN.md), [screen](bibliography/), [1818](../phase-1818-intact-score/FINAL-MEMO.md), [1370](../phase-1370-polarization-crossover/FINAL-MEMO.md), [1750](../phase-1750-disk-frontier/FINAL-MEMO.md). Reopen the directional theorem by requiring one shared record for both coordinates. The finite pointer variance and prior width below were chosen after deriving the bounds. Priority OPEN.

## SD1819A · PROVED · Resource model and local information

Use N independent copies of the [1814](../phase-1814-loss-flags/FINAL-MEMO.md) positive compact-band four-rail aperture. In the two determinant words 01,23 inject the logical state (I+xX+yY)/2 with Pauli matrices X,Y and θ=(x,y) anywhere in the closed unit disk. Uniform vacuum transmission η in [3/4,6/7] and relative axes are known. Choose fixed independent passive planes of ranks k_i with sum at most 2N, before seeing the data. Allow recorded random designs. Separate decoding measures one copy at a time with classical feedforward only. Joint decoding allows any POVM on the retained modes. Both return one classical record, loss events included. No phase standard costs, control limitations or filled gate are modeled. The disk coordinates are expectations of incompatible logical observables, not canonical position and momentum.

Put u=1/(2−η), a=η²u², b=η²u. At the center the optimal one-copy classical Fisher traces at ranks 0 through 4 are

    0, 0, a, b, η².

The corresponding sums of separately optimized directional quantum informations are

    0, 0, a, 2b, 2η².

It suffices to use literal signal subspaces. Any local projection with empty extensions factors through the span of the input projections of its retained modes followed by a fixed contraction with vacuum (orthogonalize the input span and complete the output rows with empty ports). Extra modes beyond four cannot help. Ranks zero and one are blind. At rank two the reduced states commute in one fixed occupation basis by AF1816B. Only the double probability varies, so the matrix has rank at most one and [1814 C](../phase-1814-loss-flags/FINAL-MEMO.md) gives a, attained by balanced counting.

At rank three rotate separately within each branch so the omitted orbital is √s e₀+√(1−s) f₀ for 0≤s≤1, absorbing determinant phases in the axes. The retained partner is g=√(1−s)e₀−√s f₀. The supported pairs are g∧e₁ and g∧f₁. Reading total retained charge and resolving the single g against the span of e₁,f₁ is a block measurement preserving the state. There are two informative qubit blocks. Write v=2√(s(1−s)), w=η/(2−η). The intact block has probability q₁=η²/2 and transverse Bloch slope v. The single e₁,f₁ block has probability q₂=η²/2+η(1−η) and slope wv, up to known signs. Indeed losing the omitted orbital contributes complementary branch weights s,1−s, while the aperture single sector contributes η(1−η)I/2 on this pair. All remaining blocks are constant. The longitudinal components are ±(1−2s) and ∓w(1−2s) with the matching sign convention. No discarded port is read.

For a qubit block with center polarization z along Z and transverse slope l, the two symmetric logarithmic derivatives are lX,lY. A POVM element c(I+n·σ) has |n|≤1. Its Fisher trace contribution is at most c l²(1−n_z²)/(1+z n_z) ≤ c l²(1−z n_z). Sum using Σc=1 and Σcn=0. Constant pure blocks are treated directly. One equatorial measurement attains l². Flagging the blocks can only increase information by conditional expectation of the score. Thus the optimal trace is q₁+q₂w²=b at s=1/2 and the quantum sum is twice that. At rank four only the intact qubit of probability η² contributes, giving the last entries.

## SD1819B · PROVED · Sharp global minimax constants

Let R be worst-case mean squared Euclidean error minimized over the specified strategies. Then

    lim N R_separate = 4/a,      lim N R_joint = 3/b.

For separate decoding each rank k costs at most ka/2 in center trace by A since u≥3/4. Conditional scores add in information by zero conditional means. For joint decoding the sum of directional quantum informations is at most 2kb/3 per copy by A and adds on products by AF1816B. These yield total center trace ceilings Na and 4Nb/3 respectively.

For ||θ||≤ε<1 each local state dominates (1−ε) times its center state, by the input eigenvalues and positivity of all channels. Each one-copy POVM has unchanged derivatives by affinity, so its trace increases by at most a factor 1/(1−ε). This also bounds each optimized directional quantum information by taking the supremum over local measurements before adding. It avoids a batch-size exponential factor.

Use independent prior densities cos²(πt/(2d))/d on [−d,d] for each coordinate with ε=√2 d. Integration by parts against the joint data-prior density gives expected dot product of estimation error with total score equal to two (boundary terms vanish). Prior and conditional scores are orthogonal with total prior trace 2π²/d². Cauchy–Schwarz therefore gives risk at least 4/(B/(1−ε)+2π²/d²) for either center ceiling B. One can project estimates to the disk first. Take d=N^(−1/4) for large N. The separate bound is attained asymptotically by splitting copies equally between the two balanced rank-two quadratures. For each use the calibrated center score divided by a. Its expectation is the measured component by affinity. Its second moment is affine, so randomize the signed measurement axis by a fair sign and undo that sign to cancel the linear term. Each component then has variance at most 1/a per use.

For joint attainment retain three modes on M=floor(2N/3) copies with s=1/2. After the flags in A the two groups contain independent equatorial qubits of slopes l=1,w respectively. Correct known signs and use the following joint measurement separately within each group. On n such qubits read the Pauli sum X_n with Gaussian Kraus density

    K(t)=(2πV)^(−1/4) exp(−(t−X_n)²/(4V)),

then read Y_n sharply. These qubits lie in fixed charge sectors. This is a mathematical number-preserving instrument, not a passive circuit specification. Integrating in the X_n basis gives a normalized instrument, pointer variance equal to intrinsic variance plus V, and ignored channel multiplying matrix entries by exp(−(λ−μ)²/(8V)). Equivalently rotate about X by a common centered Gaussian angle of variance h=1/V, by the Gaussian characteristic function. Thus the Y report has mean n l y exp(−h/2). Multiply it by exp(h/2). For both coordinates sum group reports weighted by l and divide by Mb. The estimates are unbiased before disk projection since the mean sum of squared slopes is Mb.

Here is a uniform trace-risk bound with V>1,

    [(1+1/(1−h))Mb + 2V + (Mb)² h²/(1−h)] / (Mb)².

For X, before pointer noise each of M independent flagged sites contributes a weighted sign or zero with second moment b. The two pointer noises add at most 2V. For corrected Y, condition on the two independent rotation angles. Sites including their flags are then independent with second moment exp(h)b. The conditional mean of the sum is M y Σ q_j l_j² exp(h/2) cos(angle_j), since the balanced states have zero longitudinal polarization. The variance of the corrected cosine is cosh(h)−1≤h²/(1−h) by its power series, giving the last term. Use exp(h)≤1/(1−h). Correlation between the two reports does not enter squared Euclidean risk. Projection only helps. Taking V=M^(2/3) proves the upper limit.

## SD1819C · CONDITIONAL · Finite resource separation

At η=4/5 with N=99996, M=66664, V=2048 and d=1/16, separate risk exceeds 0.000073854 and joint risk is below 0.000059745. This guarantees over 19 percent reduction under the stated ideal calibration, storage and measurement assumptions. Both budgets allow 199992 retained modes. Asymptotic constants are 9 and 45/8, a 37.5 percent reduction. This is an advantage of joint decoding plus a changed allocation. It does not contradict directional optimality, nor compare against arbitrary cross-copy passive preprocessing followed by counting. No experimental feasibility follows.

## SD1819D · NUMERICAL · Audit
[Rational checks](checks/local.py) use √2<3/2 and π²<10 (for example π<22/7 by integrating t⁴(1−t)⁴/(1+t²) from zero to one, which gives 22/7−π). [Output](experiments/local.txt). The grid checks allocation inequalities only. Next remove the separate-plane restriction in the shared-record converse and price joint control and calibration. All gates OPEN.
