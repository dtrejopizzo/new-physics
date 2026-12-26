# A probability obstruction to the minimum signed excess

## Record check

13 December 2026. Read [the design update](DESIGN.md), [the eight-event comparison](SHARING.md), [the masks](../phase-037-marginal-error/EIGHT.md), [positive decoding](../phase-036-early-request/), [prior routes through 039-58](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/) and [bibliography](bibliography/). Reopen 039-43 with the observation that the six spectral events must come from one probability law at each message. Searches covered incidence vectors, classical probability polytopes, consistency inequalities and signs in dual frames. The cell, test-state weights and two inequalities were chosen after inspection. The test concerns the nominal LF4 measurement on the same packet span. The response error in the main test is the original strict .00005. No sign or consistency requirement is imposed on the intermediate signed optimization.

## FCC1 · PROVED · A criterion that distinguishes signs from probabilities

Keep the eight events of [FCD4](SHARING.md) in their stated order, taking all six spectral events from the energy request. Denote their **achieved** response columns by $Y=(y_1,\ldots,y_8)$ and their means in the selected faithful probe by $m_j$. Use $p,Q,U,J,r,b,\eta$ from FCD1, $\alpha=Y^{-1}r$ and $\lambda=\|\alpha\|_1$. The definitions refer to the same raw POVM throughout. Use $f_j$ for the residual $d_j^\circ-UJ^{-1}y_j$ of each raw conditional score and
$$
 \Delta=\max_j\|f_j\|_p^2-\eta/\lambda^2.
$$
The common rejection identity gives $\sum_j\alpha_j f_j=b$. Expanding squares yields
$$
 \sum_{j:\alpha_j\ne0}|\alpha_j|\,
   \| f_j-\mathrm{sign}(\alpha_j)b/\lambda\|_p^2
 = \sum_j|\alpha_j|\|f_j\|_p^2-\eta/\lambda
 \le\lambda\Delta. \tag{1}
$$
In particular all nonzero coefficients fix their scores at equality. The forced real values on cell i are
$$
 d_j^*(i)=m_j+h_i^tJ^{-1}y_j+\mathrm{sign}(\alpha_j)b_i/\lambda,
 \quad h_i=Q_{i,:}^t/p_i,\qquad
 b_i=\mathbf1_{i=R}-p_R-h_i^tJ^{-1}r.
$$

Take a vector $\ell$ supported only on nonzero coefficients. Suppose the weighted indicator of the corresponding events is everywhere at most A on the outcome space. Then $\sum_j\ell_j d_j(i)\le A$ for every cell in a positive decoder. Integrate the indicator inequality first in each message law and then in the probabilities of messages at the raw cell. If $\ell^td^*(i)>A+\gamma$, some affected coordinate differs by more than $\gamma/\|\ell\|_1$ at i. Therefore
$$
 \Delta>
 \frac{p_i\min_{j:\ell_j\ne0}|\alpha_j|}{\lambda}
 \left(\frac{\gamma}{\|\ell\|_1}\right)^2 . \tag{2}
$$
This remains valid even if some other coefficient vanishes. The argument applies to the auxiliary signed comparison at fixed achieved responses and means. It neither requires nor predicts an individual probability greater than one. A collection of scalar scores can satisfy individual bounds while failing a joint probability identity.

## FCC2 · NUMERICAL · Two incidence inequalities and the error transfer

Read [consistency.py](checks/consistency.py) and its [receipt](experiments/consistency.txt). For the six 16-bin masks use
$$
 \ell^{(2)}=(1,1,1,0,-2,1,0,0)^t,\qquad
 \ell^{(1)}=(1,0,1,0,-1,0,0,0)^t .
$$
For either superscript A the mask sum over bins takes values from $-1$ to A by direct enumeration. In particular, for the second test any bin in both masks 1 and 3 also belongs to mask 5. The bound also holds off the band with all indicators zero. The first comparison asks for equality on the eight events at $w=.01$, the FCD4 probe weight on f. For the second take $w=.002$ and allow the full error $e=.00005$. The remaining weights are $(1-w)/2$ each. This change selects a different state for assessing variance, permissible because all signal states are covered. The two signed optima refer to their own weights. The second proof does not assert the same corrected bound at $w=.01$.

### Signs and the column error

Use $W=\widehat Y^{-1}$ with the eight printed columns of FCD4 and $\hat\alpha=W\hat r$. As there, $\lambda<16.28$ in the equality test and $\lambda<17.16$ in the approximate test. For each j in the support of the incidence test the verifier gives
$$
 |\alpha_j-\hat\alpha_j|
 \le \|W_{j,:}\|_1(2.3\cdot10^{-9}+8\cdot10^{-10}\lambda)
       +t_j e\lambda ,
 \quad(t_1,\ldots,t_6)=(42,42,49,66,54,81).
$$
Indeed $\alpha-\hat\alpha=W(r-\hat r)+W(\widehat Y-Y)\alpha$. The printed-column error contributes $8\cdot10^{-10}$. For the remaining measurement error apply the event operator bound e directly to the **single** traceless perturbation with QN1 coordinates $W_{j,:}^t$. Its trace norm is below $t_j$. To check this last claim, use the printed packet coefficient matrix with the first diagonal fixed by trace. The two positive-pivot tests bound the absolute spectrum by $t_j/(2\cdot1.005)-10^{-6}$. Correcting the printed overlaps changes the first diagonal by less than $10^{-6}$ by the printed row sizes. The packet congruence has squared norm below 1.005 and trace norm is twice operator norm for traceless Hermitian matrices in dimension three. These bounds prove $|\alpha_j|>.0006$ with signs aligned to every nonzero $\ell_j$ used in its corresponding test. Bounding each coordinate separately was too wasteful for the smallest coefficients. The approximate test avoids coefficient 2 entirely.

