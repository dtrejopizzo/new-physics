# Predicting calibration loss from two signal preparations

## Record check

13 December 2026. See [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [search](bibliography/), [034](../phase-034-full-record/UPPER.md), [FEP1](FRONTIER.md), [FGR1–4](REGION.md) and [FGW1–4](WINDOWS.md). The individual-window comparison supplies the second support test on the same measurement. A signal qualification need no longer be assumed. The support function itself is established mathematics. The bounds below are derived for the particular fixed model. No statement about priority, constituents or universal optimality follows.

## FGV1 · PROVED · The signal quantity

Fix a nominal grouped POVM $M_j$ on the three-packet span, including the dedicated rejection. For any Hermitian K define
$$
 r_M(K)=\sum_j|\operatorname{tr} KM_j|
   =\max_{|d_j|\le1}\operatorname{tr}\left(K\sum_j d_j M_j\right).
$$
The equality follows by taking the signs, with either choice on zero. This is the distinguishability function of the POVM. See [Aubrun and Lancien](../../00-references/measurement-equivalence/1309.6003v3.pdf), preprint v3, pp. 2–3. It may have a kernel. Write $K=h_+\rho_+-h_-\rho_-$ using its positive and negative parts, with $h_\pm$ their respective traces, omitting a zero term. Two incident distributions then give $r_M(K)=\sum_j |h_+p_{+,j}-h_-p_{-,j}|$. Equivalently the maximum success for deciding which of these preparations was used with priors $h_\pm/(h_++h_-)$ equals $(1+r_M(K)/\|K\|_1)/2$ for $K\ne0$, by choosing the larger weighted probability at each report.

For any target effect A the optimum uniform absolute event error of a positive decoder is exactly
$$
 e_M(A)=\frac12\max_{\|K\|_1\le1}
       \{\operatorname{tr} K(2A-I)-r_M(K)\}.
$$
Indeed every positive decoder is a point of the compact convex set $Z=\{\sum_jd_jM_j:|d_j|\le1\}$ in centered coordinates. The worst absolute error over states equals the operator norm distance to $2A-I$ divided by two. Trace duality gives the lower bound for every K. If distance is positive, separate Z from the open operator-norm ball centered at $2A-I$ with that distance as radius. The separating linear functional on the real Hermitian space is trace pairing with a Hermitian K. Normalizing its dual trace norm to one gives equality by taking the infimum on the ball. At zero distance take K zero. This is an individual binary effect formula. Different optimizing decoders need not extend to a common sampler.

## FGV2 · CONDITIONAL · A prediction for an arbitrary fixed code

Retain the three packets, original stationary edge zero and unassisted probes, with $t=x/.000786$. For any fixed stochastic assignment, denote its best information per calibration launch at x by $I_M(x)$, suppressing the dependence on the actual assignment and the associated tilted laws. Distinct raw assignments with equal nominal effects need not have identical slopes. Use the following two Hermitian tests.

| Test K | Maximum price L | Synthetic threshold b | Base ceiling U |
|---|---:|---:|---:|
| 90 degree spectral contrast of [FEP1](FRONTIER.md) | .030 | .1017 | .95665 |
| [FGW1](WINDOWS.md) window contrast | .001 | .1327 | $.958019+.000033t$ |

Each row separately predicts
$$
 I_M(x) \le U+\frac{L}{.995}\big(b+.000001-r_M(K)\big)_+ . \tag{1}
$$
One can take the smaller of these bounds. They cannot be added.

**Proof.** The nominal assignment maps both true and synthetic signed laws through the same stochastic matrix. Their summed absolute discrepancy is below .000001 by the column and rounding estimates in FEP1 and FGW1. Choose one sign per reported word attaining the true support, including rejection. The synthetic response at these signs is at least the observed nominal support minus .000001. In every priced vertex bound the added term is thus at least $-L(b+.000001-r_M(K))_+$. The unpriced bounds and branches with omitted prices obey the same lower allowance. A vertex may use its own price. Maximizing the relaxed expression with both signs and arbitrary assignments in the recurrence bounds this particular list and assignment, even when the threshold fails. In the interpolation proof add back the common allowance once. The multilinear weights sum to one and a constant passes unchanged through each coordinate maximization. Divide by $v^\dagger Qv\ge .995$ in the chart with first coordinate one. Outside it the raw bound already suffices. For the window test, FGW3 controls every strategy above .955 independently of qualification, so its tighter transfer still applies. Convexity in the probe and in x extends the two endpoint bounds. This proves (1).

The optimum with free assignment is above the affine witness of FGW4. Thus **any strategy matching that witness at even one x** must have $r_M(K)<.110811$ on the window test and $r_M(K)<.055567$ on the spectral test. For example the first cutoff is $.132701-.000022(.995)/.001$. The signs are chosen from signal frequencies. No knowledge of the calibration preparation is needed to evaluate the right hand side of (1). The model of the conditional drift and the common assignment are still required. This gives an independent check on a proposed receiver with either observable pair.

## FGV3 · CONDITIONAL · Varying the allowed event error

Let $e_0=.00005$ and keep the nominal visibility .08. If one window or the spectral event has error at most e for every signal, [FEP1](FRONTIER.md) and FGW1 guarantee a **synthetic** signed response at least $b-2\|K\|_1(e-e_0)_+$. The margins at $e_0$ already pay for transfer. Apply the same proof without a second transfer charge. With g equal to .000022 for either window and .001391 for the spectral event, the free-minus-constrained gap is strictly greater than
$$
 g-\frac{2 L\|K\|_1}{.995}(e-e_0)_+.
$$
Use trace norm upper bounds 21.184112 and 2.06 respectively. At $e=.0005$, ten times the nominal tolerance, the gaps still exceed .00000283 and .001335 respectively. Conversely matching the free witness forces each individual window error above .000566 and the spectral error above .01124. These are error floors for matching the stated calibration witness, with a separately optimized positive signal decoder. Negative values of the affine lower bound give no conclusion beyond the trivial ordering of feasible sets. There is no claim of tightness at any tolerance.

The physical contrast and event error are invariant under a common unitary change of the states, effects and K. To move (1) to another drift coordinate multiply its right side by the squared Jacobian, just as for the information on the left. The canonical commutator alone does not specify the two support measurements. The two simultaneous tests price the same record on a specified model.

See the [signal control](TRIAL.md) for uncertainty in measuring this prediction.
