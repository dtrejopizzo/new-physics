# An electronic test with two optimized modes

2026-12-12 · [G1–G3](GLOBAL-THEOREM.md) · [Gate prescription and intervals](SPECTRAL-CHECK.md) · Routes 004-9 and 004-10

## Record check

Read [the register](../../05-meta-and-planning/ROUTES-INDEX.md) and [M13–M17](../phase-003-fermionic-readout/CAPTURE.md). Searched the project and context for optimal gates, endpoint behavior, spectral measure, bandwidth, finite switching, exchange and product counts. The [literature check](bibliography/) includes finite Hilbert transform resolvents, matrix measures and capture. This changes the gates relative to 003-5 and the word table relative to 003-4. It uses the same channel assumptions and tests whether the optimized profiles qualify for that channel. No hardware invention or completed experiment is claimed.

## Proposition G10 — PROVED. Which geometry is sufficient?

In the symmetric model, fix $\eta,d$ and the ordered signal eigenlines with their orientation. The following two-by-two matrix-valued measure in the frame $J=[e,v]$ suffices to determine the optimized and retained scores.
$$
 \Sigma(F)=J^*{\bf1}_F(A)J,\qquad F\subset[0,1]\ \text{Borel}.
$$
Representatives related by phase changes of the two basis vectors give the same values. Indeed every finite Gram integral needed in (10) of G6c is an integral of bounded rational functions against this measure up to the frame change. Equivalently, the map sending $\sum_j A^j J c_j$ to the corresponding sum in another realization with the same measure preserves norms. Expand the squared norm using the moments $\int\lambda^{j+k}d\Sigma$. The map extends to a unitary between the two cyclic subspaces and intertwines the bounded operators and signal projections. The cyclic subspace reduces A because A is self-adjoint. Both driving columns are in that subspace and the complementary quadratic operators preserve its intersection with $S^\perp$. By invertibility, every maximizing graph in G3 lies there. The same holds for G2. The midpoint's signal contribution cancels in (2). The measure therefore suffices even with additional reducing spectator spaces of arbitrary dimension. This is a sufficiency statement. No minimality or cross-task universality is asserted.

The first two moments $M_1,M_2$ give $M_2-M_1^2=J^*AQAJ$, the Gram matrix of the cross couplings. The individual temporal and energy intensity laws do not contain the sign of the covariance. The off-plane couplings let gate changes alter the backgrounds to first order while sacrificing only second-order signal near a missing column. G2 makes that comparison exact. The resolvents weight the entire spectrum when selecting both directions. In particular, if the sea is removed, (2) gives $V_2=V_{\rm keep}=\eta d$ for the same excess profiles. In that control the compressed excess operators are still contractions. The result also holds for a scalar background **provided** both full covariances remain contractions. The availability of a passive device and its clock precision do not follow from $\Sigma$.

## Proposition G11 — PROVED. Bounded amplitudes and a bandwidth caveat

Both exact optimum orientations and the tabulated trial gates have bounded representatives on the open interval. For the raw profiles, write $b_j=\sum_n a_{jn}(-iy)^n$. Expansion of the exponential inside the q integral gives $|a_{jn}|\le 2\cdot7^n/n!$. For each scalar resolvent in (9), set $\sigma=\log(c/(c+b))/(2\pi)$. Direct multiplication gives
$$
 \frac{\operatorname{sech}(\pi s)}{c+b\lambda(s)}
 =\frac{\operatorname{sech}(\pi(s-\sigma))}{\sqrt{c(c+b)}}.
$$
The recurrence in G6b implies, for $|z|<1$,
$$
 \sum_{n\ge0}P_n(s)z^n=(1+z^2)^{-1/2}\exp[-2s\arctan z] .
$$
Indeed the logarithmic derivative of the generating function is $(-2s-z)/(1+z^2)$ and its value at zero is one. Expanding $\exp[-2\sigma\arctan z]=\sum_l d_l z^l$ gives $P_n(s+\sigma)=\sum_{l=0}^n d_l P_{n-l}(s)$. Undo the Fourier transform before dividing out the aperture weight. A resolvent takes $(-iy)^n$ into
$$
 \frac{e^{i\sigma x}}{\sqrt{c(c+b)}}\sum_{l=0}^n d_l(-iy)^{n-l}.
$$
By the power series for arctangent, on $|z|=1/2$ its modulus is bounded by $\operatorname{atanh}(1/2)$. Hence $|d_l|\le 2^l\exp(2|\sigma|\operatorname{atanh}(1/2))$ by Cauchy's estimate. Summing with the factorial bound gives absolute uniform convergence on $-1<y<1$. The bounded spectral multiplier also gives convergence in Hilbert norm to the same function. All remaining transformations, including normalization in G, are finite linear combinations. The exact optimum has finite pole parameters by G3. Conjugation preserves boundedness.

