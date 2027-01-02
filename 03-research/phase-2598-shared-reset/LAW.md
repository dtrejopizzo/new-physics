# A single schedule for the phase quotient and the absolute direction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FR2597](../phase-2597-full-reset/LAW.md), [CP2596](../phase-2596-coherence-price/LAW.md), [BE2594](../phase-2594-bank-exchange/LAW.md). Reopen 2597-5 with two shifted slots. The quotient idea is already in DQ1. Here the order comparison includes full captured modes, charged controls and arbitrarily high harmonics.

## SR2598A · CONDITIONAL · Access
Keep FR2597A with the three angles before baseline averaging equal to

    (0, φ_i + x_i β₁, φ_i + x_i β₂).

One selector x_i in {0,1} per six-electron shot controls both unknown inputs together. In particular a standard still experiences drift. Both data banks can be routed to either pulse role by frequency-independent permutation, with equal transmission η, equal visibility a and matched packets. No unpriced reference, no coherent feedback before capture. The two density pulses are the same on each shot, but bank switching time is not modeled. There are M known blocks of length B, T=MB, exogenous arc width Δ<π/2 per block. Put W=η³a⁴ and H=min(1,(B−1)W). Loss is squared chord distance for the unit character exp(i(mβ₁+nβ₂)), integers m,n. Constants below can depend on Δ,a_*,g of FR2597A only.

## SR2598B · PROVED · Simultaneous upper bound
For every character the minimax risk has order

    min(1, m²/(TW) + (m+n)²/(TWH)),                         (1)

where a zero numerator contributes zero and a nonzero numerator over zero contributes infinity. One schedule supplies all upper bounds. Use coordinates d=β₁−β₂ and z=β₂. Spend a constant fraction of shots on each coordinate. If M≥2 take floor(M/2) whole blocks for d and the rest for z. If M=1 and B≥4 split within the block with floor(B/2) for d. The remaining block length minus one is at least (B−1)/3. For T≤3 bounded loss suffices for nonconstant characters since W≤1.

For d take x=1. Route slot 1 to the exchange control and slot 2 to the reference Z instead of slot 0. Ignore slot 0. Conditional on the common baseline, both selected slots acquire the same shift φ_i. Translating the uniform baseline removes it exactly, leaving the BE2594C score with angle d. For independent fair axes 0 and −π/2, twice the score times exp(−iα) has mean c exp(id) and second moment 4q with c,q as in matched PM2595B. Project the sample mean onto the unit circle. The squared risk is ≤16q/(number of d shots times c²), hence O(1/(TW)) since c²/q is comparable to W. No assessment of the hidden origin enters.

For z use slots 2 and 0 with the paid private schedule CP2596C, ignoring slot 1. Its partial trace is harmless because conditional on the baseline the unused input is independent and has trace one. The resulting squared risk is O(min(1,1/(TWH))) or bounded trivially if B=1. For either estimate choose any unit value at zero. Raise the two estimates to powers m and m+n and multiply. The telescoping bound for integer powers, conjugating for negative powers, proves the upper bound with constants independent of harmonic order.

## SR2598C · PROVED · Collective converse
First vary d at fixed z and fixed zero drift. Only slot 1 varies. The known-origin bound in FR2597B–C gives Fisher information ≤C TW for every captured-output strategy, including adaptive choices of both pulse roles. Second fix d and vary z. For the lower bound use independent uniform origins constant per block. Subtract φ_i+x_i z from every angle by shifting the independent uniform baseline in each shot. The three angles now read

    (−φ_i−x_i z, x_i d, 0).

Only slot 0 carries the unknown phase. The spectator angle x_i d is known conditional on the chosen type in this subproblem. The positive simulation in FR2597B applies for each type because its angular draw is independent of spectator angles given the shifted origin, and its preparation kernel may depend on the known type and d. Negating the origin and z preserves information. Thus even collective readout has mixed-experiment information ≤C TWH. This step uses a shared selector.

For each of the two paths let k be its nonzero integer frequency (m or m+n) and I the corresponding information upper bound. Compare parameters separated by min(1/|k|,1/√I), interpreting the latter as infinity at zero information. Integrated score bounds give total variation ≤1/2 as in FR2597C. The character separation is at least 2/π times |k| times the parameter separation because the resulting phase gap is at most one radian. Nearest-target testing gives squared risk at least a universal multiple of min(1,k²/I). Taking the larger lower bound proves (1). No unbiasedness or relative scaling of B,T,a,η or frequency is required.

At B=1 the uniform-origin kernel is identical along each common shift orbit for all strategies. The data-data score distinguishes any two distinct differences by its complex mean. Hence the exactly identifiable quotient under arbitrary per-shot origins is the circle of differences. For B≥2 the ordered-pair mean of CP2596C has strictly positive unknown radial factor and argument z, so the private schedule family separates both coordinates in law, even though small T need not estimate them well.

## SR2598D · NUMERICAL · Direction check
For W=1/64, B=2 and T=65536, the uncapped order expressions for (1,−1), (0,1), (1,1) are respectively 1/1024, 1/16 and 257/1024. These are scales without theorem constants, not error forecasts.

## SR2598E · NO-GO · A control that breaks the obstruction
If each shifted slot has its own standard selector, apply (1,0) and (0,1) on separate shots. The same data-data protocol reads β₁ and −β₂ directly because the standard in the other shifted slot shares the drift. Thus both absolute coordinates have risk O(1/(TW)) even for B=1. Conversely varying just one coordinate at fixed drift still costs Ω(min(1,1/(TW))) by the single-slot simulation. No extra electrons or bath pulses are needed in this ideal model, but independent switching of the unknown inputs is an additional source capability. An unshifted standard in slot 0 alone cannot play this role.

## SR2598F · NUMERICAL · Replay
[Control](checks/control.py) checks the change of origin, both selector designs, finite phase averaging and risk scales. Priority and switching feasibility remain open.
