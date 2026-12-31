# An explicit finite, large-resource aperture witness
## Record check
[Design](DESIGN.md), [screen](bibliography/), [OC1929A–C](../phase-1929-one-copy/LAW.md). The ideal Fourier aperture K, unit time interval, dimensionless energy H and trace distance are unchanged. This is an existence certificate with enormous resources. There is no calibrated detector model.

## FW1930A · PROVED · Prior and mode bounds
Choose d=10¹⁴, x=ET/ℏ=πd, minimum capture α=1−10⁻¹⁰ and R=10¹²d. The zero-data radius is at least 1−1/(0.9998d). Indeed use flat energy waves on [0,2πd] normalized by √(2πd) and modulated for time shifts j/d with integer |j|≤0.4999d. These are orthonormal by integration and have mean πd. At distance v from each center the temporal density is sin²(πdv)/(π²dv²). The two tails beyond distance 0.0001 have mass at most 20000/(π²d)<10⁻¹⁰. Testing each packet projector against any constant state gives the bound by averaging. Random guesses cannot improve this bound.

Let w(u)=(1−u/(2πd))_+ on positive energies, S=d/2, and P the projection onto the first R normalized Dirichlet sine modes on the window. Use the window effect W=P K w(H) K* P. It is a positive contraction with trace ≤S by the squared kernel integral of K√w. Its pullback M=K* W K obeys for every admissible input ρ

    p=Tr ρM ≥ 4999/10000.

To check the truncation, take any unit input supported in [0,2πd]. Its time wave f has endpoint moduli ≤√d by Schwarz and derivative L² norm ≤2πd by Plancherel. Integration by parts against the normalized sines bounds the tail coefficient norm by 2√(2d)/(π√R)+2d/R: sum the squared endpoint bounds using Σ_{j>R}1/j²≤1/R and use cosine Bessel on the derivative term. Hence ‖(1−P)K√w‖≤4·10⁻⁶ and inserting both projections costs at most 8·10⁻⁶ in operator norm. Without them M is QwQ with Q=K*K. The difference of its expectation from that of w is at most 2√(1−α) by Schwarz and (1−Q)²≤1−Q. Finally Tr ρw≥1−x/(2πd)=1/2. Each normalized measured mode vanishes at the endpoints and has derivative L² norm at most πR in unit time, including after zero extension. This is a finite RMS frequency bound, not strict band limitation.

## FW1930B · PROVED · Finite POVM and decoder
Design correction. Unit-modulus independent phases lose the diagonal part of the variance on an eigenbasis signal. Replace them by random amplitudes as follows. In an eigenbasis of W inside the R sine modes use independent coordinates z_j, zero with probability 1/2 and otherwise √2 times a uniform fourth root of unity. Write E for this finite average and π_z for its weights. Use window effects π_z |√W z⟩⟨√W z| and the remaining effect I−W, also returning the latter label on aperture miss. Completeness follows by E zz*=I. There are at most 5^R+1 outcomes.

Set φ=K*√W z/√S, U=|φ⟩⟨φ|, l=Tr U≤2 by the eigenbasis choice and q=Tr ρU. The signal outcome probability is π_z S q. With B=√W KρK*√W and C=√W KK*√W,

    S E q=p,    S² E q²=p²+Tr B²,    S² E ql=p Tr C+Tr BC≤p(S+1).

Indeed E conjugate(z_i) z_j conjugate(z_k) z_l equals the sum of the two opposite-phase pairings since the fourth absolute moment is two and the second raw moment zero. Also Tr C≤S and C≤I.

Choose σ=M/S+ (1−Tr M/S) ω with ω uniform on any d² orthogonal finite-energy modes (for example disjoint unit energy bins). Then ‖σ‖≤1/S+1/d² and p/S≤Tr ρσ≤p/S+1/d². Return σ on the remaining label and σ_z=(1−tl)σ+tU on a signal label with t=1/125. These are positive unit-trace states. The time modes used in W have finite energy after Fourier pullback by A.

## FW1930C · PROVED · Worst expected distance including mixed inputs
For any density estimate τ and λ=‖ρ‖,

    1−dist(ρ,τ) ≥ Tr ρ τ(λ+τ)⁻¹.

Indeed let J project onto the positive part of ρ−τ. For a unit eigenvector v of τ of eigenvalue h, split √ρ v at J. Its norm is at most √λ ‖Jv‖+‖√ρ(1−J)v‖. Squaring by weighted Schwarz and multiplying by h/(λ+h) bounds the result by h‖Jv‖²+‖√ρ(1−J)v‖². Sum over an orthonormal eigenbasis to get Tr Jτ+Tr(1−J)ρ. Thus for any b≥λ the reward is at least Tr ρτ/b−Tr ρτ²/b² by scalar calculus.

Let bars denote expectation over actual outcomes. B gives

    S Tr ρ mean(τ) ≥ p+t Tr B²−3t/S,
    S Tr ρ mean(τ²) ≤ 8/S+8t².

For the first, subtract t(p+S/d²)p(1+1/S) from p+t(p²+Tr B²) and use p≤1. For the second, τ²≤2σ²+2t²U² on signal outcomes, U²=lU≤2U, and S² E q²≤2. The remaining outcome contributes only the baseline term.

If λ≥19/20 then Tr B²≥(p−1/20)²: the top pure component of ρ contributes a positive rank-at-most-one term of trace at least p−(1−λ) since M≤I. Use b=1. Otherwise use b=19/20 and drop the nonnegative variance term. The [rational check](checks/control.py) shows in both cases that S times expected reward exceeds 0.5008. Thus the worst expected trace distance is at most 1−1.0016/d, strictly below the prior lower bound. The certified advantage exceeds 10⁻¹⁷ in absolute trace distance. Jensen gives the same guarantee for distance of the mean output. There is no inference of practical detectability.

## FW1930D · NUMERICAL · Scale
[Exact output](experiments/control.txt) verifies the tail margins using π>3, scalar inequalities and a two-coordinate fourth moment control. No exponentially large POVM was instantiated. This is a finite ideal witness, far outside a demonstrated instrument budget.
