# CLOSED · Two mixing regimes excluded from a strict trace gain

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [1824](../phase-1824-shared-rigidity/FINAL-MEMO.md) on the interior trace comparison. [1815](../phase-1815-pooled-deficit/FINAL-MEMO.md) supplies the dual, [1819](../phase-1819-shared-disk/FINAL-MEMO.md) the independent benchmark. The local variational relaxation was developed after design. Priority OPEN.

## PW1825A · PROVED · A dense mixing obstruction

Use the center of the two-electron disk of 1824, N independent positive-band copies with common vacuum aperture transmission 4/5. Keep 2N passive modes with empty extensions and arbitrary collective decoding. Set h=η²/2. Normalize each directional information by 2Nh, and let J be the average of the two normalized directional quantum informations. By SR1824C the regularized supremum of J is the simultaneous isotropic benchmark. The independent construction gives 5/9 asymptotically.

Choose a rank 2N projection R in the missed signal space as in SR1824A, with diagonal copy blocks Q_i. Write

    b = Σ Tr(Q_i−Q_i²)/N,    z = Σ 2||Z_i||²_F/N,

where Z_i connects the two branch planes within Q_i. Thus b is the off-copy squared Frobenius mass divided by N, between zero and one since Σ||Q_i−I/2||²_F=N(1−b). In particular z≤1−b. If signal rank is deficient the bounds hold for each such choice. These quantities describe the subspace, not a rotation of the output basis.

For either direction the 1815 dual G pairs with the Hermitian residual at 2Nh. Work with the real state inner product. When G maps a word x to y with amplitude t and has no reverse entry, its cost in squared dual norm against Hermitian tests is only

    ρ_x² |t|² / (ρ_x+ρ_y).

Indeed the two conjugate test entries together cost (ρ_x+ρ_y) times their common squared magnitude. This includes zero-weight outputs. For cross-copy entries of G the donor starts intact and ends with one orbital on the opposite branch. No reverse transition can restore the original pair by adding just one orbital. No same-copy term connects different copy charges. The changed words fix both indices, so these savings sum without interference.

In the recipient let q be the raised-to-original weight ratio. For a vacant target orbital the possible initial words are vacuum (weight .04, q=2), its mate (.08, q=4), or the opposite branch singletons and pair (.48 total, q=0). The donor ratio is 1/4. Thus the cross-copy factor 71/25 in PD1815B can be replaced here by

    .04·9/(1+2/4) + .08·25/(1+4/4) + .48 = 43/25.

Keep the old local costs. The normalized squared dual norm in units Nh is at most 2(2−b−z)+5z+(43/25)b = 4+3z−7b/25. Cauchy–Schwarz gives

    J ≤ 1−2/(4+3z−7b/25) ≤ 1−2/(7−82b/25).

Consequently a strict gain needs z>1/6+7b/75 and b<125/164. Fully spread Q_i=I/2 gives at most 43/93. This also applies to separate decoders optimized for each axis on the same subspace.

## PW1825B · PROVED · A local upper bound at arbitrary batch size

Here is a fixed-dimensional relaxation for the opposite limit. On one copy use the real Hilbert space of number-preserving Hermitian matrices with norm squared Tr ρ T², identifying null columns, where ρ is the local center state. Its support consists of vacuum, four singles and the two branch pairs. Let L be the local directional score. For a vector u define the real linear map

    D_u T = [T,a(u)] on supported input columns.

It is well-defined because annihilation preserves support. Take the output norm from the same weighted column sum on lowering matrices, with real inner product. In particular outputs on the supported inputs have charge zero or one, or vanish. Write D_u* for the real Hilbert adjoint. For 0≤Q≤I define

    F_L(Q) = inf over four lowering matrices F_j of
       ||L−Σ_j D_{Q e_j}* F_j||² + penalty(Q,F).

Here e_j are the four orbital basis vectors. To specify the penalty exactly, let d_j be columns of (Q−Q²)^(1/2). The penalty in the preceding display is

    4 Σ_l ||Σ_j (d_j)_l F_j||².

The conjugation convention is a(u)=Σ conjugate(u_l) a_l, with inner product linear second. The penalty is independent of the chosen factor with the same column Gram. It is intentionally conservative.

