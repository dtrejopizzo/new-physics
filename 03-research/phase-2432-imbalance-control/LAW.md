# Site compensation and the cost of uniform protection
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [DX2431F](../phase-2431-dark-exchange/LAW.md) with one-body compensation and a continuous energy gap. All rates below are angular frequencies unless stated otherwise.

## IC2432A · CONDITIONAL · Resources
Keep DX2431A–E's cap, shell ordering, matched pilots, independent trials, exact phases and charge-resolved readout. Set onsite rates u_L=u+ε, u_R=u−ε, both nonnegative. Permit a calibrated differential voltage in energy units divided by ℏ, and optionally add a constant real hopping Ω>0 equally to both flavors throughout [0,T]. Baseline controls may vary but have uniform integrated operator norm bounds independent of Ω. The unknown residual is independent of settings and source, and the full device law is shared by pilots. The lower test uses worst-case bounded-variation disturbances with fixed positive amplitude and variation allowances.

## IC2432B · PROVED · Exact sector compensation
Let N_i count both flavors at site i, D_i=n_i↑ n_i↓. Since 2D_i=N_i(N_i−1),
    2(D_L−D_R)=(N_L−N_R)(N_L+N_R−1).
In the two-particle sector the imbalance operator V=D_L−D_R equals (N_L−N_R)/2. Add −ε̂(t)(N_L−N_R)/2 to the generator. Only f=ε−ε̂ remains multiplying V, even for time-dependent noncommuting hopping. For exact tracking the entire selected two-sector propagator is the balanced one. Other sectors cannot affect the exact two-particle score or its square by number conservation. This uses knowledge of the waveform and does not estimate an unknown imbalance for free.

## IC2432C · PROVED · Unknown bounded-variation residual
Within the sector one of each flavor write P for the DX code, Q its complement spanned by ++ and −−. Same-flavor states decouple. V exchanges the unit vectors (A+B)/√2 and (++ + −−)/√2 and vanishes on their orthogonal complements. Common hopping adds ΩK with K zero on P and eigenvalues ±2 on Q. Write H₀(t) for the balanced generator excluding ΩK, and assume
    ∫‖H₀‖dt≤B,  sup|f|≤F,  Var(f)≤W
where Var denotes total variation on the interval. H₀ reduces P but need not commute with K.

In the rotating frame of ΩK the error is R(t)=f(t) exp(iΩKt)V exp(−iΩKt). Its primitive G(t) has norm |∫₀ᵗ f(x) exp(2iΩx) dx| since the two equal-weight components are conjugates and the block is off diagonal. Stieltjes integration by parts gives sup‖G‖≤(2F+W)/(2Ω), including jumps. Apply Duhamel between exact and balanced rotating propagators. In the integrand U₀(t,x) G'(x) U(x,0) integrate by parts again. The endpoint at zero vanishes, and the two propagator derivatives cost at most 2B+FT in integrated norm. Thus the laboratory propagators differ uniformly by at most
    λ=(2F+W)(1+2B+FT)/(2Ω).
In particular the worst split-to-code transition probability is ≤λ². The biased balanced code evolution is exactly the original one, regardless of Ω. This bound needs no derivative of the underlying hopping waveforms.

## IC2432D · PROVED · Operational consequence
For λ≤1/10 the DX2431D transfer coefficient changes by at most 2λ by conjugating the signed contraction, so its averaged modulus exceeds 0.59 under the previous differential-hopping and area bounds. Use the four phases spaced by π/4. This grid isolates change +2 even in the presence of split amplitudes **for the averaged input here**: within the total-two sector, rail differences ±1 have zero expectation by even parity on each input rail. The reverse transfer and diagonal terms cancel. Alternatively use the five equally spaced phases of JX2428D, which isolate +2 without this parity argument. Use the five-phase version for both score and second moment.

The phase-averaged squared score is bounded by pair probabilities plus λ² times split probability, since the output score squared is P and the compression to Q has norm ≤λ². SN2425B's weighted moment calculation therefore gives projected second moment O(D+λ²D^(3/2)). Choosing λ≤min(1/10,D^(−1/4)) retains O(D) and DX2431E's pilot phase correction. The joint minimax order min(1,U) of FM2424E follows from the same fits and retained-effect lower bound. The sufficient added hopping is O(D^(1/4)) at fixed T,B,F,W. The angular area is ΩT per flavor. Preparation of the static bias, maximum available hopping and switching at the boundaries are not priced here.

## IC2432E · PROVED · Worst-case leakage lower bound
Consider any preassigned imbalance-independent balanced generator preserving P throughout and of instantaneous norm ≤A on the one-of-each sector. Take constant mean u=π/(2T), with residual f zero until the last interval of length l=min(T,1/[8(A+c)]), then constant c>0 small enough for nonnegative repulsions and the given amplitude and variation allowances. This path has variation c. A matched deterministic law suffices. In the interaction frame starting at the last interval, the conjugated V differs from V by at most 2Ax at elapsed time x, by the unitary integral formula. The error propagator differs from identity by ≤cx. Substituting these two bounds in its integral equation gives
    ‖U_err(l)−I+i c l V‖ ≤ c(A+c/2)l² ≤ c l/8.
Since ‖QVP‖=1 and the balanced factors are block diagonal, the maximum code-to-split probability is at least (7cl/8)². The reverse direction has the same maximum since the two off-diagonal block norms of a unitary agree (use the smallest singular value of its square P compression). Thus for fixed positive allowances the leakage target D^(−1/2) requires A of order at least D^(1/4) as D grows. This matches C for bounded baseline amplitudes. The claim is for uniform leakage with a fixed code, not necessary power for minimax estimation, feedback or arbitrary moving encodings.

## IC2432F · NO-GO · Amplitude alone
Drop the uniform variation bound. For the constant balanced u above, no baseline hopping and added ΩK, choose f=c cos(2Ωt) supported on a final interval of fixed length l. In the ΩK frame the integral of R on that interval has norm at least c(l/2−1/(4Ω)) by direct integration, entirely off diagonal. Compare the full interval propagator to I minus i times the integrated rotating generator: the norm remainder is ≤(u+c)²l²/2 by a second integral and unitarity. The balanced integral is block diagonal. Take c≤u, l≤min(T,c/[4(u+c)²]) positive, Ω≥2/l. The transition amplitude is at least cl/4 independently of Ω. Earlier evolution preserves P. Therefore bounded amplitude without spectral or variation control does not guarantee suppression by this bias.

## IC2432G · NUMERICAL · Controls
[Checks](checks/control.py) verify the sector identity and rational margins. They do not test hardware or establish novelty.
