# CLOSED · A passive obstruction and a density-interaction implementation

## Record check

[Design](DESIGN.md), [sources](bibliography/), [check](checks/readout.py), [receipt](experiments/readout.txt). Reopen [1061](../phase-1061-joint-classical-phase-record/FINAL-MEMO.md) route 1 under explicit detector restrictions. Test the exact elementary pair record including its sector labels on the whole selected input space. No claim about alternative sufficient statistics. Priority OPEN.

## PRO1062A · NO-GO · One forbidden outcome

Allow finite passive number-preserving orbital rotations, ancillary Slater determinants and classical mixtures thereof, adaptive individual occupation projections and arbitrary classical processing. For an upper comparison even grant both partners at once. On a fixed two-electron input sector every effect is a positive sum of projectors onto decomposable wedges. Indeed refine all random choices and unobserved terminal modes to occupation strings. Back-propagate each final determinant through its branch. Inverse rotations preserve wedges. Projecting onto vacancy projects each orbital into the complementary space. Projecting onto occupancy contracts the wedge with the mode and wedges that mode back. The contraction is decomposable by choosing a basis with at most one factor overlapping the mode. Finally contract the input occupied ancillas and project out all ancillary modes. This also handles discarded modes by deferring their readout. Sums and probability mixtures preserve any linear witness inequality proved on determinants. Coherent projections onto unions of strings are not free in this model.

Use the four active modes c_S,b_S,c_D,b_D of [1060](../phase-1060-shared-one-grant/FINAL-MEMO.md) with both f spectators vacant. Write x=c_S ∧ c_D up to overall sign. For the outcome of JCP1061A with both c occupied, empty spectators and both signs positive, the incoming continuation effect is |w⟩⟨w|, since K fixes its vector. Write w as the matrix of coefficients of one S and one D orbital. In the indicated order it is

    w = (M / √(7/16) + i X)/2,
    M = ((7,−3√3),(3√3,3))/16,    X = ((0,1),(1,0)).

Indeed Kx=x−(3/4)v_S ∧ m_D and the sum of the two normalized tangent replacements is the sum of the S and D replacements by invariance under the real label rotation. Thus det M=3/16, the mixed determinant term cancels and |det w|=5/14. The squared norm is 3/4. A two-form confined to the cross block is decomposable only when this determinant vanishes, by wedging it with itself. Thus even another passive realization of the same record fails.

## PRO1062B · PROVED · Calibration using only Slater inputs

Choose orthonormal rails 1,2,3,4 by the two local singular-vector rotations of w with phases chosen so w=α|12⟩+β|34⟩, α,β≥0 and αβ=5/14. Here |ij⟩ denotes the normalized ordered wedge. Compress effects to this six-dimensional two-particle sector. Put Φ=(|12⟩+|34⟩)/√2 and W=I/2−|Φ⟩⟨Φ|. For any normalized determinant the overlap squared with Φ is at most 1/2: contraction of Φ by the first unit orbital has norm 1/√2, then apply Cauchy–Schwarz. Compression to four rails preserves decomposability by exterior projection. Consequently Tr W E≥0 for any passive effect E, whereas the target gives −αβ=−5/14.

For outcome probability p on a specified input, evaluate the witness as

    (p13+p14+p23+p24)/2 − (1/4) Σ_{s,t=0}³ cos((s+t)π/2) p(s,t),

where p(s,t) uses (1+i^s 3) ∧ (2+i^t 4) /2 in rail notation. Expansion isolates the real 12,34 coherence by fourth-root orthogonality. Eight coefficients vanish. The remaining twelve determinant probes have total absolute weight four. Hence at least one response differs from the target by at least 5/56. This is an apparatus calibration inequality with trusted probes and an identified record label. It neither certifies contextuality nor gives a risk gap for the thermal family. The bound concerns exact probabilities, without finite-sample confidence or preparation errors.

## PRO1062C · PROVED · Sufficient coherent interactions

Grant passive orbital rotations plus controllable density phases exp(iπ n_p n_q) on chosen rails and a dual-rail flag initialized with one electron. Price each density phase once. Assume ideal coherent storage and mode addressing. The construction implements the elementary tree on all inputs, preserving the timing of the second grant.

A two-rail hopping generator with arbitrary complex phase can be restricted to a prescribed occupation pattern on r other rails. Expand the pattern projector as the Walsh sum of products of occupation parities, with coefficients ±2^−r. Conjugating hopping by one density phase between a hopping endpoint and each rail in a subset multiplies it by that parity product. The resulting generators commute because the controls are disjoint from the endpoints and the same hopping is used throughout. Exponentiate by successive signed rotations with conjugations undone. This costs at most r·2^r density phases. The elimination below uses one complex hopping rotation per adjacent zero.

First rotate the accessible orbitals to test the three occupations v_S filled, its orthogonal companion empty and m_D filled. Use the controlled hopping to flip the flag exactly on this pattern. A fixed flip phase is immaterial on the halted branch. Read only the flag and undo the basis rotation. This costs at most 24 density phases and preserves coherence within continuation. Only then grant D on continuation.

All remaining operations factor over the spectator occupations f₊,f₋ because the score, K and active replacements are even on the four active modes. Order active factors first. Read the spectators in the original arm basis. The active vacuum requires two fair sign coins. In active charge one, the four orthonormal vectors (c_i ± i b_i)/√2 implement the two informative outcomes per label, with an independent fair sign for the absent label. In active charge two the three orthonormal vectors e₀,e₊,e₋ of JCP1061A are orthogonal to the rejected vector v_S ∧ m_D. Append that rejected vector with Walsh coefficient ε₊ε₋/2 to each sign vector. The four resulting vectors are orthonormal by sign orthogonality. Compression by K removes the appended component exactly. Complete this basis by two more vectors assigned to the complementary outcome. Higher active charges give only the complement. All sectors can therefore be measured after one charge-preserving basis change and occupation counting.

To synthesize the change, eliminate below-diagonal entries separately in dimensions four and six, requiring at most 6 and 15 two-level rotations. Leftover diagonal phases on output strings do not change counts. A complex hopping angle and phase can zero one complex component by matching the ratio of magnitudes and relative phase. Strings differing by one particle transfer are adjacent and the other two active rail occupations select that edge uniquely. The fermionic ordering sign is fixed by the pattern and absorbed into the phase. Nonadjacent two-charge strings are disjoint and connected by two edges. Swap along one edge, rotate along the other and undo the swap, compensating its known phase. Each adjacent rotation costs at most eight density phases with two controls. Total worst-case upper bound per attempted pair is 24+(6+3·15)·8=432. This is sufficient, not minimal. No estimate of attainable gate times, fidelity, or thermal decoherence follows.

The next question is whether a different passive record can preserve the same two scores at the same stopping probability. The forbidden effect alone cannot settle that.
