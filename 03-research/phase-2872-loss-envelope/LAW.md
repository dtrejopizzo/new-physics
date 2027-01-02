# Sharp two-mode loss penalty and strictness in a finite Fermi window
## Record check
[Design](DESIGN.md), [screen](bibliography/), [burst bound](../phase-2871-burst-contrast/LAW.md), [trace price](../phase-2868-signal-price/LAW.md), [block formula](../phase-2869-score-envelope/LAW.md). Reopen 2871-7 at the covariance-to-information step. The bias slope was selected by scanning a rational grid. A first script reused the Gram variable for a slope index and stopped before evaluation. The corrected replay separates those names.

## LE2872A · CONDITIONAL · Scope of the inequality
Let ρ₊,ρ₋ be gauge-invariant quasifree states on two modes with covariances C±=A+u±u±*≤ηI, A≥0, 0<η≤1. This includes the common sea after passive capture with independent intensity transmission η. Define J(y) as SLD Fisher information in y for the mixture with weights (1±y)/2, |y|<1. Write t=|y|. We prove

    J(y) ≤ ||C₊−C₋||₁ / [(1−t)(2−η+ηt)].

The covariance norm here has no factor one half. The mixture itself need not be quasifree. For η=1 this follows from SP2868C–D. Below take η<1.

## LE2872B · PROVED · Signed mass and a dominated part
Interchange labels and negate y if needed so the covariance difference has eigenvalues p,−n with p≥n≥0, possible by the rank-one structure. Put d=det C₊−det C₋. In this basis d=p(C₋)₂₂−n(C₊)₁₁, hence −ηn≤d≤ηp. The density difference in number sectors has entries

    n−p+d,     p−d,     −n−d,     d.

The half trace distance D is p−d for d<0, p for 0≤d≤p−n and n+d otherwise. Thus D≤p+ηn in all cases.

Write k=(1−η)/η. There are positive R,S with ρ₋−ρ₊≤R+S, tr R≤n and ρ₊≥kS. In the vacuum sector put the positive part of p−n−d in S. Indeed with P=I−A, the two vacuum probabilities are det P times 1−u±*P⁻¹u±. Since P−u₊u₊*≥(1−η)I≥(1−η)P, the plus vacuum mass is at least (1−η) times the minus mass. This gives the required domination. If d≥0 put n times the second one-particle projector in R and d times the one-particle identity in S. The plus one-particle block C₊−det C₊ I dominates k det C₊ I by its two eigenvalues. If d<0 put (n+d) times the second projector and −d times the double projector in R, with no other S. All unspecified entries are zero. This argument does not assume commuting endpoint states.

## LE2872C · PROVED · Loss-aware score
For each POVM outcome write a,b for the plus and minus probabilities and r for the R weight. On b>a let l=b−a. Then a≥k(l−r)₊. The ideal contribution to (1−y²) times Fisher information in SP2868C is (1+y)l/2. Subtracting the actual contribution leaves

    (1+y)l a / [(1−y)l+2a] ≥ γ(l−r)₊,
    γ=(1−t)k/(1+t+2k).

This follows by monotonicity in a, substitution and y≥−t. On a>b the ideal contribution is (1−y)(a−b)/2 with nonnegative deficit. If V is the measured total variation, summing gives

    (1−y²) I ≤ (1−γ)V+γn ≤ (1−γ)(p+ηn)+γn ≤ (1−γ)(p+n),

because γ≤(1−η)/(2−η). The local SLD measurement attains J(y) on the common support. Simplifying proves A. This step prices the two signs separately, unlike a symmetric common-substate test.

## LE2872D · PROVED · Sharpness and strictness
Take C₊=diag(η,0), C₋=0 and y=−t. A single click is Bernoulli with probability η(1−t)/2, derivative η/2, attaining A. Thus the coefficient is sharp over A for every η,t. For η<1 the ratio to the earlier covariance price is (1+t)/(2−η+ηt)<1.

For the finite-clock sea with 0<η<1, restrict modes to the range of K. For nonzero w there, K*w is a nonzero compactly time-supported function. Its Fourier transform is entire by integration on a bounded interval and cannot vanish on the occupied half-line almost everywhere by continuity and analytic uniqueness. Consequently KF K* is strictly positive on this range even at zero temperature, also at positive temperature. Both endpoint states are faithful on the same active Fock space by diagonalizing their covariances, with vacuum on inactive modes. For nonzero contrast the optimal measurement has positive total variation. On every outcome with a>b the probability b is positive, giving a strictly positive deficit discarded in C. Thus the physical inequality is strict. No uniform further separation is deduced from faithfulness alone.

## LE2872E · PROVED · Allocation
Use BC2871's bound D(e) on the covariance trace norm itself before passing to half trace distance. Let f(t)=1/[(1−t)(2−η+ηt)], increasing for t≥0. On the submodel v=.8, bias −λx, λ=.3117, R=.35, the largest score multiplier is

    max{(.8−λ)² f((.8−λ)R), λ² f(.64+λR)}.

Both nuisance and label limits hold. SP2868C's conditional score argument permits fresh adaptive trials and collective output measurements. Concavity of the BC2871 covariance majorant gives the same mean-only transfer, without extra individual price limits. Apply the cosine prior as there.

## LE2872F · NUMERICAL · Exclusion
The [script](checks/control.py) reuses BC2871's padded Dirichlet enclosure at h=.01. Its [output](experiments/control.txt) checks 400 Bernoulli cases and reports the multiplier below .215212009. At η=.8, E≤1.8 the worst squared risk exceeds .002044220 with 100000 trials. This excludes the .002021337 target. E=1.85 is inconclusive. Only the loss penalty was used numerically, not the extra strictness in D.

## LE2872G · OPEN · Boundary
Quantify the finite-sea deficit uniformly on responses near the weighted contrast extremal space or give an escaping sequence. A lower bound on sea occupancy in all possible modes cannot simply be assumed. Independent priority review and the macroscopic gate remain open.