For each copy i use the missed vectors R e_{ij}, with local part Q_i e_j. Test the lifted record score T against their commutators using the corresponding local odd F_j. These commutators vanish by accessibility. The resulting dual for a single term is F_j ρ_global a(u)* ρ_global⁺−a(u)* F_j as in SR1824B. Locally take its real projection to Hermitian columns, giving exactly D* above. Its local mean is zero since the commutator of identity vanishes. This projection preserves the real pairing with global T by slicing the other sites in their center states.

For the remaining off-copy component the external coefficient columns have Gram Q_i−Q_i² by idempotence of R. For each external orbital l the combined donor operator is Σ_j (R e_{ij})_l F_j. Its dual squared norm is 71/25 times its local squared norm: the two terms add by odd anticommutation, and the sum of recipient weights times (1+q)² is the unprojected factor in A. Distinct external orbitals give distinct outputs for each input. Different donors have different ordered charge changes. The contributions are also orthogonal to centered local terms. Replacing 71/25 by 4 gives the displayed penalty. No statement of orthogonality after Hermitian projection of the off-copy terms is needed.

Now ⟨S,T⟩=I and ||T||²≤I for the directional record information I and summed score S, by PD1815A. Subtracting all these duals from S preserves that pairing. The squared norm of the remainder bounds I and separates into the displayed local objectives. Taking infima and then optimizing the measurements gives

    J ≤ Σ_i f(Q_i)/N,   f(Q)=(F_X(Q)+F_Y(Q))/(4h),

where X,Y are the two local scores. Thus the relaxation concerns a single four-orbital positive contraction. The bound need not be tight for nonprojectors.

## PW1825C · PROVED · No persistent benefit from vanishing mixing

For a projection Q onto a missed plane, the penalty vanishes. The infimum is the squared norm of the projection of L onto the common kernel of all D_u with u in the missed space, by finite-dimensional orthogonal decomposition. The retained number-preserving algebra lies in this kernel by CAR. To compare the optima, take a kernel element T and subtract its vacuum scalar. On singles its Hermitian block H has zero rows along the missed space by the commutator condition, hence zero columns there. Subtract the retained one-body lift of H. The remainder annihilates vacuum and singles. On each supported pair its image is killed by all missed annihilators, so lies in the two-particle wedge of the retained space K. If a linear combination of the supported pairs projects to zero in that wedge, its image is orthogonal to all projected supported pairs by Hermiticity. In this last case the image need not vanish when the projected pairs fail to span the retained wedge. To remove these surplus directions, orthogonally project the total retained-wedge part of the original T on supported pairs onto the span of the projected pairs. This preserves the pairing with L, decreases the norm and respects Hermiticity. On that part the scalar and lift already factor through the projected input, since they preserve missed occupation number. The resulting Hermitian map on the projected span extends to the entire retained wedge and replaces the two-particle retained block independently of the vacuum and single blocks. Components with missed particles remain exactly those of the scalar and lift. Thus the objective 2⟨L,T⟩−||T||² cannot decrease. This establishes equality with the accessible directional quantum information by the symmetric score variational formula (complete the square in the retained state).

By SD1819A, for retained rank k=4−Tr Q the values of f are therefore at most 0,0,25/72,5/6,1 respectively for k=0 through 4. In particular f(Q)≤(5/18)(4−Tr Q), with equality possible only for ranks zero and three. For arbitrary contractions f is upper semicontinuous: it is an infimum of continuous functions of Q and bounded between zero and one. For any ε>0 compactness now supplies τ>0 such that

    Tr(Q−Q²)<τ implies f(Q)≤(5/18)(4−Tr Q)+ε.

Otherwise a subsequence would converge to a projection violating the projection bound. At most fraction b/τ of copies violate the premise. Summing shows J≤5/9+ε+b/τ. Hence b tending to zero precludes any positive limiting premium, without assuming continuity of Fisher information through rank changes. The bound gives no numerical lower cutoff on b for an unspecified premium.

## PW1825D · NUMERICAL · Check and remaining test
[Replay](checks/local.py) checks the absence of reverse entries and all 32 ordered off-copy costs on two copies, plus the [threshold](experiments/local.txt). The results exclude two limiting mechanisms. The existence of a finite pooled plane with J>5/9 remains OPEN. Next test the four-orbital relaxation on intermediate contractions, retaining the sharper unprojected coefficient where useful. Priority and all gates OPEN.
