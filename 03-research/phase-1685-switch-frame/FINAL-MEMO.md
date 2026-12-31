# CLOSED · Separating coherent and switching costs
## Record check
[Coverage](bibliography/). Reopen [1684 C](../phase-1684-geometric-switching/FINAL-MEMO.md) with discarded monitoring probability δ anywhere in [0,1]. Keep its offset range 0≤u≤w≤π/4, stationary bit, continuous calibrated square and minimax resources. Assume δ known for scheduling. The off-angle control was selected during analysis. Priority OPEN.

## GS1685A · PROVED · Exact pathwise reduction
Write J for the real π/2 rotation on the bath, Z for the diagonal sign on either spin. Set g₀=0 and g_t=g_{t−1} XOR b_t. Work conditional on the entire exogenous band path, without supplying it to the controller. Immediately after gap t write the physical joint state as the transformed state conjugated by I⊗J raised to g_t. This is consistent by induction: the bath rotation A(u) commutes with J, the additional rotation is J raised to b_t, and J²=−I gives only global phase. Passing J through CZ produces J on the bath and Z on the memory because ZJ=−JZ. Discarded monitoring commutes as a superoperator with the frame conjugation since J reverses the sign of bath Z. Every local memory instrument including its separate outcome maps commutes with that bath frame.

Thus the transformed process uses the fixed coherent gap at u with an extra memory Z raised to g_t after each gap. Traces and all adaptive transcript probabilities agree for arbitrary initial bath states. This does not assume diagonal spin populations or observe a hidden spin path.

## GS1685B · PROVED · Hidden-clock echo
Use [1682 B](../phase-1682-spectral-monitor/FINAL-MEMO.md) including its independent X randomization every four gaps. Inside each group the added signs commute through the controlled gaps and pass X pulses up to global phase. Their total exponent is g₁ XOR g₂ XOR g₃ XOR g₄ in local indices, equal to b₂ XOR b₄, hence ξ₃ XOR ξ₄. These are fresh independent increments in each group, independent even of the initial frame and conditioned past. Averaging the exact memory-algebra action of 1682 B therefore yields the repeated multiplier
    η=(1−2p)² [1−δ(2−δ) sin²(2u)].
This holds on correlated inputs conditional on u, with no spin reset. At δ=1 it recovers 1684 B. The [checks](experiments/local.txt) enumerate all band and monitoring sign histories for three rational rotations.

## GS1685C · PROVED · Sharp adaptive order
Put h=p+δ sin²(2w). Since 1−η≤4h the unknown-visibility protocol of 1674 B applies at T=1/(4h) for small positive h, with the ordinary noiseless and individual-reading alternatives otherwise, charging four slots per active use. For necessity at u=w reveal the exogenous band sequence. Its law is independent of the signal. By A the known extra signs can be absorbed by allowed rotations, so [1682 C](../phase-1682-spectral-monitor/FINAL-MEMO.md) gives the δ sin²(2w) lower term. At u=0 the unmonitored endpoint of 1684 C gives the p term even with partial monitoring. If only normal offset densities are admitted, approximate each endpoint as in 1684 A. Taking the larger lower bound and the silent-line floor gives
    M=Θ(log n+n[p+δ sin²(2w)]).
This is uniform order for O(1/n) summed reconstruction risk, including shrinking bands. The two obstructions need not occur on the same offset. No exact leading constant or fixed-prior equality follows.

## GS1685D · NO-GO · The sign reduction is angle-specific
Replace the shift by α strictly between zero and π/2. Passing its rotation through CZ would require the two bath blocks A(α) and ZA(α)Z=A(−α) to be proportional to leave a common bath factor and a memory-only correction. Their determinant is one, so proportionality requires a sign, impossible with both sine and cosine nonzero. This excludes that factorization only. Next test nonorthogonal bands without an exact sign frame. Physical implementation, independent priority and all gates OPEN.
