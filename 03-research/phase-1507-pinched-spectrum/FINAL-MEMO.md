# CLOSED · Mean retention and statistical equivalence
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1506-4 by retaining the complete record. Fix the two-electron transmitted resource of 1502 A and 1504 D, the four-line channel t=.4√g in [.398,.4], ideal spectral control and fresh identical independent gauge-invariant baths. Each reference suffers independent Poisson pinching of 1506 D with unknown but constant integrated intensity Γ. Write w=exp(−Γ) and include the complete-pinching limit w=0. No intermediate changes of basis, jump record or pilot channel. Post-design extensions include a variance certificate and a least-favourable Fisher comparison.

## PS1507A · PROVED · The static encoder advantage disappears with complete measurements
Let ρ be the joint received state before storage noise after frame averaging. For each passive four-mode rotation U, ρ is invariant under its simultaneous action on the signal and reference rails. Indeed the source is the equal complementary determinant sum with the exterior-order signs, transforming by det U, and the isotropic channel is orbital covariant. Write P for occupation pinching of the reference. For a known passive encoder U with inverse after storage the output is

    wρ+(1−w) U_ref* P(U_ref ρ U_ref*) U_ref.

By simultaneous invariance this equals the output without encoding conjugated by the inverse simultaneous rotation (P commutes with signal rotations). Thus any fixed basis, including the Fourier maximizer of the raw exchange mean, yields exactly the same experiment after a known change of measurement for all t,w and bath weights. The result requires access to both registers. It does not compare arbitrary time-dependent control sequences. The isotropic restriction also gives the minimax comparison over unknown baths: isotropic baths furnish the lower submodel and frame averaging attains its experiment.

In the 1502 B matrix formula pinching removes exactly entries of positive distance, since distinct surviving subsets have distinct reference words. Multiply those entries by w. The common eigenbasis is unchanged and 1504 reads it without knowing w. Even joint measurements on multiple copies can be simulated by classical postprocessing of independent eigenlabels. The conclusion concerns this fixed preparation, not all possible transmitted codes.

## PS1507B · PROVED · Separate survival and memory from the same shot
For empty and double pair counts l,h define S=1−(l+h)/2. Let A be the spin adjacency eigenvalue divided by four (1499 exchange), and C the complementation eigenvalue only when l=h=0, zero otherwise. C is +1 on adjacency 4 and −2, and −1 on adjacency 0 in that six-word block. Then

    E S=t,    E A=wt,    E C=wt².

For S the diagonal experiment is a two-subset source with that subset known from the reference bit. The difference of occupied counts on its two source sites and two remaining sites divided by two is S. Bath contributions cancel by isotropy. For A apply 1499 A and the zero diagonal. For C each complementary off-diagonal is wt²/6 by 1502 B, independently of the bath. Thus even at w=0, where the unencoded exchange mean vanishes, g remains identifiable. At w>0 the two interference moments alone give t=E C/E A but that ratio is unstable at small w. The entire function Γ cannot be recovered with bounded absolute error uniformly to infinity. Our calibration target is w.

## PS1507C · PROVED · Finite joint guarantee
Condition on bath charge r, with a uniform r-subset. Conditional on the subset the detected bits are independent with means t(s_i+B_i), where s is the source word and B the bath word. Summing variances and adding the variance of the hypergeometric overlap gives

    V_r=Var S=[(2+r)t−(2+2r)t²]/4+t²r(4−r)/12.

The signal-independent mean makes these variances affine in bath weights. The [certificate](checks/) bounds them by .2203 using quadratic Bernstein coefficients. An initially tested .22 ceiling fails at the lower end of the enlarged [.398,.4] interval and is not used.

The same shot permits a tighter calibration using
    E[SA]=wt(1+t)/2.
Indeed an ordered exchange selects one initially transmitted electron and one initially vacant site, both remaining single in the corresponding matrix element. The other two sites are one occupied and one vacant in the source. Their expected number of flips sums to 1−t by isotropy; the selected hopping matrix element is bath independent, giving the formula. Equivalently check on a product bath and interpolate in its occupation by 1502 B.

At w=0 the second moment of A is the mean diagonal exchange degree divided by 16. Of four potential directed swaps per source word each survives as two correct singles with average probability t+t(1−t)r/4−t²r(r−1)/12, by expanding the two bit probabilities. Hence this second moment is f equal to that expression divided by four. At w=1 it is

    u=t²+[2t(1−t)+(3rt(1−t)−r(r−1)t²)/12]/4

by 1502 D. The state is affine in w, so
    E[(A−wS)²]=(1−w)f+wu−w²(t−V_r) < .171.

For the last bound replace f,u by upper envelopes using t≤.4, t(1−t)≤.24 and t≥.398 in subtracted squares. Complete the square using t−V_r≥.1777. The code checks every r. All slots are retained.

Project the sample mean of S to the physical t interval before mapping to g with Lipschitz constant 5. Project the ratio of mean A to mean S onto [0,1], returning zero when the denominator is below .38. The latter event has probability below 10^−7 at N=100000: for a variable in [−1,1] the centered log moment generating function has second derivative equal to a tilted variance ≤1 and vanishes with its first derivative at zero. Exponential Markov at deviation .018 gives exp(−16.2). Above threshold use the squared residual divided by .38². Thus simultaneously

    E[(estimated g−g)²] ≤ 25·.2203/N,
    E[(estimated w−w)²] ≤ .171/(N·.38²)+10^−7 < .00346².

The first raw ceiling exceeds the trivial midpoint risk at this budget. Shrinking the projected g estimate is not automatically unbiased. A safe improvement uses the unprojected mean S shrunk toward .399198 before projecting to t, with weight d²/(d²+.2203/N), d=.000802, as in 1500 D. This gives the additional bound in the certificate. No extra calibration preparations are used.

## PS1507D · PROVED · Identification still has a nuisance price
Consider only the tracial-effective bath path of 1496 B. Put p=(1+t)/2, q=1−p and z=t/p². For each 1498 B spectral label with polynomial 1+bz+cz², the corresponding factor is now 1+wR with R=bz+cz². Its prefactor is the combinatorial weight times q^(l+h) p^(4−l−h). The conditional mean of R over eigenlabels within each block is zero at uniform label weights by trace. The flag information is 4/(1−t²). Add the conditional information matrix obtained by summing prefactor times the outer square of (wR',R) divided by 1+wR. Write its entries after adding flags as J_tt,J_tw,J_ww.

The profiled information J_tt−J_tw²/J_ww is strictly greater than flag information for w>0. The conditional derivative vectors cannot be collinear: the three-word block has R proportional to z while the six-word block has a nonzero z² term and z'>0. At w=0 no conditional information on t remains. At w=.9 as g approaches one, the local reciprocal information for g on this path is below 3.848 when w is known but above 4.887 when it is unknown. The latter is also a local asymptotic minimax lower bound with unknown baths by restricting to this path and varying w at slope −J_tw/J_ww in t, then applying 1495 C at interior points approaching the endpoint. This is not an exact global price with nuisance baths.

## Decision
Static re-encoding improves a particular statistic without increasing the complete experiment. Full records separate survival and irreversible pinching using the same electrons. Next determine whether time-dependent basis changes can surpass this equivalence or whether the static experiment dominates despite unobserved event times. Priority, hardware and all gates remain open.
