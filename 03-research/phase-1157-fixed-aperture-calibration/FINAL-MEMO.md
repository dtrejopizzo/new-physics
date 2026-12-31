# CLOSED · Fixed aperture and a measured sea floor

## Record check

Reopen [1156-1](../phase-1156-passive-branch-calibration/FINAL-MEMO.md). Adapt the pairing idea of [1107](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) to the sea itself. [Checks](checks/) and [screen](bibliography/).

## FAC1157A · PROVED · Scalar compression

Keep 1156 notation, L=M+3 Alice ports, D Bob ports, K=L+D. In [1108B](../phase-1108-shared-collector-separation/FINAL-MEMO.md) use a span of size 2K, k=16K and C=192K. Thus the band [128K,256K] in ET/(2πℏ) units gives TW/(2πℏ)=128K independent of shots and t. Throughout the span positive-band mass is at least 1/2 and negative mass at most 4^(−16K). Pair ordered sea compression eigenvectors i and K+i. Within each pair choose squared weights interpolating to the Kth eigenvalue g (any weights for equal endpoints). Disjoint supports give scalar compression gI on the resulting K-plane. Diagonalize the positive-band compression there and use the 1108B band fillers for capture p=1/4. This preserves scalar sea compression.

Assume exact shaping and independent runs. Allow the actual collected blank occupation g to be unknown in [0,1/(100K)], with independent gauge-invariant quasifree residuals of common occupancy g/(1−p). The construction lies inside this range. Knowing the shaping basis is a separate resource from estimating g.

## FAC1157B · PROVED · Exact branch correction

For m ports the unnormalized one-count output on one-electron input X is

    l_m X + e_m Tr(X) I,   l_m=p(1−g)^(m−2),   e_m=g(1−p−g)(1−g)^(m−2).

Vacuum gives v_m I with v_m=g(1−g)^(m−1). Indeed for a basis input the occupied port clicks with probability p+g and others independently with g by the product attenuation dilation. Subtracting the probability of a specified wrong singleton from the correct singleton gives l_m. Scalar residuals and equal capture allow simultaneous basis rotation, then polarization gives the map on all matrices. The two banks tensor on fixed local number sectors since all local matrix units there are even. Tracing unused inputs leaves Alice vacuum or one electron.

For D>1 score zero on the identity Weyl branch. All remaining U_j have trace zero (nontrivial shift or root sum), hence Bob's trace term vanishes on the derivative. For D=1 keep the only branch. Set

    B=l_D+D e_D,  J=l_D for D>1 and J=B otherwise,
    α=a+Mq/3,  η=α e_L+(1−α)v_L,
    W=(a−Mq)l_L + 3(1−M)η,   R=B W/(l_L J).

Here α is the active Alice probability. Each head and selected tail diagonal on Bob is scalar, with respective Alice masses a/3 and q/3. All unused Alice mass leaves Bob tracial. Thus after the singleton maps these masses become l_L a/3+η and l_L q/3+η before Bob's common factor B. The exchange multiplies the respective diagonals by 1/(4M) and 1/4 per sign. Tracing Bob against one eigenvector costs 1/D. The cross block is traceless on Alice and acquires l_L J. Consequently in the [1156A](../phase-1156-passive-branch-calibration/FINAL-MEMO.md) branch the diagonal difference is BW/(12DM) and the lower entry is l_L J txλ/(12DM). Other head coherences are absent by the diagonal input and branch selection.

Use identical terminal measurements on each branch across settings of the pilot versus signal protocol, allowing arbitrary stationary errors as in 1156. Sign randomization of w yields the actual offset b. The signed pilot with score multiplier 2σ (no division) has aggregate mean matrix P=RA for actual signal mean b+tAx. This identity requires trusted total-count checks. Ideal settings give A=(fraction retained) l_L J I/3 with fraction at least 3/4, so a fixed slope floor is possible.

## FAC1157C · PROVED · Uniform nuisance budget

Write u=Kg. Then R is the product of

    1 + 1_{D>1} Dg(1−p−g)/p,
    a−Mq − 3(M−1)g(1−g−αp)/p.

On 0≤u≤1/100 the first lies in [1,1.04] with derivative magnitude ≤4, the second in [0.38,0.75] with derivative magnitude ≤12. Thus R≥0.38 and |dR/du|≤16. Independent Alice empty checks before exchange have probability

    f=(1−g)^L−αp(1−g)^(L−1).

This follows by mixing vacuum and active inputs. Its decreasing slope magnitude in u is (1−g)^(L−2)[L(1−g)−αp(L−1)]/K ≥ 1/3 by L≥K/2 and Bernoulli's inequality. Invert after clipping the empirical frequency to the allowed interval. With n trials the resulting R estimate has mean square error ≤48²/(4n).

Use n=floor(N/9) trials for each of this check and the eight scalar means of 1156, including four raw pilot entries. For N≥18 the raw matrix error has expected squared Frobenius norm ≤16/n. Since ||P||_F≤4 and both divisors exceed 1/3, dividing by estimated R gives E||Â−A||²_F ≤ (288+2·36²·576)/n. The signal minus offset noise has expected squared norm ≤8/n. Fit on the disk as in 1156B. With fixed actual slope floor s the risk is at most

    8[8+t²(288+2·36²·576)]/(nt²s²).

Switch to zero if this exceeds one or N<18. The full-source [1152](../phase-1152-continuous-coherence-budget/FINAL-MEMO.md) converse still applies. Thus fixed aperture at each K suffices for the capped inverse-square order with uniform constants. This does not guarantee useful precision at 100000 shots.

## Next decision · OPEN

Can scalar compression be replaced by random upstream and downstream mode permutations with no knowledge of the sea eigenbasis? Test whether correlated residual configurations introduce extra nuisance moments. Exact shaping, phase control, memory, bandwidth and priority remain unresolved experimentally.
