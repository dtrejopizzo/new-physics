# CLOSED · A nonlinear ceiling with one detailed arm
## Record check
[Coverage](bibliography/). Reopen [1732 C](../phase-1732-coincidence-limit/FINAL-MEMO.md) beyond linear statistics. The exact Walsh estimate replaces a possible normal approximation. The 1732 D independence mistake is corrected in place with historical text preserved. Priority OPEN.

## FS1733A · PROVED · A sign-blind refinement
Use the aligned g-pair bank of [1730 A](../phase-1730-aligned-bank/FINAL-MEMO.md) at zero. For the x derivative retain the two plus X totals P and the entire minus Y occupation word after frequency mixing. Denote the resulting scalar Fisher information by I_x. Define I_y by interchanging both arms and axes. These are axis-specific projections of the joint scores. Their sum need not bound the trace of unrestricted joint processing.

The plus totals permit omitting the plus Fourier transform. For y=0 in parameter space, the common X spin input is diagonal. Measure the pre-Fourier plus word, keeping only P. As in [1731 B](../phase-1731-resolved-words/FINAL-MEMO.md), the conditional minus input is diagonal in its X occupations. Unlike the doubles-only calculation, now keep the actual Y analyzer. The two X signs u,t on a split pair have central probabilities 2/8 for each equal combination and 1/8 for each unequal combination. The two unsplit words have probability 1/8 each. In this classical input table the score for x is u+t on a split and zero otherwise. Write m for the number of splits and U,T for the sums of the plus and minus signs on splits. U is known from P.

Given m,P,T the minus X occupation word is uniform over arrangements of its site types: the counts of minus doubles and vacancies are determined by m and P, and the counts of the two single signs by m,T. Pair exchangeability acts transitively on all such arrangements even away from zero along the x family. Thus no parameter dependence remains in that kernel. Applying Pauli Y to every minus spin swaps the X signs up to phases and preserves the measured Y occupations after any common spin-independent spatial interferometer. Consequently m,P,|T| suffice to simulate the requested marginal by a parameter-independent kernel. The lost Fisher information relative to the original 2g is at least
    E Var(T | m,P,|T|).
This follows by differentiating the finite law: the original score U+T is conditioned on the simulated record. Granting the refinement can only decrease the missing variance. At zero m is binomial with parameters g,3/4. Given m the unsplit placement counts in P are independent of the split signs, so conditioning on P amounts to conditioning on U for predicting T.

## FS1733B · PROVED · Uniform bound without a normal limit
Fix m≥1. The pairs of signs are independent across splits with fair margins and correlation ρ=1/3. Use expectation E₀ for independent fair strings on both sides. Define K_j(U) to be the sum of all products of j distinct plus signs divided by √binom(m,j). These functions depend only on U by symmetry and are orthonormal by independence. Define the minus versions identically. Expanding Π_i(1+ρu_i t_i) and averaging at fixed U,T gives the density of the two sums relative to E₀:
    L=Σ_{j=0}^m ρ^j K_j(U) K_j(T).
Indeed each subset product has conditional mean K_j/√binom(m,j). Write L=E+O for its even and odd parts in T, with E strictly positive and |O|≤E. The folded posterior mean of T evaluated at (U,|T|) is T O/E. Its second moment divided by m is
    E₀[(T²/m) O²/E].
Use weighted probability dν=(T²/m)dP₀. Pointwise O²/E≤O²+(1−E)_+ because for E<1 the excess is at most E(1−E). Under ν the even density still averages to one by orthogonality in U. Hence the fraction retained is at most
    E_ν O² + ½ √(E_ν (E−1)²).

Multiplication by T sends K_j to adjacent K_{j−1},K_{j+1} with coefficients √(j(m−j+1)) and √((j+1)(m−j)), respectively, by removing or adjoining one index, dropping absent endpoints. Therefore E₀[T² K_j(T)²]/m=1+2j(m−j)/m≤1+2j. Cross terms vanish on the U side. Summing the infinite majorants (1+2j)/9^j over odd j and over positive even j gives 549/1600 and 101/1600 respectively. It follows that
    E Var(T|U,|T|,m) ≥ m (1−549/1600−√101/80).
The zero-split case contributes zero.

## FS1733C · PROVED · Application and limitation
Average B using E m=3g/4. The arm-exchanged argument for y is identical (negating the second input arm swaps splitter outputs without changing input density). Therefore
    (I_x+I_y)/(2g) ≤ 2−(3/4)(1−549/1600−√101/80) < 1.601562.
This applies to arbitrary nonlinear analysis of each specified marginal, including all doubles and the complete opposite spin pattern. For the independent equal-channel b-only loader of [1724 A](../phase-1724-signal-comparison/FINAL-MEMO.md) the bound persists: the word has already been pinched, and conditional count transitions are independent with common rates. The degraded totals for a coordinate group depend only on its original total, by convolution of the occupied and empty transition laws. Thus each degraded marginal is a postprocessing of the corresponding ideal marginal. Unknown nuisance can only reduce efficient information. The ceiling is below the [1711 E](../phase-1711-joint-charge-code/FINAL-MEMO.md) interacting benchmark at 100000 inputs under its stated assumptions.

The proof does not apply to the full pair of detailed records. In particular observing the resolved plus frequencies prevents replacing that interferometer by a pre-mixing X measurement. Nor does a bound on the two projected scores bound a single joint nonlinear estimator using both words. No extension to arbitrary passive encoders or arbitrary correlated loader noise is asserted.

## FS1733D · NUMERICAL · Independent checks
[Replay](experiments/local.txt) enumerates the exact folded law recursively through 40 splits, verifies the series bounds using rational arithmetic and integer square roots, and checks the minus occupation moments used to correct 1732 D. That correction uses within-spin independence across sites only and leaves the 4/27 limit unchanged. OPEN — isolate the contribution requiring frequency resolution on both arms and bound its scaling. All pillars remain open.
