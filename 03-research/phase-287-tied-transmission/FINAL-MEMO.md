# CLOSED · Inference through unbalanced phase-bearing paths

## Record check

[286-1](../phase-286-loss-balancing/FINAL-MEMO.md) reopens by abandoning scalar correction. Use [LPR1–2](../phase-285-lossy-router/FINAL-MEMO.md), [EMR3](../phase-283-packet-emission/FINAL-MEMO.md) and [CRP1–2](../phase-281-contrast-robustness/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN. After the stationary test, extended to predetermined paths using the extra counts on more transmissive attempts.

## TIE1 · PROVED · Conditional selection cannot be treated as uniform

Use the same continuous integrated risk, random switching, predetermined drift and contrast paths as LPR2. Keep its .98 estimator, 42000 cutoff and 100000 attempts. At the single phase layer allow three intensity transmissions i,j,k independently in [η,1], η=.85, fixed before private choices but variable across attempts. They multiply the corresponding amplitudes by their positive square roots alongside the unknown phases. No replicas or access to loss outputs. Require vacuum on the packet line outside the prepared source, including extra router ports. This is more restrictive than EMR3. The separate receiver herald is independent with stationary m≥.51. Retain nondestructive total charge testing.

First use the ideal three-level diagonal filter, conditional on the separate herald. Put L=(i+j)/2, R=(j+k)/2, T=(i+k)/2. The three probe classes pass with probabilities L,R,(i+k+.6j)/2.6. Thus

    μ=.24 L+.20 R+.56(i+k+.6j)/2.6.

Retaining the original probe fractions after conditioning would be wrong unless these probabilities coincide. Instead use unnormalized moments, setting the mark to zero off success.

Let a,b,c denote the CRP1 contrasts times √(ij), √(jk), √(ik), respectively. The unnormalized odd score has precisely EBR2's U vectors evaluated at these attenuated contrasts: conjugation removes diagonal terms and every off-diagonal term acquires the product of two amplitude transmissions. At zero phase the unscaled second moment V of Y has the two edge terms multiplied by L,R. In EBR2's exchange term the second-pair numerator becomes T−c/2 and the cross numerators before division by two become T+c/2+.3j±√.15(a−b), by squaring the three filtered amplitudes. These are the formulas in [price](checks/tied.py).

## TIE2 · CONDITIONAL · A finite risk gap without equalization

Let p denote total acceptance divided by m for one fixed launch and phase pair. Besides ideal filtering include PSA3's preparation allowance and LPR2's .000239 common post-channel allowance. The actual vacuum packet response differs from the ideal diagonal amplitude by at most .000000135 in operator norm. Indeed in LPR1 the matched multiplier is now a convex combination of complex numbers of modulus at most one. The same twice-wrong-weight bound holds. The EMR2 band compression uses the same orthogonality, with the additional amplitude deficit 10⁻⁷. With one electron and vacuum elsewhere the one-charge substate therefore changes by at most .00000027 in trace norm including any reference. This argument would fail for thermal injection.

Preparation changes pass probability by at most .56·.0003·.15 using the spectral range of the diagonal success effect. Thus |p−μ|≤δ=.000026. Use E for the squared Frobenius bound in the check on the difference of the .98 linear response and μ times identity. It allows .00006 entrywise for rounding and cosines exactly as in CRP1 since attenuated contrasts do not exceed one.

Integrate first over the untruncated Gaussian arms. Write B for the mean squared norm of the unnormalized expected signed score minus pθ. Then

    √B ≤ √(2v E)+.00012 μ,    unnormalized second moment ≤ 4·.98² (V+.005).

For the first inequality the trigonometric remainder costs .000024 by CRP1. The filter commutes with the phase plate, so the signed difference of the two filtered preparation errors is traceless for each setting, with trace norm bounded as in PSA3 by contraction. The common measurement error similarly acts on a switched difference of subnormalized states. Together they cost at most 3.2·.049·.000407. The vacuum response perturbation costs at most 9.2·.00000027 by the norm of the signed marks. Replacing μθ by pθ costs δ√(4v)<δ·.035. The check sums these terms. For the second inequality use CRP1's .002 moment allowance and at most 5.2(.000239+.56·.0003+.00000027) for the additional errors, counting failure as zero.

The following two affine bounds hold jointly:

    B ≤ .0000421 η μ + .000105(μ−η),
    V+.005 ≤ 2.059 μ + .28(μ−η).

To prove them, lift the box to coordinates i,j,k,a,b,c. Randomly round each transmission independently to η or one preserving its mean. At a rounded vertex allow each attenuated contrast from its CRP1 minimum times the geometric mean (rounded down to .92195 on mixed edges) to the arithmetic mean. The expected lower endpoints lie below the true values by concavity of the geometric mean. Expected upper endpoints dominate by arithmetic-geometric mean. Interpolate each edge separately to obtain all six coordinates in expectation. The squared RMS bound is convex, being the square of a nonnegative sum of a norm of absolute affine entries with positive padding and a linear term. V is affine. The check covers all 64 vertices and uses .006μ≥.005.

**Pooling across unequal launches.** Write n=100000, x for average μ, r=δ/η, K for accepted count and I_l for the flag of launch l. Given phases, other flags have total expectation at least M=mnx(1−r)−1. For their sum J the generating function on [0,1] is bounded by exp(−M(1−t)) by independence. Integrating with weights 1 and 1−t bounds E[1/(1+J)] by 1/M and E[1/((1+J)(2+J))] by 1/M². Hence expected weights I_l/K and I_l/K² on sufficient success are bounded by mμ_l(1+r) times 1/M and (42001/42000)/M² respectively.

Use LPR2's conditional Jensen and independent variance argument, dividing both unnormalized moment bounds conservatively by (1−r)²μ_l² (for the second moment one power suffices). All factors from r, removing one launch and the cutoff are covered by 1.0003. Using μ_l≥η in the excess terms and z=4·.98²/51000 gives risk before shortage and truncation at most

    1.0003 [ .0000421 η/x + .000105(x−η)/(η x)
            + z(2.059/x + .28(x−η)/(η x²)) ].

This is largest at η: subtract the value there and bound 1/x by 1/η in the positive excess coefficient after factoring (x−η)/x. The check verifies negativity even dropping the favorable bias term. Add the same shortage and prior normalization as LPR2. The [receipt](experiments/tied.txt) gives upper risk .000224633 rad². The equal .85 vacuum corner is allowed, retaining the LPR2 separable floor .000224886 rad². This is a worst-nuisance integrated comparison, not pointwise dominance.

## OPEN

Extend the single-plate calculation to occupied packet inputs. Differential loss no longer commutes through the entire interferometer, so the vacuum substate argument needs replacement.