### A rare bright cell

Use zero-based raw index 5982 before assignment to bright labels. From the synthetic columns $\hat Q$ and $\hat p$ use the eight ratios rounded to $10^{-8}$, denoted $\hat h_i$. Their magnitudes are below 23. Form $K=\sum_i \mathrm{round}_{18}(\hat p_i)\hat h_i\hat h_i^t$ using integers. In both tests $K\succ .32 I$. For $\delta=2.3\cdot10^{-9}$ the column errors of Q and p in absolute sum are below $\delta$ and $2\delta$ respectively. True scores have modulus below 505 by the proof of FCD5 with $w\ge.002$. In particular $(1+2|m_X|)/.002<505$.

To control J use a difference of squares for each unit vector u. From the column errors and score rounding,
$$
 \sum_i p_i|h_{ij}-\hat h_{ij}|\le (1+46)\delta+5\cdot10^{-9}.
$$
Therefore the difference between $u^tJu$ and $\sum_i p_i(\hat h_i^tu)^2$ is at most $8(505+23)((1+46)\delta+5\cdot10^{-9})$. Indeed the sum of the two projected scores has absolute value at most $\sqrt8(505+23)$ and the weighted absolute mean of their difference costs at most $\sqrt8$ times the displayed component bound. Replacing p by the synthetic weights costs at most $8\cdot23^2\cdot2\delta$, and rounding 8626 masses to 18 places costs below $10^{-8}$. The program includes the larger allowance $8(46+2\cdot23^2)\delta+10^{-8}$ and uses $10^{-8}$ for score rounding inside the first bound. Hence $\|J-K\|<.0006$.

At the chosen cell $p_i>.85\cdot10^{-6}$ and $\|\hat h_i\|<33$. The ratio error in Euclidean norm is at most $(3+2\cdot33)\delta/(\hat p_i-2\delta)+10^{-7}<.19$. Set $\hat v=K^{-1}\hat h_i$, $v=J^{-1}h_i$. The program checks $\|\hat v\|<9.3$ and hence
$$
 \|v\|\le9.3+\frac{.19+9.3(.0006)}{.3194}<10.
$$
For any nominal vector u the error in $v^tu$ relative to $\hat v^tu$ is at most $(.19+10(.0006))\|K^{-1}u\|$, by multiplying the difference equation by $K^{-1}u$. Apply this to $\hat r$ with inverse norm below .21. Allow $10^{-6}$ additionally for the errors in $p_R$ and r. This gives a positive lower bound on $b_i$. For $u=\widehat Y\ell$ the inverse norms are below .22 and .14 for A equal to 2 and 1 respectively. Use another $10\cdot3(2.02\cdot2Ae+3A\cdot8\cdot10^{-10})$ for the difference from the achieved combination. Here the indicator has modulus at most A, so its expectation error on a state is at most $2Ae$ by TV. At exact equality on the eight events this term uses $e=0$.

### Restoring the means

Each of the three packet diagonals has common spectral weight $\cos^2(\pi(u-1.05)/2)$. Integrate over the selected bins using the primitive $u/2+\sin(\pi(u-1.05))/(2\pi)$ and the ACS3 fixed-point sine, charging $10^{-8}$ in total. For the maximally mixed law the density relative to that weight is $vG^{-1}v^\dagger/3$ for a three-entry row of unit phasors v. Its distance from one is at most .0051 by the Gram spectrum. Deduct $.0051 A$ for this change and $2Ae$ for the physical rule. Finally add the lower bound on $v^tY\ell$ from the previous paragraph, where v there denotes the eight-coordinate vector, and $3A b_i/\lambda$ since the selected signs agree.

| Test | w | Approximate cell mass | Lower bound on forced sum | Allowed ceiling |
|---|---:|---:|---:|---:|
| Exact eight responses and means | .01 | .000001007346 | 2.172974 | 2 |
| Full allowed marginal error | .002 | .000000863475 | 1.027895 | 1 |

## FCC3 · NO-GO · A signed optimum cannot be implemented by this reader

For the nominal detector and $w=.002$, **every** nine-word rule satisfying the phase criterion on all states has strictly larger maximum conditional excess than the [signed optimum for its own achieved responses](SHARING.md). Use (2) with $\gamma=.02$, $\lambda<17.16$ and $\|\ell\|_1=3$. The additional squared-probability cost exceeds $1.32\cdot10^{-15}$. At $w=.01$ the exact eight-event control gives more than $3.48\cdot10^{-16}$ using $\lambda<16.28$ and $\|\ell\|_1=6$. The first statement is the nonvacuous approximate comparison, since [a positive feasible procedure exists](DIRECTIONS.md). The exact control assumes only those eight target events, without an assertion of exact simulation of the full continuous laws.

These are strict separations, with a very small certified size. The inequality on the rare cell is a consistency test on the hypothetical optimal scores. No physical distribution is claimed to violate probability theory. The cell is hidden after encoding. The [word variance protocol](SHARING.md) remains the available direct test. The exact minimum under positivity and its conversion into a training price remain OPEN.
