# Hidden signs in a finite experiment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [local bound](../phase-2896-shared-pilots/LAW.md), [adaptive test](../phase-2894-adaptive-affinity/LAW.md), [effects](../phase-2887-null-routing/LAW.md). Parameters selected exploratorily. Priority open.

## HP2897A · CONDITIONAL · Interface
Use AA2894A with 80000 signal copies and 20000 pilots, trace cap τ=.195, common unknown survival in [.99,1], classical feedback and joint decoding. Require uniform joint TV error δ for every deterministic product input string. The simulator receives no source labels. No coherent cross-copy operations.

## HP2897B · PROVED · Private signs
Put p=.18, h=.992, k=.84227608551, A=2.60289, d=.002. World w=±1 has u=1−wdk and survival hu. Independently mark each input by a fair sign s. Use density diag(1−q,q)+cP/2 with q=p+wd/u and c=wsdA/u for the transverse Pauli P of NR2887A. Both survivals are legal and 4q(1−q)>c² by substitution. Appending all marks to the evaluator's record preserves the error bound by averaging conditional TV. The controller never sees them.

## HP2897C · PROVED · One step
Refine each click effect spectrally, sampling its rank-one terms with probability eigenvalue/τ and padding by sure null. For continuous outcomes use densities against trace measure. The selected projector with first diagonal z clicks with probability r(f+wdg), where r=τh, f=p+(1−2p)z and g=1−2z−kf+sA tr(projector P)/2. The last trace divided by two has magnitude at most √(z(1−z)). Set C equal to the larger endpoint value of (1−2z−kf)²/[f(1−rf)]. Then

    E_s g² ≤ (1−2z−kf)²+A²z(1−z) ≤ C f(1−rf).

For the second inequality the residual R has nonnegative quadratic Bernstein coefficients R(0), 2R(.5)−(R(0)+R(1))/2, R(1), checked exactly below.

## HP2897D · PROVED · Feedback
Since g²≤2 E_s g² and rf<1/2, squared relative changes of both bit probabilities are at most J=2d²C/p<1. For baseline mass b and change ±a the affinity loss b−√(b²−a²) is at most a²/[b(1+√(1−J))]. Summing and averaging gives loss at most d²rC/(1+√(1−J)). Reveal each mark to the analyst immediately after use. At any common augmented history the next unused mark is fresh in both worlds. Thus backward induction multiplies the signal lower factors and the pilot affinities of Bernoulli r(1±dk), irrespective of order. Pad unused resources. Common decoding cannot lower affinity by Cauchy–Schwarz.

## HP2897E · PROVED · Target
Swap single labels on negative marks. NR2887A gives nominal masses .1501q, .205−.0349q and (.795−.1152q ± wdA√.00095/u)/2. The leakage perturbation of double is at most (2·.79+.19)·10⁻⁹+10⁻¹⁸ by determinant expansion, vacuum adds at most 2·10⁻⁹ in absolute trace variation and singles add at most 10⁻⁹. Hence 4·10⁻⁹ covers rounding too. Dropping tags gives independent averaged targets. Apply AA2894C–D to four cells, clipping the square root likelihood ratio to [1/4,4]. If L bounds history affinity below, H bounds target affinity above and T bounds the two fourth-moment tails, δ≥4(L−H−T)/15.

## HP2897F · NUMERICAL · Certificate
[Exact arithmetic](checks/control.py) uses directed integer roots and powers at scale 10²⁴. [Output](experiments/control.txt) certifies δ>.000632542, improving the earlier .00038466 certificate. The upper endpoint printed for the lower bound brackets only the computed witness.

## HP2897G · OPEN · Scope
This leaves .003845 undecided. The marks require uniformity over varying inputs. The result does not certify a physical advantage or settle continuous inversion.
