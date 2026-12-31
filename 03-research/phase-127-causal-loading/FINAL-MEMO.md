# CLOSED · Bounded causal transfer

## Record check

[CTL1](../phase-126-continuum-loading/FINAL-MEMO.md), [DTW1](../phase-121-detuned-windows/FINAL-MEMO.md), [source](bibliography/). Route 126-1 reopens with capture loss. Priority OPEN.

## CAL1 · PROVED · Interface in the Markov model

Use phase 126 units and packets with L≥4000. Add four independent zero-energy fair memory modes to fair M. Sequentially tune each isolated memory from zero to its carrier ε, collect its packet, and return to zero. Phases of isolated modes are compensated. In the rotating frame on 0≤x≤L let f be the real sine envelope, δ=1/1000, λ=1−δ and

    D(x)=δ+λ∫₀ˣ f²,    β=√λ f/√D,
    z′=−β²z/2+β y,    yout=y−βz.

Here y is the carrier-demodulated input. Energy in the signal norm is conserved since (|z|²)′=|y|²−|yout|². Backward integration with y=yout+βz gives the inverse, hence a unitary. Since β²=(log D)′ the terminal row is √δ z(0)+√λ〈f,y〉. The coupling vanishes at both ends, β²≤2/(Lδ)≤1/2 and |β′|≤π√(2/δ)/L^(3/2)+β³/2<1/5, also giving a global Lipschitz bound after zero extension. Isolated level ramps can take any positive finite duration, with adjacent captures on distinct memories.

Apply QTL2 to stored modes at zero bare energy. Release the two M levels to independent zero-carrier thermal leads with β(L−x) in parallel. The emitted column from each memory is −√λ f by integration. The output f row has remaining input component √δ f since the terminal row for reversed coupling has input √λ f and orthogonality fixes the remaining coefficient. Real f has even spectral density so its thermal mean is 1/2 by F(ν)+F(−ν)=1. The output imbalance is λ times the processed imbalance. The remaining lead record is inaccessible.

## CAL2 · PROVED · Delivered separation

Before processing, the memory covariance is λ times the four-packet compression plus δ I/2. Thus the deviation from the discrete target in operator norm is at most d=λπ/(2L)+0.3δ<0.0008. The initial processing state remains gauge invariant quasifree. The two diagonal errors and two four-column determinant errors of CTL1 sum to at most 10d. Delivered contrast exceeds 0.999(0.648−0.008)=0.63936. Even with perfect release any number conserving quadratic processor on these stored modes, M and independent fair ancillas has contrast below 0.6016 by the spectral range. This assumes isolation from the discarded field and no memory decay.

## CAL3 · PROVED · Releveling alone exceeds the old budget

Let b_A,b_B be captured pair imbalances. Raising and lowering isolated energies costs e(b_A+b_B) in expectation since initial means cancel and occupations freeze during ramps. Each b_i differs from 0.6 by at most 2d. Hence this term exceeds 1.1968 ln 4 > 0.92. This is a component, not a bound on the sum with tunneling work. Zero bare energy makes the isolated processing step work neutral for cyclic endpoints, without pricing the controller. Next bound the continuum switching contribution including emitted particles.
