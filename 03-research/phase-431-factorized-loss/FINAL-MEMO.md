# CLOSED · Independent and correlated threshold loss

## Record check

[430-2](../phase-430-binary-ports/FINAL-MEMO.md) reopens for per-port losses and resolved single hits. [Search](bibliography/). Priority OPEN. The pooled estimator and full-record counterexample followed the ideal inversion. The finite certificate uses a larger gate than BIP3.

## FPL1 · PROVED · Calibration from two cycles

Keep FER1–2's ideal whole-line seven-port law. At each fixed reference P, write f=tr(Pρ) for the overlap with the common unknown mean state, G=cos²(π/8), g_k=G cos(2πk/7). Suppose port efficiencies η_i in [.8,1] can depend arbitrarily on P. Assume independent registration for distinct ports, no false positives and stable efficiencies within each setting. Independent fluctuations across ports also work for coincidences after replacing efficiencies by their means, if independent of the optical record conditional on P. Then for k=1,3 and i modulo seven the probability of a specific double click is

    q_ik = (2/49) η_i η_{i+k} (1−g_k f).

All are strictly positive. The seventh root of the product of these probabilities over i is (2/49)(∏η_i)^(2/7)(1−g_k f) since each vertex occurs twice. Dividing the k=3 result by k=1 gives (1+b f)/(1−a f), strictly increasing with a=g₁>0, b=−g₃>0. Thus f is determined. Removing its factor from k=1 gives all neighboring efficiency products. Their logarithms specify a unique vector of log efficiencies since the homogeneous differences alternate signs around an odd cycle. Repeat at all twelve settings and apply EER2. This is population identification, not an assertion that products of small empirical counts are stable.

For fixed efficiencies with independent individual electron losses even at the same port, the probability that bit i is set is

    [14η_i − (1−G f)η_i²]/49.

Indeed the mean incident count is 2/7 and two arrivals at i have probability (1−Gf)/49. This is an additional model check. Random per-shot efficiencies require the corresponding second moment in the quadratic term.

## FPL2 · PROVED · A finite estimator robust to bounded gain correlations

Use 4166 independent attempts per setting, hence 99984 electrons including the references. Randomize setting order independently of the signal. The following bound permits arbitrary correlations between components of a random gain vector in [.8,1]^7 conditional on P. Conditional on that vector individual losses are independent. Require the vector independent of preparation, optics, gating and port assignment errors given P. Draws are iid within a setting. Other errors and gate follow BIP2–3. The latent signal law is common to settings. Use the distance of the first 1250 accepted double clicks per setting, retaining distances 1 and 3 only, with zero overlap estimate on a shortage.

For each k put W_k=E Σ_i η_i η_{i+k}/7. Then |W₁−W₃|≤2/175. The difference before expectation is affine separately in each gain, so its extrema occur on the binary cube. The [check](checks/gains.py) exhausts all 128 vertices. In particular unequal gains affect the difference only to second order in their range, since constant and linear terms about a common gain cancel by cyclic summation.

Before residual delay errors, port corruption and gating, the effective overlap f' lies in [0,1] with |f'−f|≤H=.02 by FER3. Pair probabilities are linear in the overlap, so averaging is valid. Distance-three share among selected pairs has ideal equal-gain form

    u(f')=(1+b f')/[2+(b−a)f'].

Unequal gains multiply the numerator term by W₃ and the competing term by W₁. Thus absolute share change is ≤u(1−u)|W₃−W₁|/.64 ≤(2/175)/(4·.64). Acceptance probability before remaining errors is ≥4·.64/7 since b>a. Write e=v+q and l for the TV and gate allowances of BIP2. Acceptance after errors is at least z=4·.64/7−e−l. The two categorical laws can be coupled with mismatch at most e+l by BIP2, including identical loss randomization. For the conditional share change use the statistic indicator(three) minus the old share times indicator(accepted). It has range length one and old mean zero, giving an additional error ≤(e+l)/z.

Extend the inverse V of u by its tangent lines beyond each endpoint. Apply V to the empirical share and clip the result to [0,1]. The implementation equals clipping the share to its ideal range before inversion. The tangent extension matters for the proof. The derivative is bounded by L=(2+b−a)²/(a+b), and it is Lipschitz with constant at most 2(b−a)(2+b−a)³/(a+b)²<4 by differentiating inside and extending constantly outside. On success the empirical share has variance ≤1/(4n) for n=1250. Before clipping, the variance of V is ≤L²/(4n) by comparison with its value at the population share. Taylor expansion at that share gives a nonlinear bias ≤2/(4n). Thus after clipping, including failure, per-setting MSE is bounded by

    L²/(4n) + [H+L((2/175)/(4·.64)+(e+l)/z)+1/(2n)]² + exp(−12).

The final term uses XSC3 with μ=4166z and (μ−n)²/(2μ)>12. A preliminary calculation omitting the nonlinear bias was discarded. Use I/3 plus the uniform average of D_P times estimated overlap and project onto densities. The EER3 dual inequality bounds squared HS risk by twelve times average setting MSE, without a simultaneous success requirement. The [receipt](experiments/gains.txt) gives .121272 for R=256 and .102457 for R=512. The former gate lasts 527.75T. At R=192 the certificate .135388 is inconclusive against the .125 design criterion. This prices no repetition spacing and assumes iid isolated inputs. The finite estimator need not have vanishing error for arbitrary correlated gains.

## FPL3 · NO-GO · Even resolved failures can be blind

Return to the whole-line ideal optics and independent per-electron registration conditional on random gains. For each reference separately, let η_i=.9+.1s_i with signs ±1. Start at ρ=I/3 with independent uniform signs. Perturb to ρ'=I/3+diag(ε,−ε,0), ε=1/4000. Write f=1/3 and f'=tr(Pρ'). Use the new setting-dependent sign law

    2^(−7) [1+u Σ_i s_i+Σ_{i<j} w_ij s_i s_j].

Sign orthogonality gives means u and pair moments w_ij. The unconditional single-bit formula of FPL1 has numerator 14(.9+.1u)−(1−G f')(.82+.18u). To match its old value take

    u=.82[(1−G f')−(1−G f)]/[1.4−.18(1−G f')].

For each pair let g=G cos(2π(i−j)/7) and set

    w_ij = [.81((1−g f)/(1−g f')−1)−.18u]/.01.

Then E η_i η_j=.81+.18u+.01w_ij, exactly matching every double probability after multiplication by the new optical factor. Since |f'−f|≤ε and 1−g f'≥2/3−ε, one has |u|≤.82ε/1.22 and |w_ij|≤[.81ε/(2/3−ε)+.18|u|]/.01. The [check](checks/gains.py) bounds 7|u|+21 max|w_ij| strictly below one, proving a positive normalized law. The distribution depends on the chosen reference but is independent of the electron detection outcomes before losses. There are at most two positive bits. Their pair probabilities and single-bit marginals fix all one-click records by subtraction and then the null by normalization. Thus the entire seven-bit law agrees for distinct density spectra. This is exact nonidentification, compatible with useful coarse risk bounds.

## OPEN

Can private random permutation of detector assignments suppress setting-dependent gain correlations, including when they vary with time? Price the extra routing and determine what must be hidden from the gain process.
