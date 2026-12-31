# CLOSED · Nine joint blank frequencies suffice

## Record check

Reopen both [1157](../phase-1157-fixed-aperture-calibration/FINAL-MEMO.md) routes. Preserve [1156](../phase-1156-passive-branch-calibration/FINAL-MEMO.md) trusted exchange, total checks and branch-stationary terminal readout. [Checks](checks/) and [screen](bibliography/).

## BCC1158A · PROVED · Randomized reduction

Use the [1153](../phase-1153-calibrated-disk-aperture/FINAL-MEMO.md) aperture TW/(2πℏ)=64K with L=M+3, M=D², K=L+D and p=1/4. Only the positive-band capture basis is needed. Allow any fixed residual state on the K dilation ports independent of the input and fresh each shot, even correlated between banks. Blank shots replace both active banks by vacuum without changing that state.

Apply independent uniform signed permutations in each active bank before collection and their inverses on collected modes before exchange. Discard the seed. In the dilation output √p f + √(1−p) v this rotates only the residual v after decoding. Independent signs cancel every off-diagonal occupation element since two different subsets differ at some port. Permutations then give a mixture indexed by joint residual counts k,l. Conditional on those counts each bank is independently uniform on its fixed-number sector. This is invariant under all local one-body unitaries since it is normalized identity there. No Gaussian assumption or independence of k,l is required. The controls must not change the residual distribution.

## BCC1158B · PROVED · Three blank weights per bank

For m ports and fixed residual count k let B_j=binom(k,j)(1−p)^j p^(k−j), zero for j>k. These are blank count probabilities by independent splitting of occupied modes conditional on the subset. For one incident electron in a basis port the probability of a singleton at that same port is

    c=(1−k/m)p^(k+1)+(k/m)p^(k−1).

Indeed if the residual also occupies that port both outputs there are filled by fermionic exclusion. Otherwise the signal must transmit. A specified wrong singleton for m≥2 requires that the correct port have empty residual, the wrong one filled, both the signal miss and that residual transmit, and all other residuals miss. Thus

    e=k(m−k)(1−p)² p^(k−1)/(m(m−1)).
    v=B_1/m,  e=(1−p)B_1/m−2p B_2/[m(m−1)],
    h=c−e=p B_0+2p B_1/m+2p B_2/[m(m−1)].

The vacuum singleton matrix is vI. The one-electron singleton map is hX+e Tr(X)I by unitary invariance and polarization. Write b=h+me. For m=1 take b=h=c=p B_0+(1+p)B_1 and e=0. These formulas refer to input operators, with no conditioning on successful detection.

## BCC1158C · PROVED · Correlated correction

Use subscripts L,D for the respective banks. Keep only traceless Weyl branches when D>1 and the sole branch otherwise. With α=a+Mq/3 as in 1157 put

    W=(a−Mq)h_L+3(1−M)[α e_L+(1−α)v_L],
    U=E[W b_D],    Z=E[h_L h_D].

Conditional on k,l the tensor singleton calculation of 1157B applies with h,e,v in place of its scalar-channel coefficients. Specifically the diagonal difference in each retained branch is W b_D/(12DM) while the lower entry is h_L h_D txλ/(12DM) because trace leakage vanishes there. Averaging gives the actual raw pilot matrix P=(U/Z)A where A is the actual signal slope divided by t. The ratio is taken after averaging.

Regard W,b,h as coefficient vectors on counts 0,1,2 by B. On a blank shot with joint counts i,j report W_i b_j and h_i h_j, extending vectors by zero above two. Their means are exactly U,Z by conditional independence. Thus only nine joint frequencies enter, counting all trials in the denominator. No truncation of the incident occupation distribution occurs. For example the equal mixture of (0,0),(1,1) versus (0,1),(1,0) has identical marginal blank laws but different Z for L,D≥3 since each h(1)=p²+2p(1−p)/m differs from p. Mixing both experiments with the same dominant vacuum retains the discrepancy.

## BCC1158D · PROVED · Uniform statistical cost

The coefficients of h,b are bounded by 2 directly from B (for m≥2 the B₂ coefficient of b is −2p/m). Those of W are bounded by 5 since L≥4, |a−Mq|≤1 and the e_L,v_L coefficients are bounded by 1/L. Thus both reports are bounded by 10. Assume U≥u₀>0 and Z>0. This holds with u₀=1/64 if residual nonvacuum probability is at most 1/1000. Indeed vacuum contributes (a−Mq)p²≥1/32 to conditional U and p² to conditional Z, and other conditional values of U are at least −10 with nonnegative Z. The 1153 aperture has residual probability ≤4K 4^(−8K)/3<1/1000 for K≥5. Ideal slope is retained fraction times Z/3 so a uniform positive floor is possible.

Allocate n=floor(N/9) shots to blanks and each of the eight 1156 scalar settings for N≥18. Clip empirical U to [u₀,10] and Z to [0,1]. Each has mean squared error ≤100/n. Use Â=Ẑ P̂/Û. Since ||P||_F≤4 and its raw estimate has expected squared error ≤16/n, the triangle inequality and squared sum bound give

    E||Â−A||² ≤ C/n,   C=3[(16+1600)/u₀²+1600/u₀⁴].

With actual σ_min(A)≥s>0 the 1156 disk fit thus has risk ≤8(8+t²C)/(nt²s²), capped at one by switching to zero, also for N<18. [1152](../phase-1152-continuous-coherence-budget/FINAL-MEMO.md) supplies the matching order since blanks and random seeds carry no unknown signal. This removes sea eigenbasis knowledge at fixed K and aperture. It does not certify useful precision at 100000 shots, source-background interactions, or a nonclassical witness. Randomization intentionally removes residual coherences.

## Next decision · OPEN

Can the measured nine frequencies certify a regime of useful gain against matched passive controls, or does the small source coherence forbid it even with perfect terminal measurements? Separate the physical shot ceiling from loose calibration constants.
