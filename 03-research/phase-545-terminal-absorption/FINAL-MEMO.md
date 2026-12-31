# CLOSED · A local click law and its dispersion obstruction

## Record check

[544-1](../phase-544-finite-graph-flight/FINAL-MEMO.md) reopens for a terminal instrument. [Prior leads](bibliography/). Absorbing boundary detection is treated as known. Priority OPEN. Location, impedance and tail estimates are post-design. This model specifies an ideal dissipative boundary, not its materials implementation.

## TAB1 · PROVED · Boundary measurement on the graph

Keep the fixed feed-forward unitary cascade of FGF1. Place a terminal at coordinate H=4T on every output lead, T=10¹⁴, using the common coordinate convention of FGF1. Until +T use the full FGF evolution. At +T project onto the graph up to the terminals, giving a miss to the removed part, and impose outward derivative ψ′=iκψ at the terminals, κ=32. This is a prescribed local boundary quench with a no-record exterior branch. Disconnect the completed upstream gauge drives in the ideal scattering comparison; the finite-time state error covers the switch output. All channels including dumps may be terminated, with dump clicks discarded.

The edge operator is −∂²/(2M), M=32, on edgewise H² with the GDL2 vertex conditions. The Schrödinger generator −iH_graph is dissipative by integration by parts, with norm-squared derivative −Σ κ|ψ(H)|²/M. For completeness its adjoint has reversed generator sign and conjugate terminal condition, by testing interior functions and arbitrary endpoint data; it is dissipative too. The domain is dense by interior test functions and closed in graph norm by the edge H² estimate (on each interval or half-line the first derivative is bounded in L² by a constant times the sum of function and second derivative norms). For λ>0 the range of λ minus the generator is closed by the dissipative lower bound λ and dense by the adjoint bound. Hence the maximal dissipative generator theorem gives a contraction semigroup. The output map ψ↦√(κ/M)ψ(H,t) is contractive into time and terminal labels by integration, extending from domain data by density. Counting its squared modulus and assigning the residual to no click defines a POVM. Norm loss alone would not select a physical detector model; this flux readout is an assumption.

For a unit incident plane amplitude at the endpoint the reflected amplitude r and normalized click multiplier A are

    r(k)=(k−κ)/(k+κ),     A(k)=√(κ/k)(1+r)=2√(κk)/(κ+k).

Indeed ik(1−r)=iκ(1+r) and dE/dk=k/M. Let f(u) be the incident energy vector, k=√(64(16+u)), and S(k) the stationary cascade including all ports. The reference scattering solution has terminal amplitude in normalized click units

    ∫ A(k) exp(ikH) S(k) f(u) exp(−i(16+u)t) du/(2π).

It is the sum in the graph of the forward solution and its reflected wave propagated back through the reverse cascade. There is no second reflection at a matched vertex. Forward and reverse matching hold by GDL2, and the terminal equation holds separately at every k. The compact spectral packet gives domain data at each time by smoothness in the edge variable and finite graph size. There is no requirement that this reference solution be normalized at +T.

## TAB2 · PROVED · Finite switch-on, independent of path count

Compare the truncated forward state at +T with the scattering solution above. The latter additionally has the returning packet. On the output extensions this is the wave obtained by reflecting the full forward field with multiplier r about H. Its norm on the extensions and all earlier edges is bounded by the full forward field with multiplier r restricted to x≥H. To see this, use the reversed spatial splitting of FGF1 starting at each terminal. The first H−1 units fill the extensions, then reverse mixers and intervals split the remainder isometrically into the graph and open input leads. The supplied coordinate on that half-line is the full forward field at H plus the distance from the terminal. Outgoing leads have a common κ, so the multiplier commutes with S. Since all forward lengths are nonnegative, the tail of S applied to a field on x≥H depends only on the input tail there and has no larger norm by full-line unitarity.

At time T and x=H+y, y≥0, the energy phase derivative k′x−T is ≥2T+y/2 and x≤4(2T+y/2). FCB2 applies also with incident envelope multiplied by r: on |u|≤4 one has 27<k<36, |r|<0.085, |∂u r|<1/40, |∂u²r|<1/100, so the product rule does not increase the sum of the three envelope derivative norms used there. Consequently both the removed forward tail and the extra returning packet have norms below b=4·10⁻⁸ per ideal incident rail. By contraction the future click amplitude differs from the displayed integral restricted to t≥T by at most b in L² for the truncated ideal forward state. Charging the removed tail separately gives the conservative 2b allowance. The actual switched preparation inherits the upstream trace-distance terms of FGF2 and FCB3 by channel contraction. This comparison does not assume that the *early-time* portion of the displayed integral was recorded.

## TAB3 · NO-GO · Bare terminal substitution

The [check](checks/terminal.py) bounds reflectance by 25/3481 throughout the full band and below 10⁻⁶ on signal cells |u|≤1/16. There 1−A=r²/(1+A)<5·10⁻⁷. The reference spans a wider band. Even ignoring the finite start time, a scalar-efficiency time measurement would require the integrated click effect to be constant on every incident subband. Plancherel gives instead A²=1−r², nonconstant on any open interval. On the full line a normalized temporal output cannot be recovered by a universal scalar loss correction. Nor can one strip exp(ikH) with a clock offset, since its phase derivative Hk′ varies across every cell. These two obstructions are separate. The [receipt](experiments/terminal.txt) certifies the bounds, not an end-to-end phase score.

## OPEN · Next dependency

The ideal endpoint now measures a definite distorted observable with a finite start. To transfer the old confidence guarantee, compensate the common flight phase by a passive positive-length network or modify the encoding, and account for reference filtering and unrecorded early arrivals. Preserve the finite-time input estimate when changing the network. No claim of a local microscopic detector, or of the old success probability for this bare terminal, is made.
