# A mixed-clock boundary for long-time coherence estimation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [MM](../phase-2408-monitored-mixing/LAW.md), [RV](../phase-2407-repulsive-revival/LAW.md). Post-design choices: eliminate fast blocks directly, use coincidences for the asymptotic theorem, and retain MM weights for the finite example. These are different estimators.

## MP2409A · CONDITIONAL · Task
Keep MM's two-array input, calibrated controls and site readout. Add independent site pinching at rate γ on each array to difference pinching at rate Γ. Rates are known and stationary, records inaccessible. Let D≥1 and hopping norm cap H>0 be fixed, Γ tend to infinity, and η>0 be fixed. Fixed precision means any specified worst squared disk risk strictly between zero and one is attainable for all sufficiently large Γ with N independent preparations bounded independently of Γ (N may depend on D, precision, efficiency and the noise envelope). Duration may grow. For the converse allow RV's arbitrary site-diagonal dynamics and bounded single hops, fresh inputs and adaptation between trials. No coherent output port or pair hop. The constructive model factors identical spatial Hamiltonians as in MM, allowing arbitrary common continuum packets and complete site collection.

## MP2409B · PROVED · Any-duration converse
Condition on the first individual clock at time τ (rate 2γ). Stop at h=min(T,τ). The common Poisson partition through h, including a terminal difference pinch, yields trace-norm deviation from no hopping at most 4H²h/Γ by RV2407F. If T comes first the terminal pinch is invisible to site readout. If τ comes first the extra pinch must be justified: an individual pinch alone need not already pinch the difference. Instead keep the final unfinished gap unpinched. The completed gaps have the same telescoping bound since their squared lengths sum to at most the full partition sum. In the last gap of length a the deviation from diagonal evolution costs at most 2Ha by integrating the commutator once. Its conditional mean length is (1−exp(−Γh))/Γ≤1/Γ. After the individual pinch both no-hop alternatives give the same state for opposite phases, because the cross term joins different sites on either array. Subsequent dynamics contract trace distance. Taking the two triangle terms with the trace-distance factor one half, one-trial total variation obeys
    q ≤ min(1, 2H²/(Γγ)+2H/Γ)    (γ>0).
The argument conditions on the first clock identity and time, independent of the common partition. Hence worst disk risk ≥max(0,1−Nq) by coupling adaptive histories as in DC2405D. If Γγ is unbounded, along a subsequence no fixed N yields a uniform improvement over risk one. Merely waiting longer cannot avoid this obstruction.

## MP2409C · PROVED · Exact reduction for the opposite direction
Use the conjugate MM controls ±ωJ_x with ω>0 fixed small enough for H. Represent the initial cross term as E⊗conjugate(E) with E=|D><0|. Use the Hilbert-Schmidt space of one array. On this space let L_i be commutation with J_i, J_z=N−D/2 and J_+|k>=√((k+1)(D−k))|k+1>, J_− its adjoint. Then L_z E=D E, L_+ E=0. The normalized ladder B_m obtained by lowering from B_D=E has
    L_z B_m=m B_m,     L_− B_m=√((D+m)(D−m+1)) B_(m−1).
Indeed [L_+,L_−]=2L_z by direct commutation; adjointness and induction give the displayed squared norms by adding 2m at each step, terminating at −D. Different weights are orthogonal. B_0 is diagonal with Hilbert-Schmidt norm one, all other B_m have zero diagonal.

Write the evolved cross term as Σ R_mn B_m⊗conjugate(B_n). The real tridiagonal matrix A representing ωL_x has adjacent entries ω/2 times the displayed ladder weights. Exact coefficient evolution is
    R' = K R − Γ Q R − γ B R,    K R=−i[A,R],
