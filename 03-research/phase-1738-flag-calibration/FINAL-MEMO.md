# CLOSED · Uniform finite risk from charge flags
## Record check
[Search](bibliography/). Reopen [1711 C–D](../phase-1711-joint-charge-code/FINAL-MEMO.md) by bounding actual false returns and using the flags directly. The adaptive converse and block sizes were selected during analysis. Priority OPEN.

## FC1738A · CONDITIONAL · Output bias without pilots
Use the full independent charge twirls and ideal logical gates of 1711, including independent Pauli averaging. Use stationary independent releases and independent rails of [1709 A–C](../phase-1709-band-redesign/FINAL-MEMO.md), with identical capture per rail and the refined thermal estimates of 1711 C. Thus carrier 24π/T, band radius 4π/T, angular temperature ≤π/T, capture .94, transmission ≥.99 and memory occupation ≤.001. The rotating coupling peak and slew are below 8/√T and 300/T^(3/2). The unknown disk vector θ=(x,y) has norm ≤1. Risk is expected squared Euclidean error.

Write t,r for signal powers on b,d and g=tr>.835952. In an empty source mode the corresponding output occupation is at most
    a_j=.94[8j²/(27·18³(1−j²/18²)²)+10^(−7)]+.06·.001
for j=1,2 respectively, directly by the unnormalized remainder estimate in 1711 C (π²>9). Write a,d' for these bounds. For input word A the probability to return A is at most (t+a)(r+d') by independence across rails and dropping the two vacancy requirements. Return to B requires both previously empty modes occupied, with probability ≤ad' by the same independence. Exchange A,B for the other input. Thus the twirled plane success probability satisfies
    g≤q≤g+ta₂+ra₁+2ad'≤g+a+d'+ad'.
The last inequality uses t+a≤1 since t≤.94 and a<.001. The lower bound and successful equatorial response g follow from 1711 C. The conditional successful qubit has vector θ'=gθ/q with zero z by Pauli averaging. Its distance from θ is at most e=(a+d'+ad')/.835952. This controls a systematic bias, without identifying g exactly. Using only the earlier ξ=.011428 allowance would give a squared bias allowance above the target.

## FC1738B · PROVED · Finite simultaneous record
For any iid successful disk qubits use the [848](../phase-848-collective-disk-limit/FINAL-MEMO.md) shift method. In each block of b=1100 successes prepare a pointer with real normalized amplitudes f_j proportional to binom(2m,m+j), |j|≤m=100, zero elsewhere. Use 4096 cyclic positions centered around zero. Shift by the X eigenvalue controlled coherently on each qubit, then measure its Y and finally read signed pointer position. Earlier Y measurements commute with later gates. No wrap occurs since b+m<2048. This uses 12 ideal pointer qubits. Put V=Σ j² f_j², c_l=Σ f_j f_{j+l}, c=c₂.

Position divided by b estimates x' without bias and has variance (1−x'²)/b+V/b² by convolution with independent X outcomes. For the Y marginal trace the pointer in momentum. Conditional on momentum p the qubits rotate independently through the same angle 2p and the signs have mean y' cos(2p). The mean cosine is c and its second moment is (1+c₄)/2 by cyclic Fourier orthogonality. Thus the Y sum divided by bc estimates y' without bias with variance
    [1+y'²((b−1)((1+c₄)/2−c²)−c²)]/(bc²).
This includes common rotation noise. The bracket is ≤1 by the finite sums in E. No independence between the two estimates is needed.

## FC1738C · CONDITIONAL · All 100000 releases charged
Under A keep the first 82500 successes in 75 blocks, output zero if insufficient. All 100000 releases count, including failures. Given the flags the selected qubits are iid with the same conditional state. The shortage probability is below exp(−23)<2^(−32): for each Bernoulli the centered log moment generating function has second derivative at most 1/4 by tilted variance, so exponential Markov optimized over the slope gives exp(−2(83595−82500)²/100000). Use exp(1)>8/3 and (8/3)^23>2^32. Average the block estimates and project to the closed disk, which cannot increase distance to θ. Before projection, squared bias and variance add. Hence uniformly
    R ≤ (1+V/b+1/c²)/82500 + e² + 2^(−32) < .000025202.
This is a finite risk guarantee for a continuous parameter. It assumes perfect nondestructive success checks and coherent shifts.

## FC1738D · PROVED · Adaptive single-release converse
Take the direct or one-filled-ancilla passive encoders of 1711 A–B with both twirls. Allow classical adaptation between encodings and arbitrary collective quantum receiver memory, even ideal post-twirl access and known nuisance. For radius u<1, write each block map C with C*C=p(I+w·σ), |w|≤1. Sum p=1 and Σpw=0. Let h be total plane weight, ≤1/2 by 1711 B, zero for direct. Singleton Fisher trace is
    p |w_xy|²/(1+w·θ) ≤ p(1−w·θ)/(1−u²)
where θ is padded by zero. For a plane, each SLD energy is ≤Tr[C σ_i ρ^(−1) σ_i C*]/4 by completing the square between H C√ρ and C σ_i ρ^(−1/2)/2 in the variational test, ρ=(I+θ·σ)/2. Summing x,y cancels both linear terms in the inverse and gives 2p/(1−u²). Therefore the trace per release is ≤[1+h+hu]/(1−u²). This remains an upper bound after averaging histories and summing over uses by the product-score recursion of 1711 B. No quantum transmitter memory or cross-release passive mixing is covered.

Use independent prior densities cos²(πs/(2l))/l on [−l,l], l=.1. Their combined score energy is 2π²/l²<2000. Integration gives E u²=2l²(1/3−2/π²)<.0027 and E u<.06. Since u²≤.02 and numerator ≤1.6, replacing the denominator by one costs at most 1.6·.0027/.98<.005 in expectation. Hence the prior mean information trace per use is at most 1.005 direct or 1.535 assisted. Integration by parts against the joint data-prior density pairs the estimation error with the joint score to give two, with zero endpoint terms. Score cross terms vanish by conditional centering. Cauchy gives worst risk ≥4/(100000·cap+2000) with the respective caps, including biased estimates. One can project estimates to the disk first. Smoothness follows from the finite input tensor-power Born law for the entire parameter-independent experiment with domination by its center law on this interior square.

## FC1738E · NUMERICAL · Comparison
[Exact replay](experiments/local.txt) checks the normalized pointer sums, common-angle test, risk bounds and ratios. The preliminary (b,m)=(1000,60),(1100,80) choices failed the nonpositive y² coefficient test. The certified direct and assisted lower bounds exceed .000039024 and .000025723 respectively, versus C below .000025202. The latter comparison has a small margin. This does not convert the local global-bank results into risk bounds. OPEN — price shift errors and coherence over successful and failed releases, and bound cross-release encoders. No universal ceiling, hardware validation or gate closure.