For the physical interval multiply the dimensionless gate by $T^{-1/2}$ and use $y=2t/T$. Define $F_0$ as the larger essential supremum of $|g_1|^2+|g_2|^2$ across settings. The [passive realization](../phase-003-fermionic-readout/CAPTURE.md) gives one common finite ceiling $\|B_{\rm in}\|^2\le4F_0$, $\|H_d\|\le2F_0$ at $\eta=4/5$, in inverse seconds with Hamiltonian expressed as angular frequency. These are amplitude bounds. The phases $e^{i\sigma x}$ wind arbitrarily fast near a sharp endpoint for $\sigma\ne0$. The construction gives no common finite slew limit or guaranteed laboratory bandwidth.

Cutting off strips of width $\epsilon T$ at each end changes the gate isometry in norm by at most $b_0=\sqrt{2\epsilon T F_0}$. For $b_0<1$ the polar isometry of the tapered pair is within $2b_0$ of the original, since its two singular values differ from one by at most $b_0$. The tapered interior functions may be taken smooth by the convergent series above (on compact interior sets it and all fixed derivatives converge). By M16 the induced change in success is at most $20\eta b_0$ for quasifree outputs. This gives arbitrary accuracy as switching resources increase. It does not price that increase or force equal integrated control power.

## Prediction G12 — CONDITIONAL on the calibrated channel and preparations

Take the zero-temperature, linear, single-species chiral model. Use the two equal-prior preparations in (14) of [Paper 01](../../04-papers/01-two-mode-discrimination/main.pdf) and the [feasible decimals](SPECTRAL-CHECK.md). For example $T=100$ ps places the band from 0.5 to 20.5 GHz above the edge in units of energy divided by h. Retain the same aperture, time reference, two reset empty levels, one incident copy, transmission 0.8 on each mode, no auxiliary measurement and every outcome. Randomize the setting independently of the hidden label. Blind the decoder and freeze the gates before validation. Choose the + preparation (negative time–energy covariance $-3h/(8\pi)$) on 10 only, and − on every other word. Physical time here is the propagation variable of an orbital in a line channel. There is no sharp simultaneous readout of arrival time and energy.

**NUMERICAL G12a.** Rounded [trial probabilities](experiments/certificate.txt), with 11 denoting two captured charges. Success is the mean of $p_+(10)$ and $1-p_-(10)$.

| Setting | Label | 11 | 10 | 01 | 00 |
|---|---|---:|---:|---:|---:|
| Retain e | + | 0.02811623 | 0.49224561 | 0.04478894 | 0.43484923 |
| Retain e | − | 0.05545756 | 0.16250788 | 0.24403210 | 0.53800245 |
| Free | + | 0.04573438 | 0.53166811 | 0.03953346 | 0.38306404 |
| Free | − | 0.09150774 | 0.19419969 | 0.24102554 | 0.47326704 |

A free receiver should gain about 38.65 correct classifications per 10,000 balanced shots relative to retention, in expectation. The comparison is against the optimal retained setting, including either sign. Rounding the trial success difference to 0.0038653506881 costs less than $10^{-12}$ by the full word enclosures. At this efficiency the signal-only success is $(1+\eta d)/2\simeq0.6511982$. The single example in Figure 1 of the earlier paper has success about 0.6526184. Neither number represents optimized retention.

**NO-GO G13.** Success alone cannot identify exchange. In the selected basis the covariance difference is diagonal. The off-diagonal output $l$ is the same for the two labels. A rival with independent Bernoulli counts and the same marginals changes the 11 and 00 probabilities by $+|l|^2$ and 10 and 01 by $-|l|^2$ for each label. Subtraction cancels all four changes. It matches the complete vector of label differences. The connected rate
$$
 p(11)-[p(11)+p(10)][p(11)+p(01)]=- |l|^2
$$
is instead zero for the independent rival. Substitution of the full intervals gives **NUMERICAL G13a** values within $10^{-8}$ of $-0.00982084$ (retained) and $-0.00349949$ (free), for either label. Other correlated classical models can imitate these rates. Calibrate charge cross-talk independently, measure sources-off occupancy, reverse labels, verify the two input marginal densities and the incident coherences. If both hypotheses are identical, every setting must have zero contrast. Outside the quasifree class the same covariance can give incompatible count laws, as in M16.

**CONDITIONAL G14.** A prospective primary test assumes independent trials, randomized balanced blocks, stationary calibrated sources, losses and readout. For each of four setting-by-label cells take 2,540,000 shots. The [M17 Bernoulli bound](../phase-003-fermionic-readout/CAPTURE.md) gives probability at most $8\exp(-2n\,0.001^2)<0.05$ that any cell's success error exceeds 0.001. The balanced gain then has sampling uncertainty at most 0.002. If separately validated systematic allowances are at most 0.00050 in success per setting, the primary interval half-width including rounding is 0.003000000001. This leaves a positive margin above 0.0008653. A larger discrepancy from 0.0038653506881 challenges the model at that level. The fixed-setting comparison tests the predicted gain. It cannot empirically bound all possible receivers. Secondary controls require separate error allocations. At covariance error b and extra classical error probability r a sufficient allowance is $5b+r$ by M16, conditional on quasifree outputs. Drift, blocking, finite temperature, interaction, switching, timing jitter and charge confusion require independent bounds. There is no measured device data here.