where Q deletes the diagonal and (BR)_mn=(1_{m≠0}+1_{n≠0})R_mn. This follows since a difference pinch retains equal weights while an individual pinch retains only weight zero on that array. Initially R is the projector on index D. These equations preserve positivity: commutator evolution, common dephasing and diagonal attenuation by left and right multiplication each do so, hence also their product limit. At site readout only R_00 survives, and the sum over coincident sites has cross coefficient exactly R_00 by normalization of B_0. The background from the two diagonal inputs is unchanged by the nominal phase setting. Thus with four MM angles the complex score 2 exp(iθ) times the indicator of joint detection at equal sites has expectation η² R_00 z, without knowing the population t.

## MP2409D · PROVED · Controlled slow limit
Write P=I−Q, x=PR, y=QR, μ=Γγ≤C and k=2||A||. All norms below are Hilbert-Schmidt or induced. The full evolution contracts by skew-adjointness and nonnegative damping. Since PKP=0 and B preserves both spaces, variation of constants gives ||y||≤k/Γ and ||x'||≤(k²+2C)/Γ. For r=y−QKx/Γ one has
    r'=−Γr + QKy−γBy−QKx'/Γ.
Hence ||r||≤k exp(−Γt)/Γ + k²/Γ² + k(k²+4C)/Γ³. Substitute into x' and integrate to T=sΓ for fixed s>0. The difference between x(T) and exp(sG_μ)x(0) is bounded by
    k²/Γ² + s k³/Γ + s k²(k²+4C)/Γ²,
where G_μ=PKQKP−μPBP on the diagonal is dissipative. This estimate is uniform over the stated interval for μ.

On diagonal vectors G_μ is the nearest-neighbor generator with rates 2|A_mn|² from m to n and killing 2μ off site zero, by expanding the double commutator. Let L=2 max_m Σ_n |A_mn|²+2C. Then G_μ+LI is entrywise nonnegative. Keeping just the shortest path in its exponential gives
    [exp(sG_μ)]_(0,D) ≥ exp(−sL) s^D/D! product_(m=1…D) 2|A_(m−1,m)|² = b>0.
Thus eventually R_00≥b/2. Fixed-duration linear up/down ramps with bounded slew do not change the limit: in each ramp k remains bounded, ||y||≤k/Γ and diagonal change is at most ramp duration times (k²+2C)/Γ. An initial ramp perturbation propagates contractively. The exact known R_00 including ramps can be evaluated by the finite linear equation; existence of the estimator assumes calibrated coefficients. Dividing the averaged score by η² R_00 and projecting onto the disk gives risk ≤16/(N η⁴ b²). The shortest-path constant can be extremely small. This proves bounded Γγ is necessary and sufficient in A's sense, not that the required N is practical. RV's duration lower bound still applies since the individual clocks commute with the monitored projections and only dephase: alternatively condition on their random diagonal phase kicks, absorbing these into the diagonal control in RV. Thus order Γ duration suffices and is necessary at fixed successful N.

## MP2409E · PROVED · A finite, conservative alternative
Use MM's weighted estimator at D=1024, Γ=.24, ω=6/D, η=.85 and N=15000. Shorten the plateau to 2(m+1)/Γ where m=ceil(60(Γ²+4ω²)/ω²), with two one-unit ramps. The MM moment discrepancy is bounded by δ=2n(n+2)exp(−30), n=2D. Extra clocks can change the expectation of the signed bounded weight by at most 2p and its square by at most p, with p≤2γT and T including ramps, by coupling histories. Erasures are independent. Hence with MM's I the worst risk is bounded by
    4(I+δ+p)/(N η² I²) + [2(δ+2p)/I]².
At γ≤10⁻¹⁰ per array this is below .021. This is a sufficient tolerance only, not an estimate of the largest permissible rate. No claim of clock optimality, Bell certification or robustness to imperfect calibration.

## MP2409F · NO-GO · Fixed fraction
Even an arbitrarily small constant fraction γ/Γ>0 makes Γγ diverge. Part B then excludes uniform recovery with bounded preparations at fixed hopping strength. A fixed percentage of common noise therefore cannot be used as a universal quality criterion. This conclusion does not extend to the direct pair controls of CF2406.

## MP2409G · NUMERICAL · Scope
[Controls](checks/control.py) verify finite bounds and ladder identities. Full priority open.
