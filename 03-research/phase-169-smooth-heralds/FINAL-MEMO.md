# CLOSED · A smooth chiral capture model for the retry experiment

## Record check

[Retry risk](../phase-168-bracketed-retries/FINAL-MEMO.md), [causal capture](../phase-127-causal-loading/FINAL-MEMO.md), [positive-band construction](../phase-132-unflagged-disk/FINAL-MEMO.md), [sources](bibliography/), [check](checks/). Route 168-1 reopens because vacuum thinning is no longer assumed for the incident continuum. Priority OPEN.

## SGH1 · PROVED · Leakage bound

Use independent sharp-sea chiral input lines, one per rail per preparation, with Fourier angular frequency relative to the edge. In units x=Ωt for a chosen positive angular carrier Ω, let L=300 and

    f(x)=sqrt(c/L) sin⁸(πx/L) on (0,L), zero outside,
    c=2¹⁶/binomial(16,8),     g(x)=exp(ix) f(x).

The constant follows by expanding the even power and integrating over one period. The first seven derivatives and the function vanish at each endpoint, so the zero extension lies in H⁸ with eighth weak derivative given by the interior derivative. On the interval f is a trigonometric polynomial with frequencies at most 8π/L in modulus in the orthogonal period-L basis. Thus ||f⁽⁸⁾||²≤(8π/L)¹⁶. By Plancherel the negative-frequency mass ε of g is bounded by that moment because the shifted tail has distance at least one. The check uses π<4.

Choose the incident orbital as the normalized positive-frequency projection of g. On each four-line input prepare the CD1 signal or the HSM1 Slater pilot with this same envelope. The orthogonal exterior is the sea. The collected g mode is the sum of the orbital with coefficient √(1−ε) and a normalized occupied sea component with coefficient √ε. The common phases and pilot rotations act on the incident rail labels. Independent filled exterior components are invariant under identical passive rail rotations.

## SGH2 · CONDITIONAL · Transfer to the finite experiment

Use CAL1 in the rotating frame with real f and residual level probability δ=1/200. Initialize the level empty, explicitly charging this preparation as an extra apparatus resource. The same integration gives the final mode coefficients √((1−δ)(1−ε)), √((1−δ)ε), √δ on the incident orbital, occupied component and empty level. The coupling β vanishes at both edges. In normalized units β²≤6/(Lδ)=4 and |β′|≤(32/L)·2+4<5 by differentiating the sine envelope and the survival factor. In physical time the aperture is 300/Ω, the peak Markov rate is at most 4Ω and the coupling derivative is bounded by 5Ω^(3/2). This prices a smooth control, not a compact spectral cutoff.

The reduced channel equals uniform attenuation with λ=(1−δ)(1−ε)>0.99 and a single independent noise mode of occupation (1−δ)ε/(1−λ)≤ε/δ. Indeed combine the two nonsignal components by an orthonormal rotation and trace the unused row. The noise mode is even and independent of the input. Replacing it by vacuum changes trace distance by at most ε/δ including arbitrary incident entanglement, by contractivity. Telescope over at most 400000 mode uses, padding stopped runs with ignored inputs. Equivalently couple each thermal occupation to vacuum and take a union bound on the first difference, valid with adaptive retries. The squared disk loss is at most four, so the full risk surcharge is at most 4·400000 ε/δ.

The initial L=200 bound with π<4 gave an upper allowance above 0.000059, failing the chosen one-millionth test. This was a bound failure, not proof of physical failure. At L=300 the allowance is below 90 billionths. Thus the 155-change row of BRR2 has risk below 0.000859, including false heralds, below the classical 0.00087 floor. The classical receiver can be granted the ideal twirled states before local attenuation, so the lower bound does not require exact vacuum loss in the physical instance.

## Scope

The preparation budget counts 100000 source packets with up to 400000 initialized capture levels. It omits loading time, controller work and switching among fresh reservoirs. The positive-frequency orbital has temporal tails. This construction does not establish on-demand pulse preparation or independence of repeated apertures on one stationary lead. Next test those correlations before inferring a single-device repetition rate.
