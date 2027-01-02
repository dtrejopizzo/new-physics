# Thermal bound with all four clicks

## Record check
[Design](DESIGN.md), [screen](bibliography/), [thermal comparison](../phase-3022-thermal-scale/LAW.md), [encoder and analysers](../phase-3021-parallel-transit/LAW.md), [insertions](../phase-2991-transit-energy/LAW.md), [ports](../phase-3019-local-transit-ports/LAW.md). Reopen 3022-7 by observing both labels, axis and all clicks. The radial prior and numerical margins were selected after the design.

## RL3023A · CONDITIONAL · Experiment
Keep 3022A including the fixed density and energy conventions, now requiring the actual 3021 transit instead of allowing arbitrary selected dynamics. Use its monotone up and down ramps, 0≤f≤1 on a unit support, slope at most 200, integrated phase h≤3.144. Keep the same passive bath capture, rail effects, flip rates, shot split, nuisance and known-channel signal comparator. The observable is the entire classical record of this apparatus, without coherent access to loss channels or other modes.

## RL3023B · PROVED · Local occupation along linear characteristics
Write T for dimensionless temperature above 107700, C for equilibrium covariance and g(k) for the continuous square root of its Fermi function. By 3022B, g²≤ν exp(−k²/T)/(1−ν), ν=.005946. Thus |g'|≤|k|g/T and

    ∫ |g'|² dk/(2π) ≤ ν/((1−ν)4√(πT)) ≤ ν/(2√T).

For ring momentum step b=2π/L, Cauchy on each cell gives Σ_j |g((j+1)b)−g(jb)|² ≤ b ∫|g'|². Telescoping and the sequence triangle inequality multiply this bound by m² for shift m. Summing with squared Fourier coefficients of f and applying Parseval gives

    ||[f,√C]||²_HS ≤ ||f'||²₂ ∫|g'|² dk/(2π) < .061²,

since total variation two gives squared derivative integral ≤400. Along a linear characteristic let U be the driven one-body propagator. Commuting √C through the interaction-picture evolution and integrating with unitary factors costs at most h times this Hilbert–Schmidt norm before squaring, since free evolution commutes with C. Hence

    Tr(f U C U*) = ||√f U√C||²_HS ≤ (√.541 + .061h)² < .87.

This uses the initial uniform density and holds at every pulse fraction. The transported covariance also has operator norm ≤ν.

## RL3023C · PROVED · Curved selected branch
Purify the thermal gas as a Slater projection with occupied columns (√C,√(1−C)) on system and auxiliary copy. Use finitely many initial momentum columns first, filling the remaining auxiliary modes only. The physical covariance then lies below C, so B applies by order even after transport. The insertion argument of 2991B acts with f extended by zero. One insertion costs √(.87²+.87)<1.28 and two cost at most 1.28(.87+2+3√.87)<7.3. The finite physical particle sectors have the same bounded perturbation and weak differentiation justification as 2991C. Taking the cutoff away is legitimate since the omitted occupation sum tends to zero at fixed L,T, so the purifications in the auxiliary hole representation converge in norm (squared tail error at most twice that sum). All compared propagators are sectorwise unitary.

With a=τ and β as in 3021, 2991C now bounds the transit error by

    e = 12·10⁻⁶(24+32h·1.28+8πh·1.28+16h²·7.3) < .016902.

The linear selected state has bath count probability ≤ν after passive capture by the covariance norm bound at every packet coordinate and orthogonality of coordinates. For the exact single launched branch B before encoder corrections, ||nB||≤.078+e+.000144 including launch. The unselected A has ||nA||≤.078. Thus for the interval projection E, t=⟨A,EB⟩, x=|t|, we have |⟨A,EnB⟩|<.008. This additional small factor on the driven side is essential.

## RL3023D · PROVED · Raw likelihood
Fix axis and labels. In one input block let M_j be the joint effect for the four recorded bits j. For actual normalized branches A',B' the probability is

    p_j(z) = (a_j+b_j)/2 + Re(z m_j),
    a_j=⟨A',M_j A'⟩, b_j=⟨B',M_j B'⟩, m_j=⟨A',M_j B'⟩,

up to conjugation and block sign by convention. Even revealing the block is allowed for this upper information bound. Let P_j be the product of free flipped bath probabilities alone. Then a_j≥.248 P_j. Indeed the free branch factorizes from both baths, stays on rails 00, and misses either spatial interval with probability ≤2(.001)² by the union bound. Per line the ideal-encoder free propagation costs four units of .000144 in norm (launch, two transit durations and output), plus actual encoder error .000288. Inside both intervals the smaller rail bit probability is .01+.98·.997/2.

For the ideal encoder with actual launches, the bath effects on one line are D₁=.01+.98n and D₀=1−D₁. Their free probabilities exceed or equal .01 and .984 respectively. Their interference amplitudes with E have moduli at most .01x+.008 and x+.008. Put

    S=(x+.008)²/.984 + (.01x+.008)²/.01.

Each rail bit contributes an off-diagonal factor of modulus .98·.997/2 multiplying E. Summing both rail outcomes per line and tensorizing gives weighted norm (Σ |m_j^ideal|²/a_j)^(1/2) ≤ S/(2√.248). Replacing the ideal free bra first costs ≤.000288/√.248 in this norm since its error vector has unchanged free baths, hence squared M_j norm at most .000288² P_j. Apply effect Cauchy and sum the ideal ket probabilities. Replacing the ket with actual bra fixed costs ≤.000288 by the same argument with denominator a_j. Consequently the weighted norm is at most W=1.005 S+.001.

## RL3023E · PROVED · Integrated information
Write p₀ⱼ=(a_j+b_j)/2. Since |m_j|≤p₀ⱼ, averaging reciprocal probabilities at z and −z costs at most 1/(1−|z|²) relative to 1/p₀ⱼ. The trace of the Fisher matrix is Σ |m_j|²/p_j. Under disk density 3(1−|z|²)²/π the average reciprocal radial factor is 3/2, so integrated trace is at most 3W² per target, uniformly in settings. The prior score −4z/(1−|z|²) in real coordinates has mean squared norm 24 by radial integration. References are independent of z. Summing the two integration-by-parts identities of 3022D and applying vector Cauchy gives raw minimax risk ≥4/(24+82500 W²). This includes biased processing and the full record. The signal oracle still has risk at most 1/(1+25000 d²) for d=.707 max(0,x²−.000576).

## RL3023F · NUMERICAL · Exclusion
The [rational check](checks/control.py) bounds W at each right endpoint and d at each left endpoint of 10000 equal cells covering [0,1]. The [result](experiments/control.txt) gives signal oracle risk divided by raw risk below 8.605. The common nuisance argument of 3022D applies. Discarding bits cannot improve minimax performance.

## RL3023G · NO-GO · Scope
Thus even keeping all clicks cannot restore 59 in this apparatus. The smaller bound than 3022 reflects additional dynamical control and a different prior. It does not order the actual risks in reverse. No positive gain is certified. A different curvature can change both the thermal scale and the error estimate. Test their coupled dependence before extrapolating to another device.
