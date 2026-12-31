# CLOSED · Coincidences carry information beyond the four totals
## Record check
[Coverage](bibliography/). Reopen [1730 B](../phase-1730-aligned-bank/FINAL-MEMO.md) for the aligned word law. The cross-arm statistic and moment bound were chosen after the four-input enumeration. Priority OPEN.

## RW1731A · PROVED · Exact coarse score
Keep g pairs, n=2g, perfect reception and the common disk displacement at zero. Label the plus arm's X imbalance U and the minus arm's Y imbalance V. All four coordinate totals commute with the last Fourier layers, so their law is the convolution of g independent [1713 B](../phase-1713-passive-interleaving/FINAL-MEMO.md) outcomes. A split has probability 3/16 and derivatives (s,t)/4 at signs s,t. Same-arm doubles have stationary mass 1/8 each. Hence the sum score (4U/3,4V/3) is already measurable in the totals. Its Fisher trace is 8g/3. For the complete score the conditional expectation given totals is this coarse score by differentiation of finite sums. Null outcomes have zero first derivative.

## RW1731B · PROVED · A surviving cross-arm statistic
Let D count frequencies with both minus spin outputs occupied. Then U(D−g/4) is a statistic of the resolved word. To compute its marginal with U, omit the plus Fourier layer since it preserves U. On the minus arm change from Y to X basis at every output: this leaves double occupation invariant and commutes with the common Fourier transform. For the x derivative take y=0. Measure the plus spins in X before the Fourier stage. Conditional minus inputs are diagonal in X occupations: the input mixture is diagonal in that basis, the arm splitter preserves each spin number and, given the plus word and original spin numbers, the minus word is fixed. Thus one can average over classical input words before minus mixing.

Write u for the single-pair plus imbalance and a,b for the two minus occupation indicators in X. The rows below give eight times the mass and x derivative. Equal input spins split by exclusion. Opposite spins give four equiprobable placements by the balanced splitter.

|u|a|b|8p|8p'|
|---|---|---|---|---|
|1|1|0|2|4|
|−1|0|1|2|−4|
|1|0|1|1|0|
|−1|1|0|1|0|
|0|1|1|1|0|
|0|0|0|1|0|

Let A=Σa, B=Σb. Conditional on the input words, the two spins evolve independently as fixed Slater determinants on disjoint modes. Every frequency has occupation means A/g,B/g by Fourier flatness. Thus E[D|words]=AB/g. Distinct double indicators have nonpositive covariance: for each spin the two-point occupation is the product of means minus the squared off-diagonal covariance by the two-row Gram determinant, and the two spin factors multiply. Consequently Var(D|words)≤g/4.

Let R be the full x score minus 4U/3. Then
    E[R U(D−g/4)] = −(g−1)/12.
Indeed on the input table use the residual functional L(f)=∂_x E f−(4/3)E[uf] at zero. Direct substitution gives L(1)=L(u)=L(ab)=L(uab)=L(ua)=L(ub)=0, L(a)=1/3 and L(b)=−1/3. For g independent rows the total residual functional is the sum with L applied on one factor. In UAB only terms with distinct a and b sites and u on one of these sites remain. Each ordered pair contributes L(a)E[ub]+L(b)E[ua]=−1/12 since E[ua]=1/8 and E[ub]=−1/8. Divide by g. This argument differentiates only the marginal statistic and does not assume a classical model for all interfering outputs.

## RW1731C · PROVED · Quantitative strictness for all g≥2
By independence and centering,
    E[U²(A−g/2)²] = 3g/16 + 7g(g−1)/32 ≤ 7g²/32,
and similarly for B. The diagonal fourth moment is 3/16 because a is binary. The two-site coefficient is (3/4)(1/4)+2(1/8)². Since |AB/g−g/4|≤|A−g/2|+|B−g/2|, the conditional variance bound gives
    E[U²(D−g/4)²] ≤ (g/4)(3g/4)+4(7g²/32)=17g²/16.
Cauchy now gives E R²≥(1−1/g)²/153. Interchanging arms and interchanging X,Y gives the same argument for y: the input arm sign change swaps Hadamard outputs and the two input spins have identical laws. Thus
    Tr J_full ≥ 8g/3 + 2(1−1/g)²/153.
This witness certifies a nonvanishing total increment at arbitrary dispersion, but the certified increment divided by n goes to zero. It does not give an upper bound on the actual increment.

## RW1731D · NUMERICAL · Exact four-input calculation
[Replay](experiments/local.txt) rotates X,Y to Z,X and enumerates all 70 four-row words. For each computational input string the amplitude is a four-row determinant. The first and second Hadamards contribute squared denominator 4 per column, each minus row another 2. Including central input weight 1/16 gives the denominator 8⁴ times 2 to the minus count. Derivatives insert the sum of Z eigenvalues or a single bit flip on either input matrix index (one sum over sites). For totals (2,0,1,1) the resolved x scores include 2 and 16/5 instead of their common coarse value 8/3. The full trace is 163/30 versus 16/3, a gain of 1/10 per four inputs. The independent moment replay checks g=2 through 5.

OPEN — decide whether the full increment can be extensive and bound it under matched finite capture. The four-input trace per input 163/120 remains below the interacting target even before loss. No pillar closure.
