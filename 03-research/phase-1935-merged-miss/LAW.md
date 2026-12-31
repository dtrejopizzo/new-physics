# One calibration functional for merged misses
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1934](../phase-1934-erasure-envelope/LAW.md), [069 NE1](../phase-069-normal-envelope/FINAL-MEMO.md). Reopen 1934-1,3. The single calibration test and subeffect extension arose after design.

## MM1935A · PROVED · Capture law
Use the finite shared Bayes scores f_j of 1934 on any von Neumann subalgebra N. Fix 0≤C≤1 in N. The receiver chooses click effects G_j summing to C and one private fallback distribution q on tuples, used for both physical miss and deletion. Write f_q=Σq_j f_j. An attack removes D_j between 0 and G_j, transferring D=ΣD_j to the physical miss 1−C. This even allows nonproportional subeffects. Require ρ(D)≤ε ρ(C) for every normal state on N, equivalently D≤ε C by normal separation, 0≤ε≤1. No input-specific switching of attacks. Calibration refers to the same effects throughout.

Write P=supp C and h_j(X)=f_j(√C X √C) on PNP. Define V_C as the NE1 optimal value for h_j. Then the optimal worst reward is exactly

    R = (1−ε)V_C + max_j f_j(1−C+εC).

For C=0 use V_C=0. Otherwise every 0≤G≤C equals √C X √C for a unique effect X on the corner. Indeed the form on ran √C given by (√C v,√C w) ↦ ⟨v,Gw⟩ is positive bounded by the identity and extends by density on P. Invariance under commutant unitaries puts its operator in the corner. Uniqueness gives additivity for sums bounded by C and reflects order by density. This requires no bounded inverse. Thus normalized click effects X_j form a POVM. Let Y be an attained normal NE1 majorant of all h_j with Y(P)=V_C.

Uniform deletion D_j=εG_j gives the upper bound even for arbitrary classical click records by merging answers as in NE1. Choose an optimal normalized parent and a maximizing fallback. Write D_j=√C Z_j √C. The reward removed is

    Σ(h_j−h_q)(Z_j) = (Y−h_q)(Σ Z_j) ≤ ε(V_C−h_q(P)).

Equality on the left uses (Y−h_j)(X_j)=0 and 0≤Z_j≤X_j. Positivity gives the inequality. Subtract from V_C+f_q(1−C) to attain the formula. For interior ε the optimal receivers in tuple form are precisely clean click optimizers with the indicated optimal fallback, by necessity under uniform deletion. Attacks on these saturate iff (Y−h_q)(εP−Σ Z_j)=0. The theorem also holds for scalar thinning alone since uniform deletion is included. There is no trace or type restriction. For compact actions with the uniform payoff modulus of 1934, finite action designs converge to the same formula with suprema by the uniform upper bound and grid achievability.

## MM1935B · PROVED · Calibration and its domain
For the chosen optimal receiver let L=Y−h_q and g=L(P). If g=0 no calibration is needed for the lower bound. Otherwise a single normal state ℓ=L/g on the normalized corner suffices. Requiring ℓ(Σ Z_j)≤ε is necessary and sufficient for this attack to leave at least R. An additive tolerance δ costs at most gδ. This test is task and receiver dependent. It is not a universal calibration of the electronics.

For a pre-capture normal state ρ with ρ(C)>0 the corresponding test is ℓρ(X)=ρ(√C X √C)/ρ(C). If C≥cP for c>0, use ρ(A)=ℓ(C_P^(-1/2) A C_P^(-1/2))/ℓ(C_P^(-1)), extending corner inverses by zero. Generally take P_n=spectral projection of C on [1/n,1], replace ℓ by ℓ_n(X)=ℓ(P_n X P_n)/ℓ(P_n) and use the inverse on P_n. Normality gives ℓ(P_n)→1. On contractions the difference is bounded by 2√(1−ℓ(P_n))+1−ℓ(P_n) by splitting off both tails and applying Schwarz. The test therefore approximates the guarantee with that error times g. No uniform lower bound on acceptance follows. For example C diagonal with entries 2⁻ⁿ on ℓ² of positive integers and ℓ with diagonal probabilities 2⁻ⁿ admits no exact preimage, since all input diagonal probabilities would have to equal the same positive constant. This example concerns the map, without asserting this ℓ is forced by particular scores.

## MM1935C · PROVED · Restricted calibration criterion and failure
For scalar thinning D_j=z_j G_j and calibration family T of normal states, define vectors a_ρ=(ρ(G_j)) and d=((f_j−f_q)(G_j)). At interior ε, a clean optimal pair as in A retains its independent value iff

    d belongs to the closed conic hull of {a_ρ : ρ in T}.

Indeed feasible perturbations v=z−ε1 satisfy a_ρ·v≤0. Cone membership forces d·v≤0. Otherwise finite-dimensional separation supplies a direction of strictly positive gain for the adversary, scalable inside the box. For nonempty finite T with positive capture for each state this also characterizes equality after optimization by existence of such a pair. The feasible attack correspondence has the needed continuity: any feasible z at a limiting parent can be approximated by (1−δ)z, strictly feasible for every nearby parent for fixed δ>0. Thus worst reward is upper semicontinuous and attains its maximum on the compact tuple strategies. Merging clicks with the same best answer preserves each calibration inequality for lifted attacks, as in 1934.

Take C=1, two classical inputs (4/5,1/5),(1/5,4/5) with priors 3/5,2/5 and correct guess payoff. Clean optimal reports uniquely identify the observed coordinate as the guess. For ε=1/5 independent deletion uniquely selects fallback one, with value 19/25. Then d=(0,1/5) lies outside the cone of both signal rows. Deleting only the second coordinate with probability 1/4 passes both tests and gives 3/4 for that receiver. The optimized value is strictly below 19/25 by compactness, not necessarily 3/4. The same strict upper obstruction applies to the larger subeffect attack class.

## MM1935D · NUMERICAL · Checks and boundary
[Code](checks/control.py), [output](experiments/control.txt) test the signal-only attack and a commuting family with genuine misses. For the equal Pauli benchmark of 069 with C=c1, A gives 1/2+c(1−ε)r/(2√2) by direct substitution. These are Bayes statements. The adversarial minimax reconstruction of a continuum of individual inputs is a separate problem.
