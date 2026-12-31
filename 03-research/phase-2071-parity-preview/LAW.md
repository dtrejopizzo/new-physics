# An imperfect parity preview at a hard access cap
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PF1696A](../phase-1696-parity-feedback/FINAL-MEMO.md), [AR2068B–E](../phase-2068-angle-risk/LAW.md), [AA2070A–F](../phase-2070-adaptive-access/LAW.md). Reopen 2070-6 with differential coupling, charge loss and tag errors. The tolerance box was selected after grid trials. No independent priority or device validation.

## PV2071A · CONDITIONAL · Access advantage
Assume the stored modes and continuous input family of AR2068A, the pointer and noise model B–C and a fresh independent preparation each shot. Across the same 100000 preparations the worst phase MSE is below .024226 rad² with 22000 full requests. AA2070A requires at least 23263 for .0244 with adaptive remote-only triggering. Here one additional probe electron and one tag reading per preparation are charged separately. The comparison concerns the scarce phase-sensitive input service. No reduction in total detector events follows.

## PV2071B · PROVED · Instrument and duration
On the two stored endpoint modes with occupations n₁,n₂ prepare one dual-rail pointer in +X and measure X after
    H(t)/ℏ = Z_D Σ_j n_j Ω_j(t)/2,
    Ω_j(t)=2(π+δ_j) sin²(πt/τ)/τ, 0≤t≤τ.
Assume the interaction picture cancels free relative phases. This bounded number-conserving interaction uses a signed differential shift. A single positive rail contact would also generate a common system term which requires compensation if the two shifts differ. Since the terms commute, the even and odd amplitudes at occupation n are cos(A/2), −i sin(A/2), A=Σ_j n_j(π+δ_j). This follows by projecting the two Z phases onto X. Only parity is needed.
For |δ_j|≤.04 the controls and first derivatives vanish at the ends. Peak angular rate and slew are bounded by 2(π+.04)/τ and 2π(π+.04)/τ². Thus for caps Ω and S it suffices to take τ at least the larger of 2(π+.04)/Ω and √(2π(π+.04)/S). This prices slew, without imposing strict Fourier support.

## PV2071C · PROVED · Surviving contrast
Flip the reported bit independently with probability f≤.0005. After tagging allow real phase damping with off-diagonal multiplier d≥.9992 up to one, and identical independent vacuum loss with survival e≥.9998 up to one. All rates may be unknown and sign-specific. They are fixed within a setting. These channels act after the pulse. Loss during the contact need not commute with it.
On reported odd, use the phase-sensitive singles axis of AR2068D with R=0. On other shots count only the final total. Summing unnormalized reported-odd off-diagonals gives net contrast
    w=e d [(1−f) cos(δ₁/2)cos(δ₂/2)+f sin(δ₁/2)sin(δ₂/2)].
A surviving double has no contrast and loss of one from a double produces an equal mixture. Thus .998≤w≤1 by cosine and sine bounds and H. For an explicit duration constraint assume a post-pulse delay L with exponential survival and phase damping at rates γ and γφ. Then γL≤.0002 and γφ L≤.0008 suffice by exp(−x)≥1−x. The pulse requires separate protection during τ. The protocol occupies the memory for at least τ+L, in addition to loading and counting.

## PV2071D · PROVED · Statistic without calibration oracle
Use y=σθ, b,s,B,u as in AR2068B and let c indicate the remote click. Put N=2b+s, A=b(b+s), T=N−2A and L₁=b+u. Write n for final total and i for signed port on reported-odd final singles, zero otherwise. Use U=i+l(c−n/2) with l=.65. Average σU/k with k=.0111 and clip as before. The mean is
    μ=(w+l/2)B+l(1−e)N/2.
Indeed E i=wB, E ci=wbB by the joint remote blocks, E n=eN and L₁=N/2+B/2. Also E ni=E i. The pre-loss click-weighted number is 2b L₁+sb by AR2068B. Thinning gives E n²=eN+2e²A. Bounding E i² by the probability of final singles yields
    E U² ≤ T+.0004A+l²[L₁−.9998(2b L₁+sb)+(N+2A)/4]+2l(w)(b−.5)B.
Even when no full request is made, final total readout is required.

## PV2071E · PROVED · Uniform risk
As in AR2068E use squared signed bias (μ/k−y)² plus the preceding second moment bound divided by 100000 k². Maximize bias separately at corners of the w,1−e rectangle by convexity and the last moment term at w endpoints. Each resulting branch is convex in G because moments and mean are affine. H covers b in 16 slabs and both gain endpoints at step .005 in y.
For each fixed branch the bias magnitude is below 2, its first and second derivatives below 3 and 2 by |B|,|B'|,|B''|≤.009525, N≤.216 and |N'|,|N''|≤.035. The scaled moment bound has second derivative below one by substitution using |L₁''|≤.023, |A''|≤.002 and 100000 k²>12. Thus 40 bounds each branch's absolute risk curvature. Apply the linear interpolation remainder to each branch before taking maxima. The grid ceiling .024100 plus 40·.005²/8 gives .024225 before capping.

## PV2071F · PROVED · Overflow and cost
Vacuum never generates a true odd tag, and a double has odd probability at most .04² by B. Hence report probability ≤T+.04²+.0005<.201 using AA2070F. Couple to unrestricted requests until exceeding 22000, then stop and return zero. AA2070F bounds excess risk by 2.56 exp(−2·1900²/100000)<10⁻²⁰. Each full request is charged even on a false positive. In units of one full request let the extra probe, compensation, time and tag cost at most c per preparation beyond common expenses. A sufficient condition for strict worst-budget savings against the remote class is 22000+100000c<23263, or c<.01263. This is a sufficient price test only. A tag as expensive as a full request loses this comparison.

## PV2071G · NO-GO · Which-mode leakage
If instead an uncontrolled environment perfectly records the occupied endpoint before the tag, tracing it deletes the singles off-diagonal. Every later effect then pulls back to a diagonal effect in the endpoint basis, invariant under each local transpose even with classical feedback. PP2069A via [prior path](../phase-2069-prior-path/LAW.md) gives risk above .031536. Accuracy of charge classification alone cannot certify the advantage.

## PV2071H · NUMERICAL · Replay
[Code](checks/control.py), [output](experiments/control.txt). Use PP2069H interval arithmetic and trigonometric bounds. Initial exploratory boxes (loss, minimum contrast) (.002,.994) and (.0004,.997) gave grid ceilings .025957650 and .024325981, insufficient with the chosen interpolation allowance. These do not imply impossibility. The retained box passes. Controls, rate assumptions and prices are design requirements. No physical calibration data were used.
