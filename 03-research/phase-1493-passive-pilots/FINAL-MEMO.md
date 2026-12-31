# CLOSED · Calibration by passive disposal and terminal counts
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1492-4 by replacing both meter layers. The efficiency envelope and coupled bath bound were selected after design. Retain 1490 A four-line finite-slew collection at .8 efficiency, frame inversion, independent identical gauge-invariant baths and the private 1471 mixed disk θ. Use the 1492 character convention A₁=XX,A₂=−YY, H=1/25. A raw aperture counts even if it supplies no pilot or logical signal.

## DP1493A · PROVED · No intermediate readout
Assume the analysis dynamics preserve the two pair charges separately, as for local rotations and the diagonal capacitive pulse. Within one particle per pair allow any common two-sign POVM with signed observables O_ik at slot i. Before terminal detector losses, charge labels are faithful. The schedule is private-coin independent, with independent trials given that schedule. Require no access to dumps, private keys or other side channels. Define w_i=Σ_k tr(O_ik A_k)/8 and assume population mean μ≥.90. Unlike 1492 this does not cover unrestricted loss before the interaction.

Use m=9000 uniformly hidden pilot slots among N=100000. On a pilot retain only the two orbitals of word A=00, replacing their partners by empty rails via swaps with vacuum dumps. This is a passive operation. A swap can use a π pulse on its negative eigenspace with 1490 C peak 2π/T and slew 2π²/T². Within each pair rotate the retained mode to the chosen eigenmode of X or Y so the successful word is a uniform product eigenword of a uniform A_k. Success is evaluated only at the end. Before final losses there is at most one electron per pair, so having one in both is equivalent to both retained input orbitals being occupied. No flag is needed at preparation. Count only the eigenvalue times the corresponding sign for successful pilots. The retained logical input averaged over keys is identity/4, as for encrypted logical signals. The common readout assumption concerns this block, not the entire distribution of pair totals.

At bath charge r the success probability before counter loss is

    b_r=(4/25)(1/4+r/4+r(r−1)/12).

Indeed average the product of .4(s₁+x₁) and .4(s₂+x₂) for the two retained bits, using source occupation means 1/2, joint 1/4, bath means r/4 and joint r(r−1)/12. The occupation experiment kills source coherence by independent orbital phase invariance of the isotropic bath and count effects. In particular three- and four-electron loads can supply useful pilots. Denote the bath-weighted mean by b and the corresponding logical diagonal by P as in 1491 B at unit storage survival.

## DP1493B · PROVED · Counting errors
Each final electron is counted independently with a common unknown constant efficiency η in [e,1], e=.996, no false positives. This is additional to the capture efficiency. Accept exactly one observed electron per pair. Total charge alone cannot implement this rule on signals since two electrons in one pair also have total two. On pilots success has probability q=bη² and accepted mean w_i, unchanged by the count selection. The accepted slot set is uniform conditional on its size.

On signals use 1492 B's uniform quadrature, local Pauli mask, independent polarity and corrected score S, zero for rejected outcomes. A logical input survives with probability η². All other sectors are independent of polarity: their density is diagonal with no disk coherence and the polarity is applied as a diagonal phase before any basis rotation. Thus even false approvals have zero mean after polarity correction. The vector S times the selected coordinate unit vector divided by H has expectation η²w_i θ. Its second moment is at most

    M=1250 P+1250(1−e).

Indeed the logical contribution is at most 2P/H² by the 1492 B character argument (polarity averaging removes coherence, then the equal-corrected-sign effect has average trace two). For a nonlogical input a vacant pair forbids acceptance. A double pair must yield exactly one click, with probability 2η(1−η)≤2(1−e), and the raw score has modulus at most one. These bounds allow arbitrary sign statistics on the wrong sectors.

## DP1493C · PROVED · Finite price with an unknown bath
Let K be the number of accepted pilots, n=N−m, L=.90 and h=(1+e²)/2. Return zero if K=0. Otherwise clip their mean report to [L,1] obtaining g, divide the mean signal vector by hg and project to the unit disk. The binomial K has mean mbη²≥t=mbe²>350, so its zero probability is below 2^−350. Conditional on K=k>0 the accepted indices are uniform and the n signal indices are marginally uniform since pilot success is slot independent. As in 1492 C the clipped estimate has mean squared deviation from μ at most .19/k by finite population sampling plus conditional sign variance. For k≥1,

    1/k ≤ 1/(k+1)+3/((k+1)(k+2)).

The binomial expectations of the two reciprocal terms without coefficients are bounded by 1/((m+1)q) and 1/((m+1)(m+2)q²), respectively, by shifting the binomial coefficients by one and two. Thus on the nonempty event, using unnormalized restricted expectations, the RMS error is at most √V with V=.19(1/t+3/t²). For d the signal-subset mean of w, its RMS distance from μ is ≤√(.19m/(n(N−1)))<.00044 by the same sampling identity. Hence the restricted RMS of η²d−hg is at most √V+.00044+1−h by adding η²(d−μ), (η²−h)μ and h(μ−g). Conditional on pilot records and allocation the signal noise is centered. The worst squared risk is bounded by

    10^−90 + [M/n + (√V+.00044+1−h)²]/(hL)².

This is convex jointly in P,b: √V is a positive multiple of the Euclidean norm of the nonnegative convex functions t^(−1/2) and √3/t, and the outer square is increasing on this range. Both P and b are affine in the same bath weights. Consequently only the five charge vertices are needed. The [exact certificate](experiments/) gives an upper bound strictly below .001893 at every vertex, hence strictly below the passive floor .00194 of 1478 B. Independent maximization of P and minimization of b would lose this certificate.

## DP1493D · CONDITIONAL · Uniform losses during control
Post-design extension. Between capture and terminal counts, after the pilot dumps, allow vacuum Markov jumps √γ(t) a_j on each rail with identical nonnegative integrable rate and common integrated rate across slots. Interleave arbitrary pair-charge-preserving Hamiltonians including the capacitive interaction. For pair occupations k,l the jump rate out of the first pair is kγ and out of the second lγ by summing squared jump norms. The Hamiltonian preserves these labels. Thus their classical distribution solves the pure death equations with separate rates. Starting at k,l the generating function at elapsed integrated rate u is

    (1−exp(−u)+exp(−u)x)^k (1−exp(−u)+exp(−u)y)^l,

by substitution into ∂ᵤF=(1−x)∂ₓF+(1−y)∂ᵧF and uniqueness of the finite linear system. Terminal thinning multiplies survival. For initial logical charge only the no-jump branch can be accepted. Its amplitude generator differs from the lossless one by −γ(t)(k+l)/2 times identity, so normalized evolution is unchanged. This follows directly from the anticommutator part of the vacuum loss generator. Thus B and C apply with η the product of terminal efficiency and exp(−u), provided η≥.996. No commutation of the entire loss channel with the interacting gate was assumed. For unequal integrated rates even an idle superposition of two rails acquires unequal no-jump amplitudes exp(−u_j/2), changing the accepted state.

## Scope and next dependency
The protocol uses no nondemolition meter or injected reference electron. It still needs vacuum ports, private controls and a sufficiently responsive nonpassive analyzer. Number preservation permits postponement of the filter. For example a charge-changing channel filling a missing pilot rail invalidates the identification of accepted inputs with product eigenwords. The .996 bound is sufficient only, and common terminal thinning has not been established experimentally. Next test unequal rail loss during the interaction. No priority or program closure claim.
