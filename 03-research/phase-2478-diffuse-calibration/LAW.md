# Diffuse populations with paid calibration
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [OB2477F](../phase-2477-occupation-blocks/LAW.md) by separating the pairing component hidden in diffuse directions from the bias and variance of neutral scores.

## DC2478A · CONDITIONAL · Class
Keep OB2477A's three batches, capped continuum shell, ε,m,D,N, fixed flag, unit efficiency and known visibility floor. Replace the neutral condition by T=S+E+F, positive summands with rank S≤q fixed, tr E≤C ε. For every unit decomposable clique wedge h require
    ‖F‖≤C ε,    h*Fh≤C/m².
At 0<s≤1/4 no shape is supplied. At 1/4<s<1/2 let F=Σ θ_l F_l with a fixed finite list of known positive shapes satisfying the same two bounds, unknown coefficients in [0,1]. For a center u uniform on the complex unit sphere, J_u v=u∧v on its orthogonal complement. Require a known testable set of centers of probability ≥c>0 on which for every real vector z
    σ_(2q+1)(J_u* (Σ z_l F_l) J_u) ≥ c ‖z‖₂/m²
(singular values decreasing). Shape knowledge is a model assumption. Only the intensities are calibrated. We prove expected squared orbit loss O(ε).

## DC2478B · PROVED · Calibration on signal trials
In the smoother class draw one center conditioned on the specified set using only design randomness. In batch one use a separate fixed fraction of N signal trials to estimate H=m J_u*T J_u. Let b=tr H. The Haar mean before conditioning is 2 tr T so E b≤2/c. RF2473B with unweighted partners gives real quadratic variance ≤C m² b after scaling by m. Use 32m equal median blocks on a 1/4-net of size ≤81^m. Conditional on u the expected maximum absolute median error is O(√(m³ b/N)). Indeed at multiplier t of that scale the tail is bounded by min(1,81^m 2^(32m)(C/t²)^(16m)) by Chebyshev and a half-block union, integrable uniformly. Zero trace gives zero scores. Expected error is O(ε) by Jensen.
Fit jointly a positive rank ≤q matrix of norm ≤m and the shape coefficients in their cube to minimize maximum net discrepancy for their sum (shapes compressed and scaled by m). The true rank term is feasible. The omitted positive E contributes expected norm ≤2 tr E/c after scaling. Triangle comparison and net approximation therefore give expected operator error O(ε) for the fitted sum relative to the true sum excluding E. The rank difference has rank ≤2q. On its kernel the operator difference equals the shape difference, whose norm on that kernel is at least its (2q+1)st singular value by dimension. Hence
    E r ≤ C m ε,   r=‖θhat−θ‖₂.
The fit is a statistical construction with no computational efficiency claim.

## DC2478C · PROVED · Bias budget
Write Fhat for the fitted combination. In the rough class use Fhat=0 and r=1, still satisfying E r≤C m ε. In both cases r is bounded. Conditional on calibration let Δ=F−Fhat. For any unit wedge h,
    |h*Δh|≤C r/m²,    ‖Δ h‖²≤C r² ε/m².
For the second bound apply ‖F_l h‖²≤‖F_l‖ h*F_l h to each term and use the fixed list size, or apply it directly to F. The same inequalities hold for orthogonal compression to an occupation block and its supported wedges.
Use OB2477B's independent first-batch occupation estimate and blocks. With d the band size, w=(d/m)^(1/4), e the local E trace, put
    a=ε w+e+r d/m².
Then E Σ a=O(ε) since Σd≤m. Moreover Σ a≥c' ε for large m by the complete penultimate dyadic band. For the target itself the global vacuum minor xx*≤T gives
    x=√S f+√E g+√F h',    ‖f‖²+‖g‖²+‖h'‖²≤1
by applying each square root to T^+ x. Thus ignoring the last two components in the span analysis costs O(ε) once globally. The projected first component on each block has outer product bounded by local S and hence is √S_local times a contraction. No independent phase per block is assumed.

## DC2478D · PROVED · Corrected rows and columns
Use the OB2477C frame on local S. Its occupation bound still holds because S≤T. For each center B=√d J_u Z subtract B*Fhat B from the batch-two Hermitian row estimate before the rank-q fit (equivalently shift every quadratic median). Every Bp is a wedge of norm ≤√d for unit p. Hence the residual operator bias from Δ is ≤C r d/m² by Rayleigh quotients. The raw variance still uses the full T with occupation bound 3/d. The local E trace event is unchanged. Thus OB2477D applies with the increased a, giving fit error O(j a) relative to B*S B and proof coefficients with summed squared norm O(1/(j a)). For the target √S_local f_local the approximating columns are S B_i, the missed squared mass O(j a), and the summed local S row energies O(1+1/(d j a)).
In batch three subtract Fhat B_i p from each measured column on a fitted axis p, always compressing to the same block. Conditional mean becomes (S+E+Δ)B_i p. The E contribution to squared synthesis error is O(e²/(j a)) on the good frame, since ‖B_i*E B_i‖≤C e. The Δ contribution is
    O(r² d ε/(m² j a)) ≤ O(ε r/j)
per block, but summing this last loose estimate could lose a logarithm. Instead use a≥ε w to sum the original expressions:
    Σ r² d ε/(m² j a) ≤ C r²/(j m)
by geometric summation of (d/m)^(3/4). Its expectation is O(ε/j) by bounded r and B. This argument also covers a truncated final band.

## DC2478E · PROVED · Risk and scope
In the OB2477E raw variance bound the extra full F row term is ≤C d/m²≤C/d by A. The E term costs O(e) on good frames. Thus the weighted diagonal variance after fitting still has bracket O(1+1/(d j a)), using D's energy bound and j a times the coefficient norm squared. The original local calculation gives O(j² a) since a≥ε w. Conditional on calibration and occupation success, the independent groups retain a uniform success probability. Charge the first good index separately in each block by geometric summation, bounding the squared Δ bias by its j=1 expression. C and D give total expected missed mass O(ε). Failure and simultaneous product validation on all measured columns, joint star estimation and clipping are exactly as in OB2477E. No additional batch or background-only source is used. FD2460's star family has F=0, so the sequential lower power matches for s≤1/4. For smoother shells this proves an upper bound only.

For an extensive example split the m orbitals into equal halves up to rounding and use F_1,F_2 equal to the two internal wedge projectors divided by m². Their traces tend to 1/8 each. Select centers whose two squared projections are both ≥1/4, an event of probability bounded below by the Haar coordinate second moments (each half mass has mean tending to 1/2 and variance O(1/m)). On partners within a half perpendicular to its center projection the corresponding compressed projector acts by that half mass and the other vanishes. Each such space has dimension above 2q eventually. Choosing the larger coefficient proves A's separation. Both intensities can be one with remaining vacuum, and a small fixed early coherent pair may be added with positive vacuum minor. Thus the class includes constant diffuse trace. The shape I/L with intensity 1/2 covers OB2477F exactly.

## DC2478F · NO-GO · Intensity identification
Duplicate the identity shape I/L. Coefficients (1/2,0) and (0,1/2) give the same pair block and the same full state with remaining vacuum. No record distinguishes the coefficient vectors. This only refutes unconditional parameter identification. Their shared sum could still be calibrated. Arbitrary unknown smooth-regime shapes remain open.

## DC2478G · NUMERICAL · Controls
[Exact grids](checks/control.py) check block sums, half-space dimensions and the occupation scaling. Independent priority is open.
