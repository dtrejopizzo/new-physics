# CLOSED · Bounded interaction in a finite region

## Record check

[Coverage](bibliography/). CS1330 imposed a distributional interaction on an infinite line. Here both height and spatial extent are finite. Constants selected during analysis. DERIVED, priority OPEN.

## FB1331A · PROVED · Model and reflection target

Use CS1330A's ordered lanes and doublet h,k, projection P, Pauli X and orthogonal relative and common coordinates x,y. In this sector H₀=−Δ+m on H²(R²) with two internal components. Put a=.001, V=4000000 and

H∞=H₀+V 1_{|x|≤a} P,     H_R=H₀+V 1_{|x|≤a} 1_{|y|≤2R} P.

All are self-adjoint on the same domain by bounded Hermitian perturbation (the resolvent Neumann series works at imaginary parts greater than V), bounded below by m. Take other sectors free and the vacuum inactive. Thus the device acts only when both particles are in a bounded region. It conserves internal excitation and is time independent.

Take incoming F=f⊗g on h with f(u)=√(8/3) sin²(π(u−1)) on [1,2] and zero elsewhere, g(u)=f(−u). Both are normalized. In momenta K,p dual to y,x the support has |K|<1 and √2≤p≤2√2. Write S for p reflection. The ideal hard target is

G=(I−P)h F − Ph SF.

It has norm one. Since F and SF are orthogonal, its expectation of X⊗S is −2 Re〈(I−P)h,XPh〉=1/2 by CS1330B. Thus W=−X⊗S/16 has expectation −1/32.

## FB1331B · PROVED · Strip scattering and finite-time tails

Write Ω±(H)=lim exp(itH)exp(−itH₀) at t→±∞. For both barriers the limits exist on the whole doublet. Here are the details and the packet bounds. Use a multiplier χ(x) zero on |x|≤1 and one on |x|≥2, with interpolation 3u²−2u³ at u=|x|−1. Its first and weak second derivatives have bounds 2 and 6. Inserting χ between the exponentials gives a derivative controlled by the free wave and its x derivative on |x|≤2 via −χ''−2χ'∂_x. The interaction term is identically zero there where χ can be nonzero. For smooth compact momentum packets away from p=0 these local norms decay faster than any inverse power by repeated integration by parts in p, uniformly on compact K support, since |x−2tp| grows linearly. Hence the derivative is integrable and removing χ costs vanishing norm. Density and unitarity extend the limits as isometries. Shifting t shows intertwining of time translations.

For Fh and G, both local norms are each ≤750/t² for |t|≥3. Indeed at fixed K the free Fourier amplitude in p has support length below two per direction. On each piece F, ∂_p F, ∂²_p F are bounded by 3,20,200 by the chain rule. For pF the bounds are 9,63,640. The same bounds hold for G on its disjoint reflected pieces with orthogonal internal coefficients (the squared norms of the two coefficient vectors sum to one). The amplitudes and first derivatives vanish at endpoints. Twice integrating by parts with phase px−tp² and derivative modulus at least 2|t| gives an integral bounded after Fourier normalization by

(640+3·63+3·9)/(4t²) ≤250/t².

Here the length divided by √(2π) is below one and the ratio of the second phase derivative to the first is at most one. Integrating over |x|≤2 and K support of length √2 gives the stated estimate by Plancherel in y. Thus on either packet the norm error from replacing a wave operator by its finite-time approximant at |t|=T is at most b=7500/T+750/T².

In the P component of the strip problem fix p>0 on the incident band and let γ=√(V−p²). Inside the barrier the even and odd solutions are proportional to cosh(γx) and sinh(γx). Matching value and derivative at a gives logarithmic derivatives d_e=γ tanh(γa), d_o=γ coth(γa). On x≥a use exp(−ipx)+s exp(ipx), hence

s=e^(−2ipa)(ip+d)/(ip−d).

Both moduli are one. The left incident reflection and transmission are (s_e+s_o)/2 and (s_e−s_o)/2 by taking equal even and opposite odd amplitudes on the right. The hard values are −1 and zero. Since γ>1900 and tanh(1.9)>1/2, both d exceed 950 and |s+1|≤6a+6/950<.013.

For completeness these stationary solutions yield the incoming and outgoing limits on F: superpose the matched left incident waves at each K with amplitude F and the free time factor. The interior and exterior pieces have square-integrable second derivatives for each fixed time by bounded band, smooth coefficients and exterior Fourier restriction. Matching cancels boundary distributions. The resulting strong solution agrees asymptotically with the free incoming wave at negative times and the reflected and transmitted free waves at positive times. On the bounded interior integration by parts gives decay; on wrong exterior half-lines one integration gives a bound C/(|x|+|t|) for large |t| by the phase derivative and bounded amplitude variation. Its square integrates to zero in the limit. Thus Ω₋(H∞)Fh equals Ω₊(H∞) applied to that outgoing packet. The even/odd transformation is unitary on the direction amplitudes, so

‖Ω₋(H∞)Fh−Ω₊(H∞)G‖≤.013.

## FB1331C · PROVED · Transfer to the compact device

Use T=10⁶, R=10¹⁰, and start the strip evolution at −T in the exact free product exp(iTH₀)Fh. Denote it by ψ(t). Multiply by ζ(y)=χ(y/R) subtracted from one. On its support the two potentials agree almost everywhere. The residual in the compact Schrödinger equation has norm ≤6/R²+4/R since the strip preserves the K support and hence ‖∂_y ψ‖≤1. At both endpoints removing ζ costs at most (10+2T)/R. Indeed ‖yFh‖ in position representation is bounded by 10 from the first momentum derivatives and y evolves by free translation with velocity 2K throughout the strip (including the free initial offset). Thus Duhamel gives total finite propagation error

c=2(10+2T)/R + 2T(6/R²+4/R).

Inserting the strip wave comparisons at both ends gives finite-time outgoing distance from exp(−iTH₀)G at most c+2b+.013. Inserting the two compact wave approximants as well gives

‖Ω₋(H_R)Fh−Ω₊(H_R)G‖ ≤ c+4b+.013 < .045.

Consequently the scattering contraction Ω₊*Ω₋ sends Fh within .045 of G. No completeness assumption is required: assign zero score to the missing probability using the positive defect I−(Ω₊*Ω₋)* (Ω₊*Ω₋). The contraction intertwines free evolution, and W commutes with H₀. The pulled-back scattering score therefore preserves total free energy. Both finite and asymptotic visibility exceed 1/32−.045/8>1/40 by the operator norm of W. Only the asymptotic reading is asserted invariant.

The incoming free kinetic mean is at most 8. At −T the added compact potential expectation is at most V(750/T²)²<1. Thus the actual finite product costs less than m+9. For 0<E≤m+9, mix with vacuum using active probability E/(m+9) to obtain visibility above E/[40(m+9)]. At m=L+1 the active doublet is absent below cutoff L, retaining the linear order with compact support. The [check](checks/local.py) covers arithmetic only.

## FB1331D · NO-GO · Geometry without internal conversion

Replacing P by identity in the doublet keeps the outgoing packet on h for either spatial support. The expectation of X⊗S vanishes for every such packet. More generally a barrier commuting with both X and S preserves the finite-time expectation of their product. Compact spatial support alone cannot generate the signal.

## OPEN

The dimensionless width, height and time estimates are existence bounds. Optimize the scattering tradeoff for fixed feasible geometry or model finite detector switching explicitly. No claim about direct implementation by a scalar Coulomb potential.
