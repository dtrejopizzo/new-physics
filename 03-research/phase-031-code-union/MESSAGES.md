# Seven messages without an internal excitation

## Record check

13 December 2026. Secondary falsification test, **chosen after inspecting the measurement**, as dated in [the design](DESIGN.md). Read the [brief](../../01-context/RESEARCH-BRIEF.md), [routes through 030-27](../../05-meta-and-planning/ROUTES-INDEX.md) including 026-20 and 027, [ZE1–ZE5](../../02-foundations/INTERNAL-RECORDS.md), [YD1–YD4](../phase-027-memory-witness/CUT.md), [three-message alternative](../phase-027-memory-witness/MOTION.md), [search record](bibliography/PRIORITY.md) and [US1–US3](SEVEN.md). Searches of the project, context, arXiv and journals covered single-measurement dimension witnesses, rank of a preparation matrix, shared randomness, a trace bound on guessing and correlated auxiliary systems. A rank test alone can be confounded by shared randomness. The trace proof applies conditionally on the common seed. This test uses a different alphabet and a fixed orbital receiver from the three-message task. No hardware or priority claim.

**CITED ZE3, YD1.** [Saha and Chaturvedi, preprint v4, pp. 4–5, (15)–(17)](../../00-references/electron-structure/1802.07215v4.pdf) cover the dimension bound in the identity task. [De Vicente, preprint v3, pp. 1–2](../../00-references/electron-structure/1809.02414v3.pdf) describes preparation and measurement with classical shared randomness. See the [catalog](../../00-references/electron-structure/) for versions, reading scope and the independent particle-physics questions. The targeted recheck also screened rank and null witnesses by abstract. It does not establish originality or current global particle limits.

## UM1 · PROVED · Test the total carrier at a specified cut

Give the source a fresh uniform secret $x\in\{1,\ldots,7\}$ and allow one preparation and one guess. Condition on all pre-existing classical randomness independent of x. If every dependence on x passes through a two-dimensional system, accompanied only by fixed, independent resources, all subsequent outcomes and random guesses pull back to a POVM $E_x$ on it. Since $0\le\rho_x\le I$,
$$
 S=\frac17\sum_x \operatorname{tr}(E_x\rho_x)
 \le\frac17\sum_x \operatorname{tr}E_x=\frac27 .
$$
Equality requires every nonzero effect to be supported in the unit eigenspace of its corresponding state. Sending just two perfectly distinguished messages and sacrificing the other five attains the bound. Averaging over the seed preserves it. State-dependent losses within a fixed receiver can be absorbed into its POVM if they get a guess. A distinguishable source vacuum at the input cut, prior shared entanglement or a second channel carrying emission time or a code label would change the hypothesis.

With independent replacement of the **entire report** by a draw from a fixed law with probability $1-\eta$, the score of any fixed assignment becomes $\eta S+(1-\eta)/7$. The replacement contributes $1/7$ for every normalized distribution of guesses since x is uniform. The adjusted ceiling is $(1+\eta)/7$ if that extra channel is mandatory for both descriptions. With no independent evidence of this restriction the applicable isolated ceiling remains $2/7$.

## UM2 · NUMERICAL · An orbital alternative at fixed spin

Keep **every spin and any spectator fixed**. For the first six messages send $(f+z g_i)/\sqrt{1+|z|^2+2\Re(z m_i)}$. Send $g_T$ for message 7. Use the original US3 table without any access to the code, and always guess the index of the reported bin. Guess 7 for every rejection, including a missed electron. The values were chosen on the model by approximately maximizing the separate bin probabilities and rounding z to hundredths before checking the exact overlaps. This does not establish an optimal preparation or an optimal measurement.

| Message | Alternative | z | Calculated probability of the assigned report |
|---:|---|---:|---:|
| 1 | delay | $.69+.20i$ | .2327782940 |
| 2 | delay | $-.65+.64i$ | .2028513256 |
| 3 | delay | $-.20-.70i$ | .2394103164 |
| 4 | translation | $.07+.81i$ | .2497885444 |
| 5 | translation | $-.67-.30i$ | .2468904981 |
| 6 | translation | $.57-.40i$ | .2602215083 |
| 7 | delay only | pure alternative | .6187995591 |

For each row the probability is the base entry plus its slope triple applied to $(|z|^2,\Re z,\Im z)/(1+|z|^2+2\Re(z m_i))$, or just the pure-alternative probability for the last row. A correct guess need not be the most frequent report of that preparation. [Code](checks/seven.py) and [output](experiments/seven.txt) evaluate an unrounded total of about 2.050740046. The US3 per-slope error, $|z|<1$, denominator above one, overlap error below $10^{-9}$ and direct pure-probability error from LR4 keep the numerical error in each probability below .00001. The independent uniform .0005 error is charged once in the average score.

| Additional retention | Nominal mean | Two-level ceiling with same channel | Remaining gap above this ceiling |
|---:|---:|---:|---:|
| 1 | .292962864 | .285714286 | >.00673 |
| .8 | .262941720 | .257142857 | >.00539 |

At .8 the score is below the ordinary $2/7$ ceiling. To exceed that ceiling even without adjusting the rival for erasure requires $\eta>1/(7S-1)$ in this protocol. Substituting the lower score bound shows that .955 suffices. This experiment uses other states, controls and losses than the two-sign discrimination in [Paper 02](../../04-papers/02-optimal-capture-modes/). [Interactive comparison](../../05-meta-and-planning/16-MESSAGES.html) uses the printed response matrix and uniform replacement. It also evaluates the fixed-input control.

## UM3 · CONDITIONAL · Falsification and attribution

At 4/5 retention independently certified on both models, preselect the ceiling plus .00265 as a threshold. Over 500,000 fresh independent uniformly randomized messages, the wrong tail under either the isolated benchmark or the lower orbital prediction is at most $\exp(-2\cdot500000\cdot.00265^2)<.0009$ by the [bounded-trial test](../phase-027-memory-witness/TEST.md). Keep all launches, conceal x from the decoder and record seven conditional frequencies for each preparation. Charge any extra state-preparation discrepancy separately. Repeat with an independently fixed opposite spin and with the same orbital state for all messages. In the latter control every label has the same law and success is $1/7$ by normalization. An apparent advantage there would require examining label leakage, trial order and apparatus memory.

The two-level null is intentionally violated by **motion** in UM2. The seven packets live in a three-dimensional orbital space. The measurement never probes an extra spin level. Thus the calculation predicts an apparent excess over the isolated-doublet limit even for the elementary model. This furnishes a quantitative counterexample to assigning that excess to microscopic constituents.

Even a much smaller unobserved record could matter. With unrestricted readout and enough auxiliary dimensions [YD2](../phase-027-memory-witness/CUT.md) gives the sharp support-leakage curve. Solving the increasing branch at $S=.292962864$ and $r=2/7$ gives
$$
 b=(\sqrt{(1-r)S}-\sqrt{r(1-S)})^2\simeq .00006388 .
$$
This is mean weight outside a rank-two subspace in a **different**, unrestricted model. It reproduces the score, with no claim that it reproduces the conditional frequency matrix. It is neither a measured defect nor a size of an electron. In a search for an internal anomaly all accessible orbital, temporal and environmental carriers would need independent bounds. Even after an unexplained violation of that joint model, [ZE2](../../02-foundations/INTERNAL-RECORDS.md) rules out attributing it to a constituent when the accessible instruments agree under an isometry. A microscopic alternative needs a prediction that differs, such as a specified momentum-transfer dependence after known electromagnetic effects are included.
