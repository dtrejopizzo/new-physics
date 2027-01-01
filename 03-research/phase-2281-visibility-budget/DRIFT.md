# A price for residual reference mismatch
## Record check
Post-design extension after [VB2281G](LAW.md). Unlike the common unknown band of [LC2277](../phase-2277-length-calibration/LAW.md), a matched reference here costs trials and the signal visibility need not be near unity.
## VB2281I · PROVED · Lipschitz damping with bounded mismatch
Replace reference F by w_ref satisfying |w_ref−w|≤ε pointwise, 1/2≤w_ref≤η, with 0≤ε≤1. Let δ₀ and H₀ be δ,H in D, and put
    δ₁=min(1,N^(−1/9) ε^(−5/9)),    δ*=min(δ₀,δ₁),
taking δ₁=1 at zero. For Lipschitz damping the minimax squared risk has order
    (N δ*⁴)^(−2/5) = max(H₀², N^(−2/9) ε^(8/9)).
For the upper bound repeat E with δ* and H*=(N δ*⁴)^(−1/5). The no-reference branch is unchanged. In the other branch δ₀>N^(−1/9), so M=Nδ₀⁶≥Nδ*⁶. Use floor(Nδ*⁶/2) pilots. The reference root error from the true visibility is O(H*/δ*+ε)=O(H*/δ*) because ε≤H*/δ*. All other inequalities of E are unchanged.
The exact-match lower bound still applies. If δ₁<δ₀, use the D alternatives with δ₁ and h≤H*/C. Take constant w_ref=3/4. The mismatch is ≤(3/4)·8h/(128δ₁)≤ε since H*/δ₁=ε. Reference KL vanishes, and medium KL has the same bound as in D. This lower bound also applies for every fixed positive t<1.
## VB2281J · PROVED · Joint condition at every positive exponent
For any fixed t>0 the rate N^(−2/5) is attainable exactly when M=Ω(N) and ε=O(N^(−1/5)). Necessity follows by dividing the lower bounds by the desired rate. Sufficiency follows from C because the additive error of the cell visibility mean is at most ε. These are worst-case conditions for this calibration interface. They do not establish a device tolerance in physical units.
