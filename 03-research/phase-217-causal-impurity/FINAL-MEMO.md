# CLOSED · A nonlinear impurity can carry quantum memory without evading the stream bound

## Record check

[216-1](../phase-216-scattered-stream/FINAL-MEMO.md) reopens for a bridge. We condition neither on a successful load nor on a bath trajectory. Use [085](../phase-085-capture-action/FINAL-MEMO.md) for the passive part and [215](../phase-215-smooth-stream/FINAL-MEMO.md) for a finite sequence of operations. [Literature](bibliography/). Priority OPEN.

## CIM1 · PROVED · Nonperturbative internal interactions

Take the adaptive one-port tree of SSC2, with a finite impurity among the retained register levels. During each cell permit an arbitrary even self-adjoint matrix V(t) on the local register with integrable operator norm, in angular frequency units, in addition to its passive coupling. Include every persistent level or other link in the cross-cut dimension d. The impurity may exchange particles during the interaction. No nonlinear incident field coupling or access to discarded radiation is assumed. The stream comparison of SSC1 persists with the same 4Γ coefficient and the cut dimension remains

    d exp(O(1 + log(1+Γ min(R,β)) + log(1/ε))).

Here R bounds duration on each side, β is thermal time (infinite for a sharp sea) and ε is record TV tolerance. There is no multiplier for integrated internal interaction strength.

**Construction and proof.** Split cells at the cut. In each cell write j_t for the passive embedding of the register algebra at t into the initial register and input up to t, extending trivially on future spectators. It exists by CACT1. Each register annihilator has a coefficient row continuous in the one-particle norm: the finite propagator is continuous, and its input kernel with indicator of the elapsed interval converges in L² by domination by ‖b‖. The CAR norm bound then gives norm continuity on generators and hence on the finite matrix algebra, uniformly over its unit ball by finite dimension.

Define W by W'=−i j_t(V(t)) W with initial identity. This is a norm integral equation in the unital CAR algebra. The time-ordered series converges by the exponential majorant in ∫‖V‖, uniqueness follows by iterating the same factorial bound for a difference, and the inverse evolution gives unitarity. Use W* j_end(E) W for the final observable. This definition also works in a filled sea without implementing a global vacuum change. Causality follows because every factor up to t uses only elapsed input and is even.

For a partition replace the embedding on each interval by its value at the right endpoint, keeping V(t) time ordered. The resulting W is a product of embedded internal unitaries. In physical order these are exactly passive subcells followed by local kicks: split the passive rows by propagator composition and pull each kick back through the preceding passive evolution, which fixes untouched future fields. This gives the stated product by induction, including spectators. The norm error for W is at most the modulus of continuity of j at the mesh times ∫‖V‖ by variation of constants. Thus the effect error is at most twice that quantity for contractions even with spectator systems, since W tensored with identity has unchanged norm. For a fixed finite tree sum the node errors, tending to zero uniformly over events. Kicks require no extra persistent state. The crossing register itself is charged once.

SSC1 applies before taking the limit to each such tree. Pass to the limit for both input laws. For the dimension statement choose a partition costing at most ε/2 and use SSC2 at ε/2. This proves existence at arbitrary precision without claiming convergence of the simulator circuits. Very strong interactions can make the required local implementation expensive.

## CIM2 · PROVED · A continuum occupation signal

Take a trial of length T across the cut at its midpoint. The detector dot c starts empty, with constant coupling √γ, γ>0. A stored dual rail carries one electron, with q the occupation of its second rail. Choose bare detuning −δ and repulsive interaction 2δ q n_c with 0<δT≤1/10. The dual rail does not tunnel. It can be entangled with an isolated early reference as below. It is unbiased in occupation. Conditional on q the detuning is ω=(2q−1)δ. Indeed the interaction-picture equation restricted to either sector is the local quadratic shift. The kick products above converge to the shifted passive rows: on each subcell the internal rotation of c is exp(−iω Δt), giving the exact homogeneous phase and a kernel phase error at most |ω| times the mesh for each incident time. Thus the terminal input coefficient at time t in [0,T] is

    f_ω(t)=√γ exp[−(γ/2+iω)(T−t)].

Fix the orientation 〈a†(s)a(t)〉=δ_D(t−s)/2 + i PV sign(t−s) k(|t−s|) for the incident sea, with k(u)=1/[2β sinh(πu/β)] or 1/(2πu) at zero temperature as in [214](../phase-214-adaptive-memory/FINAL-MEMO.md). Reversing Fourier orientation reverses the sign of the contrast. Directly integrating the conditional number gives

    p_ω=(1−exp(−γT))/2 − 2 ∫₀ᵀ k(u) sin(ωu)
                       exp(−γu/2) [1−exp(−γ(T−u))] du.

Indeed the product of the two coefficients at t=s+u gives phase exp(iωu). The remaining s integral is the displayed exponential weight. Pairing opposite triangles removes the principal value singularity. Therefore

    Cov(q,n_c)=(p_δ−p_{−δ})/4
              = − ∫₀ᵀ k(u) sin(δu) exp(−γu/2) [1−exp(−γ(T−u))] du < 0.

For every β>0 this has magnitude at least

    (T/4) k(T/2) sin(δT/4) exp(−γT/4) [1−exp(−γT/2)]

by restricting to [T/4,T/2]. It vanishes at zero interaction. Fixed dual-rail number kills coherences between either rail and c, and joint gauge invariance kills anomalous pairs. This is a connected deviation from Wick. It remains reproducible for these counts by a fair classical bit controlling the detuning. In particular the sign alone cannot witness quantum storage.

## CIM3 · PROVED · Coherence control on the same channel

Prepare a separate isolated reference dual rail and the impurity dual rail in (|00〉+|11〉)/√2 in the one-electron-per-pair logical encoding, independent of the dot and sea. This is an explicit extra entanglement resource. Analyze the reference early and the impurity late, forbidding all communication of the reference setting or outcome to the late apparatus. The early result belongs only to the record. The dot and impurity cross the cut with combined supported dimension four. Settings are independent of the preparation. Logical X,Z are rail mixing followed by occupation difference or occupation difference alone. The late settings (Z±X)/√2 are likewise passive rotations. Use all trials with ideal analyzers. These are alternative contexts to CIM2.

With the controlled shift removed, the CHSH expression with early Z,X and late plus,minus settings is √2 times the expectation of ZZ+XX, hence 2√2, regardless of common dot detuning. Keep the bare detuning and restore the interaction. On the logical space q=(I−Z)/2 so absorb the common +δ n_c into the free evolution, leaving −δ Z n_c. The control value is unchanged for this choice of common evolution. Duhamel bounds the interaction-picture unitary deviation by δT. The CHSH operator has norm at most 2√2 by the displayed decomposition. Thus the actual value is at least

    2√2 (1−2δT) ≥ 8√2/5 > 2.

The reference readout can be deferred in this calculation since its even algebra commutes with the dynamics. Deterministic local signs give ±2 by factoring the two late sums and differences, so convex mixtures with independent settings cannot attain this value. Dephasing the initial rails in the occupation basis preserves CIM2 and gives just such a mixture, since the reference is then classically correlated with a conserved bit and independent of the stream given that bit.

This test certifies survival of supplied entanglement under the specified isolation assumptions. It does not attribute its creation to the sea, exclude a setting-dependent communication model, certify a particular cut dimension from a single CHSH value, or constitute a hardware demonstration.

## Next dependency · OPEN

The bound still concerns a single cut and an a priori free incoming stream. Determine whether it controls actually recoverable continuous parameter information with calibrated nuisance noise. Cut dimension alone cannot bound information created locally after the cut.
