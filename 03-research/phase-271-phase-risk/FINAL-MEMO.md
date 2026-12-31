# CLOSED · Finite minimax separation for two relative phases

## Record check

[270-1](../phase-270-continuous-phases/FINAL-MEMO.md) reopens by charging for phase calibration and estimating a vector on a region. [Search](bibliography/). Priority OPEN.

## Experiment

Keep CPH1–2's packet code and single-use access restrictions. A classical switch selects bypass or sensing before each launch. Effective phase vectors are b and a=b+θ in the Euclidean zero-sum plane. Both independently range over the closed radius R=.11 rad disk. Estimate θ under squared Euclidean loss. The offset b is unknown and constant within a run. Without bypass a=0 and opposite b of length R yield identical laws and opposite targets. Averaging the two squared errors forces worst risk at least R² even with a reference.

The stationary symmetric channel has unknown physical contrast triple c with mean C≥.8 and |c_ij−C|≤ε for ε=0 or .005. Each contrast is at most one. The isotropic .8 channel exists by ERP1. Independent herald probability m≥.51 is unknown and input independent. Erasures return no parameter information. No additional setting bias. These are balanced-channel classes, excluding CAT2. Trust switch, gates, reference storage and readout. Allow adaptive classical settings, fresh independent probes and single-output measurements. No coherent paths between switch positions or collective processing of outputs. Count all 100000 attempts.

## FPR1 · PROVED · Lower risk without a reference

Restrict to known m=.51, all contrasts c₀=.8, a=θ/2 and b=−θ/2. Take independent coordinates in any orthonormal plane basis with density cos²(πx/(2h))/h on [−h,h], h=√2 R. The square fits the submodel. Conditional on each history, either switch choice gives Fisher trace ≤m c₀²/2 by CPH1 and the factor 1/2 on phase derivatives. Conditional scores have mean zero, so traces add even for adaptive choices.

Let Z be the gradient in θ of the joint log density including prior. Each prior coordinate contributes π²/h² by differentiating the cosine density and integrating sine squared. Its cross term with the observation score vanishes. Integration by parts gives E[(estimate−θ)·Z]=2 because the prior vanishes at the endpoints. One may project estimates onto the target disk first. Conditional densities relative to the POVM trace measures are bounded away from zero on pass by 1−c₀, with bounded derivatives, justifying differentiation for the finite history. Cauchy thus lower bounds worst risk for every unassisted strategy by

    4/(100000 m c₀²/2 + π²/R²) > .000233284 rad².

The minimum on the larger nuisance class cannot be smaller. No unbiasedness assumption is needed.

## FPR2 · PROVED · Constructive assisted upper risk

Use the first 50000 passes. On shortage report zero. The shortage probability is ≤exp(−20) by the bounded log moment argument in CAT2 (range one). Marks remain independent conditional on the herald sequence.

For k=2000 bypass passes sample a uniform edge, use its CPH3 extremum probe and record its signed result. The sample mean has expectation μ=Σ c_ij cos(b_i−b_j)/3. Since Σ_{i<j}(b_i−b_j)²=3||b||², C−R²/2≤μ≤C. Add R²/4 to the mean to get D and use Ĉ=max(c₀,D). Before clipping, absolute bias is ≤R²/4 and variance ≤v=[1−(c₀−R²/2)²]/k.

For n=24000 passes per switch position use CPH2 with independent fair decoder signs. For label i record the centered basis vector e_i−1/3·1 times 3/2 and the decoder sign oriented for positive gradient (minus for H+i(I−H)). Squared norm is 3/2. Averaging opposite signs cancels the cosine terms exactly, leaving at phase x the vector

    F(x)=Σ_{i<j} c_ij sin(x_i−x_j)(e_i−e_j)/3.

On the plane Σ (e_i−e_j)(e_i−e_j)ᵀ/3=I over unordered pairs. Replacing sine by its argument times sinc, each weight differs from C by at most η=ε+R²/3 since |1−sinc t|≤t²/6 and |t|≤√2 R. Hence ||F(x)−Cx||≤ηR by the quadratic form bounds.

Divide the difference of sensing and bypass vector means by Ĉ. Conditional on calibration the noise is centered with total variance at most 3/(n c₀²). Put E=F(a)−F(b)−Cθ, so ||E||≤2ηR. With t=D−C and s=Ĉ−C, s lies between zero and t. Convexity gives

    ||E−sθ||² ≤ max(||E||²,||E−tθ||²) ≤ ||E||²+||E−tθ||².

The second term on the right has expectation at most 4R²[v+(η+R²/4)²] by centering t. Thus including shortage the uniform risk is at most

    [3/n+4R²(η²+v+(η+R²/4)²)]/c₀² + 4R² exp(−20).

The [check](checks/risk.py) uses π²<10 and a positive series for the exponential. The [receipt](experiments/risk.txt) gives upper bounds .000214288 and .000226457 rad² respectively. Both are strictly below FPR1. A preliminary estimate omitted the extra η² from clipping. It is withdrawn because clipping need not reduce error relative to a shifted target. A direct triangle bound also failed the proposed margin. The convexity correction above supersedes both.

## OPEN

Can an estimator adapted to unequal individual contrasts handle CAT2? Time-varying offsets and the physical cost of the switch and coherent reference remain separate gaps.
