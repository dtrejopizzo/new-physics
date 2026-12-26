# A nine-message reader with a uniform error guarantee

## Record check

13 December 2026. Read [the design](DESIGN.md), [search log](checks/SEARCH.md), [sources](bibliography/), [record through 036-22](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [the accuracy lemmas](ERROR.md), [QN1–3](../phase-032-three-packets/NINE.md), [ALT2–5](../phase-035-alphabet/ASSIGNMENT.md), [ACS1–3](../phase-035-alphabet/SPECTRA.md), [ST2](../phase-033-single-shot/TAILS.md) and [EX1–4](../phase-036-early-request/PX.md). The searches included calibrated inverses, integral budgets, negativity, common output mass and marginal simulation. Routes 036-17 and 036-22 allow a change to approximate sampling. All table tuning, the histogram and the frozen-reader comparison followed numerical inspection. Only the [archived program](checks/error.py) and its [receipt](experiments/error.txt) enter the following certificate.

## XMC1 · NUMERICAL · Calibration and energy

Assign the 8625 accepted raw outcomes in QN2 order using the eight digits 0 through 7 in TABLE. Keep rejection as 8. The sizes are 896, 1297, 896, 1439, 1297, 728, 896 and 1176. The nominal response has the [QN1](../phase-032-three-packets/NINE.md) coordinates, rounded to $10^{-12}$ for the bright rows with rejection by trace completion. The printed Gram matrix uses the twelve-place overlaps of EX1. The shared drivers are pinned by digest, see the [instructions](checks/).

Invert the rounded response over rationals. Check all 81 inverse identities and unit traces. The largest column one-norm is below 24. The nine coefficient matrices $\widehat B_j$ have squared Frobenius norm below 135. Strict leading principal minors give, with $P=\widehat G^{-1}$,
$$
 -6.7P<\widehat B_j<9.48P,\qquad
 \widehat B_j-\widehat B_l<13.2P
$$
for all ordered pairs. Transfer to the physical Gram using ALT3. Each of the two complex overlaps changes by less than $3\cdot10^{-12}$. Only the first diagonal of each coefficient matrix changes, by below $3\cdot10^{-10}$ from the column bound. Both inverse Grams differ in norm by below $10^{-11}$. Therefore the physical dual spectra lie in $[-6.71,9.49]$ and each difference has norm below 13.21. Trace one in dimension three implies trace norm at most $\max(1+2\cdot6.71,2\cdot9.49-1)<18$ by separating one negative eigenvalue from two.

Grouping contracts TV. The rounded nominal response has half one-norm errors per column below $1.1\cdot10^{-9}$ by ALT2, including completion. A raw calibration perturbation changes the output of a Hermitian input by half one-norm at most .0005 times its trace norm, by separating its positive and negative parts. Thus every row in XMA2 has
$$
 \eta_j\le18(.0005)+24(1.1\cdot10^{-9})<.00901 .
$$
The maximum normalized score decrease is below $3(13.21)(.00901)/(1-2(.00901))<.364$. In passing from the true Gram and coefficients to the printed ones in (2), the displayed operator errors times $\|w\|^2$ cost less than $10^{-6}\mu$. This justifies the .38 subtraction in XMA2 including all overlap allowances. It is independent of the sign of the signed density.

The spectral test of (2) uses the 24 analytic phase intervals of ACS1, with the actual common cosine factor squared restored for integrals. Squared matrix norms are below 1600. The $10^{-15}$ absolute quadratic remainder and exact subdivision into 566 leaves of depth at most five establish positivity on the full support except for the zero endpoints, where both sides vanish. Consequently the actual signed energy law is already a probability.

## XMC2 · NUMERICAL · A finite histogram with exact probabilities

Write $s=2\pi t/T=\pi(k+x)$ for even k and $-1\le x\le1$. Then $ds/(2\pi)=dx/2$. On each block use the time polynomials of ACS1 and the same absolute error $10^{-15}$ for the unscaled quadratic form $wH_jw^\dagger$. All arithmetic after forming the coefficients is integer or rational.

Use the 17 blocks $k=-16,-14,\ldots,16$. Divide each into twelve equal intervals. At $T=100$ ps these cover $[-850,850)$ ps in 204 bins, each of width $25/3$ ps. The complement is a **single** reported tail bin. Endpoints have zero mass. The Fourier origin is that of the input model.

For a polynomial with integer coefficients $p_i$ in units $Q^{-3}$, $Q=10^{60}$, the integrated value at $x=n/6$ uses denominator $2Q^3\,6^{65}\,\mathrm{lcm}(1,\ldots,65)$ and numerator obtained by Horner evaluation of $\sum_i p_i n^{i+1}6^{64-i}\mathrm{lcm}(1,\ldots,65)/(i+1)$. Difference adjacent values and subtract $10^{-15}/12$. All 1836 nominal envelope integrals before the .08 factor exceed $2.09\cdot10^{-8}$. The integral of the *printed* quadratic form over the whole line equals 12.12 for the printed Gram. With the physical overlaps its value is $\mathrm{tr}(G H_j)$ instead. The possible error is below $10^{-9}$ by the same norm bounds. Subtract the upper sum of the 17 blocks, including the integrated quadrature allowance. Even after subtracting the extra Gram allowance, the outside lower bound exceeds .0000544. In particular every calibrated signed law is positive on every prescribed bin. XMA1 now supplies an exact histogram even when the signed density changes sign inside a bin.

## XMC3 · NUMERICAL · The entire continuous time law

On every block from $k=-246$ to 246 in steps of two subtract $10^{-15}$ from the quadratic polynomial. This lower polynomial bounds the negative mass from above after reversing sign and taking the positive part. For coefficients p, set $R=\sum_{i>0}|p_i|$.

- If $p_0\ge R$, charge zero.
- If $-p_0\ge R$, integrate the negative polynomial exactly. The average on $[-1,1]$ keeps only even coefficients divided by their degree plus one.
- Otherwise split at the center as in ACS1. Each child is rescaled by $2^{64}$. Add child numerators and divide by $2^{65}$ rounding upward for the integral. At depth 13 use the uniform bound $R-p_0$.

The total is 54680 leaves. Multiplying by .08 and rounding upward gives the following upper bounds in units of $10^{-12}$, in transmitted order.
 
    119   162245   797046   496866   125430   1   618122   960592   1

For $S=|s|\ge768$ the vertical endpoint representation in ST2 gives componentwise
$$
 |w_i(s)|\le\pi/(S-74)^2\le4/S^2 .
$$
Indeed the endpoint sine amplitude has magnitude at most $(\pi/2)t e^{\pi t/2}$ on a vertical displacement of length t. The phase grows by at most $e^{72t}$ since $16/\sqrt{.05}<72$. Sum the two integrals. The mixed probability of these two tails is at most $16/(.995\cdot3\pi\,768^3)<4\cdot10^{-9}$. The negative part in (2) is below twice the mixed density by the verified spectral bounds, allowing the Gram transfer. Charge $10^{-8}$ to every row. The overlap between the compact cover and the tail estimate only enlarges this bound.

Let n be the nine printed integers. To bound a weighted mean, multiply the rounded response from the left by n to obtain $(w_0,b,x,y,c,v,h,p,q)$. In the original packet coordinates the corresponding effect has matrix
$$
 W=w_0\widehat G +
 \begin{pmatrix}
 0&(x-iy)/2&(v-ih)/2\\
 (x+iy)/2&b&(p-iq)/2\\
 (v+ih)/2&(p+iq)/2&c
 \end{pmatrix}.
$$
The code verifies $424000\widehat G-W>0$ by exact principal minors. In the true Gram the same order bound holds with 424001 since the Gram norm error is below $10^{-11}$ and $|w_0|<10^6$. On a state, the coordinate one-norm is below ten by the Gram floor and positivity of its coefficient matrix. The reported probabilities therefore change in half one-norm by less than .0005001 including calibration. Because the errors sum to zero, the extra cost in printed units is at most $.0005001\max n_j$. With both tails included the total is below
$$
 424001+.0005001(960592)+10000<435000 .
$$

**CONDITIONAL XMC4.** For every allowed known calibration, the deterministic table and the within-bin correction in XMA1 simultaneously yield the exact energy law, the exact histogram of XMC2, and worst continuous time TV **below $4.35\cdot10^{-7}$**. The correction always counts rejection. Conditioning both draws on the same label makes a valid single-trial joint output. The word “exact” refers to the specified .08 noisy targets and ideal probability arithmetic.

## XMC5 · NUMERICAL · Overlap and a frozen decoder

The common routine recursively bounds the minimum of all nine quadratic forms by the smallest constant-minus-absolute-remainder on each subcell, after removing $10^{-15}$. Keep its positive part and integrate the constant with downward rounding. In energy use only whole spectral panels inside $.75<\sqrt u<1.25$ and the stricter guard in the code. Each panel length exceeds .05, the Jacobian is at least 1.5 and $f^2\ge.23$ by the lower chord of the sine and the distance to either endpoint. The fixed-point tolerance in the panel coordinates is less than $10^{-55}$, well inside the guard. Four bisections per panel give at least .012855 of common mass. On the central time block six bisections give at least .232729. Both bounds include .08 and apply to the **positive parts** before within-bin normalization.

**CONDITIONAL XMC6.** Freeze the decoder computed for the nominal physical response. XMA3 bounds the energy output error by $.0005(1-.012)$, and the time error by $.0005(1-.232+2\cdot10^{-6})+4.35\cdot10^{-7}$, since every row correction is below $10^{-6}$. Thus both are at most .000494 even if the calibration is withheld. This stronger order of choices is a post-inspection control. No exact histogram assertion is made under unknown drift. See the [finite implementation and trial](TRIAL.md).
