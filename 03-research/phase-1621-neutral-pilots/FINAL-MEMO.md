# CLOSED · The extension of a phase generator controls identifiability
## Record check
[Screen](bibliography/). Reopen [1620 A–C](../phase-1620-thermal-pooling/FINAL-MEMO.md) with unequal losses. The Slater implementation and numerical loss example were added during analysis. Priority OPEN.

## NP1621A · PROVED · Classification
Consider the [1602 A](../phase-1602-pooled-loading/FINAL-MEMO.md) two disks on (12,34) and (14,23), target X=zz*. In each slot allow an unmodified signal up to known rail phases or a fresh known two-electron pilot invariant under the unknown phase for every angle. The pilot density conditional on any retained preparation label must be invariant. Choices may depend on earlier classical records. No extra input correlated with a preparation, no source permutation or mixing before loss, no environment monitor. Allow arbitrary joint measurements of returned modes. Keep the passive disjoint rows of 1620 with real source amplitudes √t_ij after known phase alignment. Powers can vary separately by rail j and slot i in a fixed nondegenerate positive interval [τ,T] within (0,1], chosen before the private settings. The bath class includes vacuum. The unknown incident transformation is exp(iφ Σ g_j n_j) with real g and real lifted angle. On fixed two-particle words a common shift of g has no effect.

Both signal entries acquire exp(iφ) precisely when g₁+g₂−g₃−g₄=g₁+g₄−g₂−g₃=1. Thus after a shift
    g=(v+1,0,v,0).
The six word charges are v+1 on 12,14, v on 34,23, and 2v+1,0 on 13,24 respectively. Invariance allows exactly the matrix entries within equal-charge classes, by taking each matrix element for all real angles.

For this entire family the 1620 rate upper bound extends to unequal losses if v=−1/2. For every other v uniform consistency fails even at zero drift under the specified invariant-pilot restriction. Hence for zero or vanishing curvature the criterion is exactly
    g₁+g₃=g₂+g₄.
This is a statement about the preparation algebra. The generator must be specified by the apparatus. The signal family alone cannot identify its extension.

## NP1621B · PROVED · Paid calibration without a phase standard
For v=−1/2 use the complementary pair 13,24. Its two words both have zero charge. A pilot (|13⟩+σ|24⟩)/√2 with private fair sign σ is invariant. For a preparation using only randomized Slater states, instead occupy
    (|1⟩+|2⟩)/√2 and (|3⟩+σ|4⟩)/√2
and average over an independent discarded common generator angle uniform on 0,π,2π,3π. The wedge has coefficients (1,σ,1,σ)/2 in order 13,14,23,24. All nonzero charge differences in this support are ±1/2 or ±1, so only diagonals and the 13,24 coherence σ/4 survive. Only the sign is retained. This requires coherent routing between the two sides and disposal of the twirl label. A restriction to one electron per side would exclude both pilots.

With probability one half use the tagged signal W of 1620, otherwise this mixed pilot. On the pilot measure the Hermitian sum of the two oriented matrix units on 13,24, scoring zero outside that subspace. Multiply the outcome by 4σ and set it to zero on signal slots. Calling this R, the local first moment operators are
    W_i ↦ λ_i exp(iφ_i) z I,    R_i ↦ λ_i I,    λ_i=√(t_i1 t_i2 t_i3 t_i4).
Indeed averaging against σ deletes the diagonal input. The two surviving source matrix elements require all four factors of the corresponding output monomial, leaving no bath operator. Their sum supplies 1/2 before the setting probability 1/2. Signal tagging works verbatim because each signal complement also uses all four rails once. No phase of the unknown drift is estimated.

Thus τ²≤λ_i≤1 and both readings are bounded. The singleton identity, clipped ratio, overlap counts and adaptation of 1620 A–C apply without any additional cost in slots, even on correlated baths. Its matching source lower bounds apply too, since these invariant pilots can be prepared independently of the path in a simulation from rotated signals. This prices shots but does not certify routing bandwidth or a finite gain.

## NP1621C · NO-GO · Equal complete experiments
If v differs from −1/2,0,−1, the four charge classes in A are distinct, so all invariant pilots commute with n₁. At v=0 the generator is n₁ itself. At v=−1 it is −n₃. Thus some rail j in {1,3} has no occupation coherence in any allowed pilot. This argument also covers v=−1/2 when pilots are confined to the four signal words, using j=1.

Take vacuum loss on all rails and zero drift. On rail j choose two distinct allowed positive amplitudes l,h and let m=√((l²+h²)/2), r=(l+h)/(2m)<1. Compare
* z=(1,1), independent fair choices l,h per slot on rail j,
* z'=(r,r), fixed amplitude m on that rail.

All other amplitudes are identical. To see equality of the whole returned density, order rail j first in the Fock basis. On the two diagonal occupation blocks the vacuum attenuation channel depends affinely on amplitude squared: the occupied block survives with that probability and the lost part transfers to the empty block. On the off-diagonal blocks it multiplies by the amplitude. These rules follow by sending the occupied basis vector to amplitude times survival plus the complementary amplitude times a particle in an orthogonal loss port and tracing that port. Any fermionic reordering signs are fixed independently of amplitude. Other passive losses can be composed afterwards. The mixture therefore agrees with the fixed channel preceded by scaling off-diagonal blocks by r. This fixes every pilot and maps each signal to the second signal because both complements flip j. Known diagonal tags commute with this scaling.

Independence of the loss draws gives equality at each fresh preparation conditional on the chosen action, including with prior output memory. Induction gives identical final states for adaptive choices and hence identical record laws. Averaging over exogenous loss paths lower bounds deterministic worst risk. The squared distance of the targets is 4(1−r²)², so the midpoint identity gives a worst risk floor (1−r²)² for every N. With l=1/25, h=7/25, m=5/25 this is 81/625 whenever the interval contains both endpoint powers. This floor uses no phase jitter. It depends on arbitrary slot variation, and does not rule out estimation under stationary loss or with additional calibration resources.

## NP1621D · NUMERICAL
[Checks](experiments/local.txt) cover all six complementary orientations at unequal rational amplitudes, 25 charge patterns and the exact vacuum mixture. Next test how much temporal regularity of loss restores calibration for the single-arm generator n₁ of the original setting. All gates OPEN.
