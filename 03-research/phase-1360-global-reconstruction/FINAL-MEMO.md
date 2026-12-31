# CLOSED · Number magnitude and coherent sign on the full interval

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Keep the [FA1357](../phase-1357-finite-access-gap/FINAL-MEMO.md) centered orbital Gaussian with covariance 3I+2cJ, independent full rotations shared with each fresh reference and the entire unknown stationary reference family. Here −1≤c≤1, z is the two-entry upper gap-two coherence vector, 1/256≤x=‖z‖²≤9/1024. Alignment and measurements are ideal. Allocation was selected after comparing bounds, not physical observations.

Use m=27000 oriented pilots at c=1 to learn V by DR1355A, n=34000 unknowns to measure the invariant score T_V of FA1357A and l=39000 independent unknowns to measure oscillator number N. Each launch is charged one signal and one fresh reference even when the latter is discarded. Return the sign of the score average times the square root of the clipped radial estimate below, with ties assigned positive. This is an estimator of c, not of the unscaled covariance 2c.

## GR1360A · PROVED · Magnitude without a reference

Write t=c² and s=5/2. Number measurement is unchanged by rotation. The vacuum displacement intensity I is distributed as ((s+2c)G₁²+(s−2c)G₂²)/2 for independent standard normals. Conditional number is Poisson of mean I by the coherent state expansion. Hence factorial moments f_j equal E I^j. Expanding the moment generating function ((1−su)²−4tu²)^(−1/2) gives

f₁=s,  f₂=2s²+4t,  f₃=6s³+36st,  f₄=24s⁴+288s²t+144t².

Let Q average (N(N−1)−10N+25/2)/4. It has expectation t. Expanding the square in falling factorials gives variance

v=(f₄−16f₃+87f₂−150s+625/4−16t²)/(16l).

For b=√clip(Q,0,1) we have E(b−√t)²≤min(√v,v/t), omitting the quotient at zero. Indeed clipping contracts error and the root difference is bounded both by the square root of the absolute argument error and by that error divided by √t. Also E b²≤E max(Q,0)≤(t+√(t²+v))/2.

## GR1360B · PROVED · A finite fourth moment certificate for sign

Use real inner products on complex vectors. For analysis only put e=z/√x, δ=(V−z)/√x, W=e+δ and L=⟨e,δ⟩. Write p=57/4 and q=33p/128. The pilot statistic X of [DR1355](../phase-1355-direct-reconstruction/FINAL-MEMO.md) has mean z, second norm moment ≤p and second moment in any real unit direction ≤q. Moreover E‖X−z‖⁴≤45000: its norm is at most √2 times the squared Gaussian radius divided by four, and the squared radius is dominated by 11 times a unit exponential. Apply (u+v)⁴≤8(u⁴+v⁴) and ‖z‖≤1.

Use x₀=1/256 in the following upper bounds. Set

v₂=p/(mx₀),  L₂=q/(mx₀),  v₄=(3p²+45000/m)/(mx₀)²,  L₄=(3q²+45000/m)/(mx₀)².

These bound E‖δ‖², E L², E‖δ‖⁴, E L⁴ respectively. In the fourth expansion of the squared norm squared of a sum of centered independent vectors only a single index four times or paired indices survive, and each of the three pairings costs at most the product of second moments by Cauchy–Schwarz. Expanding (1+2L+‖δ‖²)² yields

E‖W‖⁴ ≤ w₄=(1+v₂)²+4L₂+4√(L₂v₄)+v₄.

Normalize the sign sample average by the positive factor D x, D=48/37. This need not be known by the receiver. Call the normalized average Y. Conditionally on V it has mean c(1+L). For one normalized observation the variance is ≤r‖W‖²/x, r=(1+t/4)/D, since the second-moment calculation of FA1357A uses (8+36/32)/37<1/4 as relative coefficient of t.

