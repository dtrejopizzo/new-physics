# CLOSED · One record for two complementary tasks

## Record check

[Search](bibliography/). DERIVED, priority OPEN. Use the full [GR1360](../phase-1360-global-reconstruction/FINAL-MEMO.md) model, notation, score sign tie rule and loss for c on [−1,1]. Fix 24000 oriented pilots and 76000 unknown launches, each with one fresh reference. No optimization claim.

## SE1361A · PROVED · Joint record

Measure total excitation H=N+J and the learned score T_V of [FA1357A](../phase-1357-finite-access-gap/FINAL-MEMO.md), with J the reference excitation taking values 0,2,4. H has the diagonal square-summable image domain. The score has the direct sum domain of square-summable block images. Every spectral projection of H selects whole finite score blocks, so diagonalizing inside each gives a joint sharp measurement with unchanged score law. Conversely a nonzero score link connects different N eigenspaces, so sharp N cannot be added for V nonzero (a joint effect is supported in each parent projection, forcing commuting marginals).

## SE1361B · PROVED · Cost of the shared radial channel

In the H marginal only, we may compute with independent N and uniform J since the pre-rotation input is a product and both number distributions are rotation invariant. Put R=J−2, d=8/3, g(y)=y²−11y+25/2. Average (g(H−2)−d)/4 to form Q. The numerator is

g(N)+(2N−11)R+(R²−d).

These three terms have zero pairwise covariance by independence and symmetry. Thus E Q=t=c² and its variance v is GR1360A with l=76000 and the following added inside the numerator

d [4(s+s²+4t)+1]+32/9,

since E N=s=5/2, Var N=s+s²+4t and Var R²=32/9. This accounts for the price of erasing the reference label.

## SE1361C · PROVED · Dependence-safe reconstruction

Use b=√clip(Q,0,1) with sign from the average score. Let I indicate sign error, E I≤P from GR1360B with the present pilot and unknown counts. The excess over radial loss is 4√t E[bI]. Cauchy–Schwarz bounds it by 4√(tP(t+√(t²+v))/2). Alternatively on Q>t concavity yields 4√t b≤4t+2(Q−t), while elsewhere 4√t b≤4t. For event A={I=1,Q>t} with probability a,

E[(Q−t)1_A] ≤ √(va(1−a)) ≤ √(vh(1−h)),  h=min(P,1/2),

by centering the indicator. Hence use the lesser of the first bound and 4tP+2√(vh(1−h)). Add min(√v,v/t) with the quotient omitted at zero. This argument works for any coupling of the two marginal records.

The [certificate](checks/local.py) inherits GR1360C outward cell arithmetic and overflow control, with the increasing correction evaluated at the right endpoint and h(1−h) increasing up to one half. The score and H jointly undergo the same signal cutoff through 220. [Replay](experiments/local.txt) gives risk below 0.045118 uniformly. During development a loose first bound exceeded 0.055 near zero. The final calculation includes the unit term from the nonzero mean of 2N−11 and both dependent-loss bounds. This improves a guaranteed ceiling only. Neither matched minimax advantage nor device realizability follows.

## OPEN

Determine what information remains inside each excitation block beyond the score label, particularly whether reference coherence at gap four permits radial estimation with less noise than H alone. Keep calibration priced.
