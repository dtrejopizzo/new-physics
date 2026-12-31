# A quantum register with distant occupation counters
## Record check
[Design](DESIGN.md), [screen](bibliography/), [clock cluster](../phase-2062-clock-cluster/LAW.md), [classical deletion](../phase-2060-weak-port/LAW.md), [thermal density](../phase-2056-local-bases/LAW.md), [score](../phase-2055-clock-compression/LAW.md). Conditional readout, the comparison of experiments and the Poisson crossover were developed after design. Independent priority remains open.

## DT2063A · PROVED · The hybrid experiment
Take a finite gauge-invariant quasifree covariance bI+ff* with 0<b<1, j=1−b, C=bj, and total excess strictly below j. Differentiate along a smooth scalar path at fixed b. Split the modes into a quantum register and counted ports at arbitrary clocks. Let s be register excess, d its derivative, u_i the port excesses and w_i their derivatives. Dephase the counted modes in their occupation basis and retain the entire register. Denote the thermal register density by T and the independent Bernoulli(b) reference on the counted bits by B. Put z_i=(x_i−b)/C, U=u·z, V=w·z.
Write the register marginal as TD. Then the unnormalized block at record x is
    B(x) T (D+U I),     derivative B(x) T (D'+V I).
Indeed the relative density on all modes is I+[dΓ(ff*)−b‖f‖²I]/C by rotating f into a single mode and checking its two occupation ratios. Dephasing removes cross bilinears involving counted modes. T is scalar on each number sector, so commutes with these register matrices. The floor D+U I≥ρI holds with ρ=1−(s+Σu_i)/j. No product assumption on the measured occupations is made.

## DT2063B · PROVED · Exact residual and attainment
Use J_D(X)=(DX+XD)/2 and write S=J_D⁻¹(D') for the symmetric logarithmic derivative of the register. Its information is Q=Tr T D S². The hybrid information F satisfies
    F−Q = E_B Tr T R J_{D+U I}⁻¹(R),    R=V I−U S.
In each block the score is S+J_{D+U I}⁻¹(R). Expand its weighted square. The cross term averages to zero by centering of R, and the term in S² averages to Q. All operators preserve number so the weighted trace manipulation holds. This gives the two-sided estimate
    P/[C(1+(s+Σu_i)/b)] ≤ F−Q ≤ P/(Cρ),
    P=Σ_i Tr T (w_i I−u_i S)².
Diagonalize D and bound every inverse mean of two eigenvalues, then use E_B z_i z_k=δ_ik/C. Equality F=Q requires all residual matrices to vanish. If any u_i>0 this forces S scalar, hence zero by score centering, and all w_i zero. In particular zero port slope alone does not imply zero information gain.

Freeze a bright mode in the register along its amplitude, and a dark mode along the orthogonal tangent. For s>0 define a as the bright-dark entry of the covariance derivative. Set
    D₀=1−s/j, D₁=1+s/b, D₂=(D₀+D₁)/2,
    v₀=−d/j, v₁=d/b, v₂=a/C,    t=(j,b,2C).
These are the two diagonal relative eigenvalues and the off-diagonal mean, with the corresponding derivative entries and thermal weights. All other modes are spectators to first order as in CC2055B. For a single-mode register drop the last term. Thus
    F−Q=Σ_{l=0}² t_l E_B |V 1_{l<2}−U v_l/D_l|²/(D_l+U).
The record-dependent score has diagonal values (v_l+V)/(D_l+U) according to the bright bit l=0,1 and off-diagonal v₂/(D₂+U) on singles. It is a constant plus a number-preserving one-body operator. A passive rotation chosen after reading the ports followed by occupation counting diagonalizes it and attains F pointwise by the score inequality in CC2055B. This assumes ideal retention and control of the register. At s=0 use D=I,D'=0, with the scalar term alone.

## DT2063C · PROVED · Arbitrarily separated clocks
For the IS2049C packet let the register clocks have diameter at most .012, or coincide. Count all other modes at any clocks without mixing them into the register after capture. In the endpoint representation of CL2062B let r_i be the squared Euclidean norm of the two complex response coefficients of counted port i. These are known design quantities before source phase and gain. Write M²=E²+H² as there. Since the endpoint matrix has norm 2 times the endpoint mean V_packet and its derivative is traceless with eigenvalues ±√(M²+G²), one has
    u_i≤.387 r_i,    |w_i|≤√1.003 M r_i.
Use Q≤h M² and s≤s₀ with (h,s₀)=(3.735,.243) for coincidence and (4.275,.260) for diameter .012. The first norm cap follows by completing the passive rows at the common clock and averaging squared responses bounded by .243 in TC2059D. For the other cap use √s≤√.243+.026√.387 by CL2062C.
In the register, Tr T S²≤Q/(1−s/j). Also |Tr T S|≤√Q s/√((b+s)(j−s)) by subtracting Tr TD S=0 and applying weighted Cauchy with Tr T (I−D)²/D=s²/[(b+s)(j−s)]. This last fraction increases with s since b+s>s and j−s decreases. Expanding P in B and using total excess ≤.72 gives
    F/M² ≤ h + K Σ r_i²,
    K=[1.003+2·1.002·.387 √(h s₀²/((b+s₀)(j−s₀)))+.387² h/(1−s₀/j)]/[bj(1−.72/j)].
By H, Σ r_i²≤.0029 at coincidence or ≤.00032 at diameter .012 suffices for F<4.35 M². TC2059B's freely spaced pair therefore wins. The test allows arbitrary finite multiplicity and continuum delays. It controls a different resource from total port weight. A separated bank split equally over n distinct ports with identical clocks within each split and thermal ancillary inputs replaces r_i by n copies of r_i/n. Its total excess is unchanged and its contribution to the test falls by n. Such splitting can be done after recombination before equal gates. Detector count is not free in an actual implementation.

## DT2063D · PROVED · Fixed-background dilution
Split a single remote mode of excess u>0 and slope w equally as above, retaining s,d,a. Then U=uZ, V=wZ with Z=(K/n−b)/C for K binomial(n,b) under B. For fixed b,
    F_n−Q = (1/(nC)) Σ_l t_l |w 1_{l<2}−u v_l/D_l|²/D_l + O(n^(−3/2)).
Indeed E Z²=1/(nC). For each denominator replacing the inverse by 1/D_l costs at most u E|Z|³/(ρD_l) in the expectation with numerator Z². The fourth moment is [n E z₁⁴+3n(n−1)/C²]/n⁴ by independence, so Cauchy gives the claimed error. Under coherent retention of the remote modes the inverse splitter recovers the original mode with thermal spectators. Thus dilution is a property of the imposed classical record.

## DT2063E · PROVED · Vanishing background and the crossover
Now allow b=b_n→0 independent of the parameter, holding the signal and tangent fixed with s+u<1 and s,u>0. This is a different covariance family outside the stationary nuisance box. Let A=1−s. For n b_n→λ in [0,∞] the limiting excess is
    |w+u d/A|² L(λ),
    L(λ)=E[(K/λ−1)²/(A+u(K/λ−1))] for 0<λ<∞, K Poisson(λ),
    L(0)=A/[u(A−u)],     L(∞)=0.
For any D_l the centered expectation E Z²/(D_l+uZ) equals
    [D_l² E(1/(D_l+uZ))−D_l]/u² ≤ D_l/[ju(D_l−u/j)].
This is bounded uniformly for large n. The last two register weights vanish while v_l/D_l remain bounded. For the first term the reciprocal is uniformly bounded. At finite positive λ the binomial masses converge pointwise to Poisson masses by the factorial formula and (1−b_n)^n→exp(−λ). Tails are uniformly bounded by n b_n divided by the cutoff, giving convergence of the reciprocal expectation. At zero, K=0 with probability tending to one by Markov, giving the stated value via the reciprocal identity. At infinity use E Z²=1/(nC) and the uniform floor. These bounds control the limit without interchanging an unbounded moment with weak convergence.
L strictly decreases between positive finite rates: thin the larger Poisson count independently with probability λ_small/λ_large. The factorial series gives a Poisson count of the smaller mean. Its normalized conditional mean equals the larger normalized count. Strict convexity of z²/(A+uz) on z≥−1 (second derivative 2A²/(A+uz)³) and positive conditional variance at count one give the strict inequality. The endpoint values follow also by the reciprocal argument for Poisson counts. Here K has the reference law, not the observed law.

## DT2063F · NO-GO · No uniform dilution without a background scale
Take two orthogonal captured modes with positive fixed s and positive varying u, d=a=0, w nonzero and total below one. For example choose s=.14 and u=.09+.006 sin θ. Split the latter mode. The unitarily split covariance remains physical for b≤.5. At θ=0 the sequence b_n=1/(n+1)² gives a positive limiting information excess by E, whereas at every fixed positive admissible b with strict floor it tends to zero. The packet geometry also supplies a nonzero coefficient. In [CC2027A](../phase-2027-calibrated-clocks/LAW.md) keep one port and split the other, with the positive sign at θ=0 and fixed g=.9. Equal magnitudes give s=u=.9(A_packet+C_packet)/2, d=w=.9 S_packet/2 and a=0. Hence w+ud/(1−s)=w/(1−s) is nonzero. The background change here is still an imposed effective covariance. This refutes a uniform inverse-count law over backgrounds approaching zero. It does not assert that the converter realizes this change of sea.

## DT2063G · PROVED · Adaptive comparison and calibration
Replace the remote counts by independent background bits at the true b, retaining the register. At a fixed parameter both hybrid states commute by A. In their common eigenbasis the chi-squared divergence from the actual distribution to the replacement (replacement in the denominator) is
    χ²=‖u‖² Tr T D⁻¹ / C
by summing U² against the thermal reference. Any within-shot readout is stochastic processing in that eigenbasis, so Cauchy bounds its chi-squared divergence by the same number. For N fresh shots with classical feedback and uniform per-history bound χ²≤ε, conditional iteration of the squared likelihood ratio bounds total variation by √((1+ε)^N−1)/2, capped at one. This also bounds the change of expected loss for losses in [0,1]. The replacement retains unknown background information. It is not a free simulation without calibration. Under the matched assumptions in WP2060G, C separately transfers the direct Fisher converse by conditional additivity for actions meeting the test. Strong remote banks, coherent cross-bank mixing and the unrestricted frontier remain open.

## DT2063H · NUMERICAL · Checks
[Control](checks/control.py), [output](experiments/control.txt). Rational upper roots and finite binomial sums verify the thresholds and residual identity with nonzero register coherence. After the first two lines each row gives n and floor billionths of excess at .054, 1/(n+1) and 1/(n+1)². These are synthetic controls, not measured devices or evidence of priority. Next bound strong separated banks by retaining the score compatibility constraints across records.
