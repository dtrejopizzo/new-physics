# CLOSED · A filled receiver with two counted outputs
## Record check
[Screen](bibliography/). Reopen [1585 B–C](../phase-1585-feedback-divergence/FINAL-MEMO.md) with a constrained offset, a four-symbol alphabet and a specified passive capture model. The taper length, loading and certificates are post-design. Priority OPEN.

## FP1586A · PROVED · Physical response class
Keep the [1581 disk](../phase-1581-orbital-visibility/FINAL-MEMO.md), trusted upstream SU(4), unknown fixed lossless rail mixer and two orthogonal selected rails. Use equal effective source intensity t≥.9 in the detected modes and write q=t². Each detected row is √t times its rotated source plus an orthogonal residual of squared norm 1−t. Residual modes are independent identical gauge-invariant one-mode states independent of the source, contributing e in [0,1−t] to each detected mean. Include vacuum loss in these rows. The four probabilities are determined by

    M=t/2+e,
    p₁₁=q(3/16+s/16+z·v/8)+te+e²,
    p₁₀=p₀₁=M−p₁₁,   p₀₀=1−2M+p₁₁.

Indeed the source one-body density is I/2, residual cross contractions vanish, and the source coincidence follows by the decomposable projector computation in 1581 C and the [1582 double cone](../phase-1582-orbital-width/FINAL-MEMO.md). Any passive output U(2) preserves coincidence and the scalar one-body density. The even probability 1−2M+2p₁₁ has twice the coincidence modulation. At e=(1−t)/2, M=1/2 and it equals

    p=1/2−q/8+qs/8+q z·v/4.

Within either parity the two words are then equiprobable independently of z. At this nuisance even full two-mode quantum access gives no extra information on a trial: charge symmetry kills inter-sector terms and the one-body off-diagonal kills the sole within-sector coherence. Independent outputs are diagonal in a common basis.

## FP1586B · PROVED · Finite-slew realization of the converse point
Take four identical chiral lines with positive angular band packet f from [1580 B](../phase-1580-coherent-pilot/FINAL-MEMO.md), width B, carriers in [B,2B]. On the complement of this packet use the compression of the Fermi multiplier 1/(1+exp(ℏω/(k_B Θ))) at any Θ>0, or the negative-frequency projector at zero, as independent quasifree spectator covariance per line. This assumes preparation replaces the packet sector and removes its initial correlations with the complement. Static rail mixing preserves spectator covariance. Use cosine amplitude taper w of 1580 B with L=270/B and transition 1/B. For g=wf/||wf|| the overlap λ=|⟨g,f⟩|²≥||wf||²≥1−4/(270π)>.99.

Specify a passive Markov capture dot on each selected rail with incident field b, initially independent dot d₀ and interval [a,b_end] of duration 542/B. In a rotating frame the linear equation is

    d' = −|κ|² d/2 + κ* b,    κ(u)=√α g(u)/√R(u),
    R(u)=1−α∫_u^b_end |g(v)|² dv.

Interpret the field equation by integrating against the scalar propagator. Since R'=α|g|² and R(b_end)=1, propagation from u to the end multiplies by √R(u). The final dot equals √(1−α)d₀+√α b(g), a normalized CAR row with an orthogonal unitary completion. Equivalently it is the limit of sequential rotations with time bins, obtained by normalizing the cumulative initial and past coefficients at each step. This is a stipulated flat-channel model.

Use detection efficiency η=.98 and α=.9/(ηλ)<.928. The Fourier integral gives |f|≤√(B/(2π)), |f'|≤2B√(B/(2π)); hence |g|≤√B and |g'|≤4B^(3/2) almost everywhere. With R≥.072, |κ|≤4√B and |κ'|≤50 B^(3/2) by differentiation. These are sufficient amplitude and slew budgets, with no hard Fourier cutoff. The incident spectator contribution h lies in [0,ηα(1−λ)]⊂[0,.01]. Initial dot occupation n₀ contributes η(1−α)n₀ with coefficient ≥.98−.9/.99>.07. Thus n₀=(.05−h)/(η(1−α)) is allowed and realizes t=.9,e=.05 exactly. This is one adversarially allowed initial loading, not a calibration required by the adaptive design. Unknown rail mixing ranges over all real planes by 1581 A. No claim is made for a fixed empty dot.

## FP1586C · PROVED · Finite robust divergence
Compare the same receiver with arbitrary upstream orbital schedules. Allow independent stationary four-word errors of total variation ≤.001 per setting, hence parity error ≤.001. For each radius r∈[.5,1] take the infimum of full-record KL in nats from a true disk point of that radius to the center, allowing separate physical nuisances and error fields. Count N=100000 fresh trials. Use [1585 A](../phase-1585-feedback-divergence/FINAL-MEMO.md) with m=21600 pilot trials (20 per frame), replacing 240L by 120L for even outcomes. The scalar offset cancels. In that proof a=||q(P−I/3)||≥.935, β=.031 and V=4800/m by halving the score. Hence the same spectral draw gives

    E d² ≥ .935²(.935−.031)² / [1.5((.935−.031)²+4800/m)] > .458.

Use the remaining 78400 trials equally over the four angles of that pair. By 1585 B the squared ideal parity modulation per r² averaged over true histories is at least

    (m/N) .81²/120 + (1−m/N) .458/32 > .111².

The center stays constant within cycles before errors, even at another plane. Discarding the within-parity label cannot increase KL by the conditional chain rule. Thus feedback guarantees at least 2N(.111r−.002)².

For any fixed randomized schedule choose the balanced B realization with zero errors in both laws. Full word KL equals parity KL by A. At the center p₀∈[.2975,.5]. Along the segment to the true probability, the double cone gives p(u)∈[.2975,.5] for u≤1/2 and [.19625,.60125] otherwise. Hence the Bernoulli curvature 1/[p(u)(1−p(u))] is bounded by 4.8 and 6.4 respectively. Integration with weight 1−u gives coefficient at most 2.6 times squared difference. Average over uniform plane as in 1585 B, obtaining an upper bound on worst divergence of 2.6 N .81² r²/120. The lower-to-upper ratio exceeds 1.61 throughout the annulus. The converse permits all four words and known random seeds. It does not permit changing the captured input subspace between shots except by the stipulated source rotations.

## FP1586D · PROVED · Local information
At zero error and the disk center, use the directional efficient Fisher criterion of 1585 C. Projecting to parity preserves a lower bound for every nuisance path by conditional expectation of scores. In each cycle nuisance velocities give only a constant, so feedback guarantees 4N·.111². For fixed schedules hold the balanced realization constant along disk variations. Full-word Fisher equals parity Fisher and the uniform plane argument gives worst information at most N·.81²/(120·.2975·.7025). Their ratio exceeds 1.88. This bound allows boundary hardware parameters held fixed. It makes no regularity claim for freely varying additive errors.

## FP1586E · NUMERICAL · Controls and limits
[Rational checks](checks/local.py) certify the inequalities and [output](experiments/local.txt). At most 1084 setting blocks require the trusted stored-source setup of 1582 C. Fresh input and dot reset, flat coupling, known packet preparation and independent losses are assumptions. This comparison is within one receiver architecture. It cannot establish an advantage against every signal-subspace strategy or an error advantage in disk reconstruction. Next compare independently selectable capture planes with upstream-only feedback, including whether downstream controls can simulate the entire record. All gates OPEN.
