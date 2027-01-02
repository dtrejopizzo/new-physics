# Contrast versus sector contamination
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [FM2424E–F](../phase-2424-four-mode-threshold/LAW.md) by pricing two different channels on the four retained modes.

## SN2425A · CONDITIONAL · Channel
Keep FM2424A with k=4. Per trial choose clean passive counting or joint readout. For the latter pinch by total retained number. On the two-particle block alone send the subnormalized input Q to
    (1−e)[g Q+(1−g) diag Q]+e tr(Q) I/6
in the selected orbital determinant basis. Here 0≤e,g≤1 are known, possibly budget dependent. Other blocks are unchanged. Allow arbitrary effects afterwards, without a noise flag or pre-channel nonlinear gates. This is a model of unresolved mixing and loss of phase contrast, not an inferred device law. All selections are preassigned as before. Write X=Nb², p=2s/(4s+1), q=4s/(8s+3), V=X^(−q). Define
    H=min(V, max((Xg²)^(−p), (e/(Xg²))^q)).
Use H=V if Xg²=0. Let U be FM2424E's three-term risk expression.

## SN2425B · PROVED · Upper bound
For e≤1/2 and g>0 use FM2424C's randomized exchange divided by (1−e)g. Its mean is restored since the quadratures are traceless and off-diagonal. Its pre-division second moment is bounded by the old second moment plus e times the probability of two retained particles. The latter probability is bounded by the sum of the two same-rail coincidences and four split coincidences. Same-rail terms give O(D) after weighting as in FM2424D. For a split coincidence conditional independence multiplies the orbital occupations. Bound the rail-one factor by one and use PA2420C's weighted orbital estimate 64/(Lm) on rail two. With the rail-one line weight averaging 1/D, multiplying by D²L² costs O(D^(3/2)). Thus the corrected projected second moment is O((D+eD^(3/2))/g²).

Use AP2423E's independent reconstruction. Its final cross error costs O((√D+√e D^(3/4))/(g√X)). In addition to HS2422F's two cutoffs impose D≤(Xg²)^(1/(4s+1)) and D≤(Xg²/e)^(1/(4s+3/2)), ignoring the latter at zero leakage. Taking the floored minimum and switching to zero at small budgets gives the two extra terms inside the maximum in H. Choose the better of this and AP2423F's clean passive scheme. For e>1/2 the passive scheme alone suffices since H≥2^(−q)V. Total upper order is min(1,U+H).

## SN2425C · PROVED · Hard states and projections
Modify AP2423A by replacing each pure pair mass 1/4 by mass 1/8 on that vector and 1/8 uniform on its block. All other sectors and t are unchanged. Schur positivity follows from 16t²≤1/4. The sign perturbation is unchanged and the passive KL proof still holds. Let Q denote the retained two-sector baseline averaged over the two signs for fixed random directions. It contains the incoherent split single contributions and the uniform pair times vacuum contributions: the latter are positive summands since the source itself splits into the diffuse positive piece and a positive remainder including the coherence.

For the transfer from A on rail one to B on rail two let P be exterior projection onto the retained wedge space. Set A'=P Π_A P, B'=P Π_B P using those rail-specific subspaces. For a unit retained bivector z put u=⟨z,A'z⟩, v=⟨z,B'z⟩. Then
    ⟨z,Qz⟩ ≥ c(u+v)/D,       tr Q ≥ c uv/m
with absolute c>0. The first inequality uses the diffuse components and L≤3D. For the second, let h be the projected distinguished orbital on rail one and G the compression to retained one-body space of the rail-two clique projector, with eigenvalues λ₁≥…≥λ₄. Then u≤‖h‖² by contraction with h, and v≤λ₁λ₂≤λ₂ since B' is the exterior square of G. The projected split mass is at least
    (‖h‖² tr G−⟨h,Gh⟩)/(64m) ≥ ‖h‖² λ₂/(64m),
by summing squared projected wedges of the distinguished orbital and clique basis. The reverse transfer has the same bounds with rails exchanged.

## SN2425D · PROVED · Arbitrary post-channel effects
Assume e≤1/2. Pinch and refine effects as in FM2424B. Sectors other than two obey the passive per-cell bounds since the sign change has at most two particles and the zero and one sectors have determinant bases for each refined vector. For a two-sector unit vector z the output baseline is at least a constant times each of ⟨z,Qz⟩ and e tr Q. Indeed Q≤6 diag Q by Cauchy applied to its Gram vectors. The raw sign perturbation tested on z has mean square ≤16 b²t⁴ times the sum of uv for the two transfers divided by DL, by independence and isotropy. The preceding lower bounds thus bound the coherent contribution to expected chi-square by
    O(b²t⁴ g² min(1/D,1/(e D^(3/2)))).
Use uv/(u+v)≤1, treating zero numerator separately. The diagonal and replacement parts are mixtures of determinant cells, so weighted Cauchy against their own weighted baselines gives O(b²t⁴/D^(3/2)) by AP2423B–C. Adding squared changes costs at most a constant factor. Integrating the refined bounds costs at most 16. For e>1/2 the channel is further replacement applied to e=1/2, so that lower bound suffices.

## SN2425E · PROVED · Matching rate
In AP2423C's conditional sign test take D the ceiling of a sufficiently large constant times
    max(1, X^(1/(4s+3/2)), min((Xg²)^(1/(4s+1)), (Xg²/e)^(1/(4s+3/2)))).
Use zero for the inner minimum at g=0 and omit its second argument at e=0 otherwise. The product divergence in D above is then small because both the passive term and at least one coherent bound are small. Testing gives lower order min(1,H). FM2424E supplies the independent lower order min(1,U) by data processing. Consequently minimax squared orbit risk is of order min(1,U+H), uniformly in the stated channel parameters.

## SN2425F · PROVED · Controls and threshold
At fixed g>0 and e=0, p>2s/(6s+1), so the ideal rate survives. At any fixed e>0 the passive order returns, even with perfect downstream measurement. For FM2424F's s=1/8, b=N^(−1/4), M=N and constant positive g, leakage e=N^(−a), a≥0, gives decay exponent
    min(1/14, 1/16+a/8).
Thus a≥1/14 recovers the ideal exponent. This is a threshold for this specific unflagged noise law. It is not a measured leakage tolerance for a chip. Unknown channel calibration, flagged errors and microscopic dynamics remain open.

## SN2425G · NUMERICAL · Checks
[Controls](checks/control.py) test rational channel normalization, split trace inequalities and the exponent crossover. They do not establish the hardware model or priority.
