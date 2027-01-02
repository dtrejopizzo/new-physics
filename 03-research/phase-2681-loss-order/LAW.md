# Loss placement separates local precision from binary testing
## Record check
[GS screen](bibliography/), [source disk](../phase-2678-complement-disk/LAW.md), [passive comparison](../phase-2679-rotation-calibration/LAW.md), [detector](../phase-2680-lossy-disk/LAW.md). Reopen LD2680A with uniform loss on both sides of the conversion. Priority open.

## LO2681A · CONDITIONAL · Interface
Use CD2678's positive bands, symmetric aperture, WT=2000 and four orthonormal columns L. Count the same two canonical rows built from γ(L_j) at angle zero. Vary the state by source rotation to measure other axes. Uniform independent vacuum attenuation of particle transmission u acts on all captured complex modes before conversion. Each converted output is then attenuated at transmission h. Set τ=uh>0. Thus τ≤h≤1. No access to loss ports. For B–E use a spectator quasifree with frequency-real covariance (the negative-frequency Fermi projector suffices), no flips, exact turns. F separately restores LD2680 noise. All comparisons are for the specified paired setting, with no assertion of global quadratic optimality.

## LO2681B · PROVED · Exact finite-window word law
Put R=F*L=sqrt(F*QF), κ=det R. In frequency coordinates windowing has real sinc kernel since the window is symmetric. Hence R and the columns of L are real in these coordinates. CD2678D gives 1≥κ≥(1−1/25000)². Use x=−v₁ so the ideal sign product has positive slope in x.

At the disk center all products of distinct real Majoranas from an orthonormal real list have zero expectation. To prove this, restrict to the finite real span of the signal and the projected spectator directions involved. Choose a real orthonormal basis adapted to the two spaces. Any distinct product in the signal basis changes the orbital bit string, with zero diagonal against the uniform two-particle law. For the spectator, distinct real Majoranas have zero two-point expectation since the covariance is real symmetric and the vectors orthogonal. Wick contraction gives zero for every nonempty distinct product there, including odd products by parity. The product state and alternation now give the claim: the product of orthonormal Majoranas equals its antisymmetrization, and expanding the latter in the adapted basis kills repeats. Vacuum loss ports satisfy the same property. Away from center the two-point data remain fixed. Only four signal factors contribute to the varying part, so the wedge coefficient for the ordered product is det(√u R)=u²κ.

Thus after conversion the marginals are 1/2 and parity mean is u²κx. After output thinning, writing m=h/2, a=τ²κ/4, the probabilities in order 00,10,01,11 are

    ((1−m)², m(1−m), m(1−m), m²) + ax (1,−1,−1,1).

By contrast passive rotations commute in law with uniform attenuation: mixing the independent empty ports by the same isometry leaves them empty. Composing both attenuations gives a vacuum dilation of transmission τ. Hence passive comparisons use τ alone.

## LO2681C · PROVED · Precision and full-word recovery
At x=0 the full Fisher information for x is

    I(h)=a²/[m²(1−m)²]=τ⁴κ²/[h²(2−h)²].

The score is a times (B₁−m)(B₂−m)/[m²(1−m)²] for observed bits B_i. The product divided by a has expectation x everywhere and center variance 1/I(h) by independence at center. Average independent copies for the corresponding finite-sample variance. This requires known m and κ. Two source axes with equal allocation produce average center Fisher matrix I(h) times the identity divided by two. The formula concerns local estimation, not a global risk equality.

Parity alone has mean (1−h)²+4ax and center information 16a²/[1−(1−h)⁴]. The ratio of full to parity information is [1+(1−h)²]/[1−(1−h)²]. At fixed τ the full information decreases strictly as h increases. Moving all loss from before to after conversion multiplies it by 1/[τ²(2−τ)²]. The rarer coincidences keep the same absolute slope.

## LO2681D · PROVED · No stochastic ordering
Total variation between any two x values is 2a times their absolute separation, independent of h. Yet for h₁<h₂ neither fixed-setting word experiment can simulate the other by state-independent postprocessing. Any stochastic map preserving this slope must preserve its positive and negative groups: the input positive mass of the derivative is 2a, exactly the target positive mass. Equality forces every positive column to stay in the positive group and every negative column to stay outside it. This preserves center even probability, which is [1+(1−h)²]/2 and differs. The same argument applies in reverse. In particular increased Fisher information does not imply superiority for all decisions.

## LO2681E · PROVED · Reversal against passive readout
At τ=1/4 with all loss upstream the paired center trace is at most τ⁴. A feasible passive aperture plane uses (L₁+iL₂)/√2 and (L₃+iL₄)/√2. Its projected wedge differs from the ideal RC2679B wedge by norm ≤2δ, δ=1/25000, by telescoping with ||R−I||≤δ. The absolute coincidence slope before attenuation is at least (1−4δ)/6 by the ideal unit X expectation and the contraction bounds. Its center coincidence is at most 1/6+2δ: the center floor decomposition RC2679B has weight at least (1−δ)² by the minimum singular value of R and the residual has total mass at most 2δ. Thinning gives a Fisher contribution from 11 alone of at least τ²[(1−4δ)/6]²/(1/6+2δ), exceeding τ⁴.

With all loss downstream the paired trace instead exceeds the full-line passive ceiling LD2680C at t=0, p=0, η=τ, by the rational check below. Thus placement reverses which side wins against the passive optimum for this receiver, even with the finite aperture. A different paired receiver could always elect to operate passively.

## LO2681F · PROVED · Transfer of finite-risk certificate
Restore arbitrary independent gauge-invariant spectator, jitter, fixed turn errors, flips and standards of LD2680. A uniform pre-conversion loss dilation replaces each Majorana by √u times itself plus √(1−u) times a vacuum Majorana. Terms with fewer than four original factors have no parameter dependence by constant one-body data and parity. The sign-product slope therefore scales by u², and the offset remains fixed over source turns. Output loss and flips multiply the slope by h²(1−2p)². LD2680B–D thus apply with η=τ, including their bounded-sign variance analysis. Passive data depend on τ alone by B. Consequently the 100000-trial joint minimax upper/lower ratio below 0.95 on τ∈[0.8,1], p∈[0,0.04] transfers without knowing the split. This is a uniform inequality, not equality of risks across placements. It excludes mode-dependent losses, occupied loss ports and changes in response with setting.

## LO2681G · NUMERICAL · Controls
[Code](checks/control.py) and [output](experiments/control.txt) verify the reversal, sign and information identities. The transfer uses the [earlier certificate](../phase-2680-lossy-disk/checks/control.py) replayed separately.