For a unit vector w the operator T_w/D restricted to a total excitation block j is a three-site path or a truncation thereof. Each link is bounded by (j+2)|w_i|/4 from the ladder coefficients, so the spectral norm is ≤(j+2)/4 by the two-link eigenvalue formula. Its mean has absolute value ≤1. Hence the centered fourth moment is ≤E[(N+7)⁴]/64: j≤N+4 on the input number basis and (N+6)/4+1≤(N+7)/√8 for N≥1; at N=0 use the sharper mean bound ‖z‖≤3/32. Here the comparison is by blockwise scalar bounds, without commuting N through the score. By f_j≤j!(9/2)^j for j≤4 from the exponential domination, this moment is below 1200. Scaling gives a conditional fourth central bound 1200‖W‖⁴/x².

Write A=Y−c(1+L), B=cL. The centered independent sample formula gives

E A²≤a₂=r(1+v₂)/(nx₀),
E A⁴≤a₄=(3r²+1200/n)w₄/(nx₀)²,
E B⁴≤b₄=t²L₄.

Conditional centering kills E AB³. The mixed second moments obey E A²B²≤tr√(L₄w₄)/(nx₀), where tr denotes the product t times r. For the remaining odd term the conditional third moment of a centered average is the individual third moment divided by n². Bound that individual moment by the geometric mean of the variance and fourth moment. Hölder then gives

|E A³B|≤(b₄ w₄³)^(1/4) √(1200r)/(n² x₀^(3/2)).

Thus E(Y−c)⁴ is bounded by E₄ equal to a₄+b₄ plus six times the mixed second bound and four times the odd bound. Since E Y=c with variance ≤a₂+tL₂, wrong sign probability is at most

P=min(1,(a₂+tL₂)/(a₂+tL₂+t), E₄/t²)

for t>0 by the one-sided variance inequality (apply Markov to a squared shifted centered variable with shift variance/√t) and fourth-moment Markov. Use P=1 at zero.

## GR1360C · PROVED · Uniform risk including excitation cutoff

Independence of the radial batch gives exact loss decomposition E(b−√t)²+4√t E b Pr(wrong sign). Thus an upper bound is

min(√v,v/t) + 4√(t(t+√(t²+v))/2) P.

The [certificate](checks/local.py) covers the whole interval by 4000 rational cells in t. For each cell use its upper endpoint for positive increasing numerator terms and its lower endpoint for subtracted moments and the t in probability denominators, exploiting monotonicity of V/(V+t) in V. The first cell uses the root variance bound. Integer square roots rounded up enclose every radical. This is not point sampling. The largest enclosure occurs on cell 91 counting from zero. The 35000,35000,30000 exploratory split at 1000 cells had ceiling 50397 parts per million; the recorded allocation improves this bound without proving allocation optimality.

Apply the [SR1358C](../phase-1358-sparse-reference/FINAL-MEMO.md) number cutoff through level 220 to all signal oscillators including pilots. The same exponential number bound holds at |c|=1. Abort to zero on overflow, compressing the POVM on success. The risk increment is at most 4√p_over+p_over for p_over=10·100000·(5/6)^221. The [output](experiments/local.txt) certifies total squared risk below 0.047596. This is an improvement of the analytical upper bound over 0.123 in DR1355B under the common ideal assumptions. It is not a measured ratio between receivers.

## GR1360D · NO-GO · Magnitude alone and unresolved comparison

Even exact number histograms with independently measured reference energies have identical laws at ±1, so their minimax signed risk is one by averaging endpoint losses. Conversely the sign-only endpoint rule has risk one at zero. The joint bound below 0.048 uses both kinds of information. The [MC1359C](../phase-1359-magnitude-conditioning/FINAL-MEMO.md) full-interval reference-first floor above 0.000565 is still far below this upper bound. These inequalities do not prove a global coherent separation.

## OPEN

Use a joint record to avoid spending 39000 separate launches on magnitude. The score commutes with total excitation, but its conditional radial noise must be priced without assuming independent sign and magnitude errors. Physical readout, drift, priority and all grand gates remain open.
