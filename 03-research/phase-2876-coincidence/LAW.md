# Reading an invisible slope from coincidences
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2875](../phase-2875-short-sea/LAW.md), [source](../phase-2777-source-geometry/LAW.md). Reopen 2875-7 by holding the final basis fixed.

## FC2876A · CONDITIONAL · Contract
Keep SS2875A on the open unit interval I, with positive-band orthonormal U,W and f±=(U±iW)/√2. Use smooth compactly supported rows with KK*≤.8I, vacuum completion and no further basis change. Count both occupations. Draw the endpoint afresh with weights (1±y)/2. Only this continuous mixture coordinate is unknown in the Fisher calculation.

## FC2876B · PROVED · Necessary and sufficient test
With both marginal slopes Y11=Y22=0, write m_i=Cii. In order 11,10,01,00 the law is

    (b,m1−b,m2−b,1−m1−m2+b) + y β (1,−1,−1,1),
    β = −2 Re(A12 conjugate(Y12)).

This follows from SS2875B by expanding the adjugate. Thus vacuum is blind and the sea identifies the entire interval exactly at population level iff β≠0. All cells are then positive for |y|<1 by endpoint nonnegativity. Classical Fisher information is β² times the sum of reciprocal cell probabilities, at least 16β² by Cauchy. Independent draws with the same marginals have zero slope. Correlated classical draws can simulate this single setting.

## FC2876C · PROVED · Smooth construction
The map r↦(rU,rW) on smooth test rows supported inside I is onto over the complex numbers. Otherwise a nonzero linear combination vanishes distributionally there and hence everywhere by analyticity (compact spectral support makes the Fourier integral entire), contradicting orthogonality. Take rows R,D mapping to (1,0),(0,1) and a unit test row g in the common kernel, which has finite codimension. For the sharp negative-frequency projector F, H=gFg*>0 since the Fourier transform of a compactly supported nonzero function cannot vanish on a half-line.

Use rows c(R+t g), c(D+i t g) for t=−1,0,1 with common c>0 chosen so c²[(‖R‖+1)²+(‖D‖+1)²]≤.8. This bounds the operator norm squared by the row norm sum. Vacuum ports with coefficient matrix (.8I−KK*)^(1/2) complete the rows before uniform loss (divide the completed rows by √.8 to get an isometry of the row space). All derivatives have finite norm, without any specified common hardware cap.

## FC2876D · PROVED · Noncancellation
The captured vectors are c(1,±i)/√2. Thus Y12=−ic²/2 and β=c² Im A12. Since A12 has quadratic coefficient −ic²H, the second difference of β is −2c⁴H. At least one fixed setting has |β|≥c⁴H/2. This gives a strictly positive Fisher lower bound 4c⁸H² there. Even without knowing which setting wins, cycling equally through all three with setting logged gives mean information at least 4c⁸H²/3. There is no phase reference injected into the signal.

## FC2876E · PROVED · Calibration
For each setting use n independent shots each of known +, known − and target. Estimate coincidence means by frequencies, then form midpoint and half-difference estimates. The probability any of nine frequencies errs by more than ε is ≤18 exp(−2nε²) by the Bernoulli exponential bound (the centered log moment generating function has zero value and slope at zero and second derivative a tilted Bernoulli variance ≤1/4, then optimize the exponential Markov bound). Select largest absolute estimated half-difference B. On simultaneous coverage B≥c⁴H/2−ε. Divide the corresponding target minus estimated midpoint by the signed estimated slope and clip to [−1,1]. Error is ≤3ε/B by substitution for B>0. At zero report the full interval. This pays 9n shots and needs stable endpoint preparation. No useful precision at 100000 shots follows without quantitative overlap.

## FC2876F · NO-GO · Free output basis
With arbitrary terminal passive mixing the midpoint SLD is achievable by occupation counting. The state and slope are block diagonal in number, so choose an SLD blockwise, diagonalize the single block with a two-mode unitary and leave the scalar sectors unchanged. In its eigenbasis each probability derivative equals its probability times the score eigenvalue. Conversely for any projective basis Cauchy applied to Re〈j|ρL|j〉 bounds its Fisher sum by tr ρL². Thus SS2875F excludes a gain after optimizing that basis. The fixed-basis gain cannot certify a resource advantage if rotations are free.

## FC2876G · OPEN · Cost
Which physically priced controls forbid that final rotation? Test invariance of the attainable row set under left unitaries before attributing operational value to the fixed count gain.
