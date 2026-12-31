# A source audit limited by hidden occupations
## Record check
[Design](DESIGN.md), [screen](bibliography/), [testing target and ideal test](../phase-2180-source-audit/LAW.md), [routing](../phase-2173-random-routing/LAW.md), [source and embedding](../phase-2167-exchange-standard/LAW.md), [band loader](../phase-2101-state-budget/LAW.md). The matched rates, tensor path and count choices were exploratory. All calculations below use the disclosed points or a whole polynomial path. No priority claim.

## LA2181A · CONDITIONAL · Experiment and quantifiers
Keep SA2180A's continuous marginal family. Each independent pair has two orbital registers with equal Bloch vector s throughout the ball |s|≤.15 and a correlation tensor fixed on that ball. The source quality is h=−tr(T)/3. Test h≤.686 against h=.70, requiring size at most .05 and power at least .95 uniformly over s and all allowed nuisance values. There are 20000 pairs. Each site experiences a z rotation π+δ when its independent Bernoulli p spectator is occupied. Flags independently detect occupations without false clicks. The unknown fixed efficiencies are in [.95,1], p in [.47,.53], |δ|≤.2. The signal survival is independently q=.9702 per register. The channel and measurement assumptions are those of the indexed continuum embedding, with one electron in each channel and scalar capture on the prescribed orbitals.

For the converse give the observer both orbital outputs of every collision before erasure, the classical flags, detector assignments, control randomness and arbitrary collective processing of these outputs. The detector is fixed across hypotheses. No true occupations, coherent access to discarded spectator modes, input taps, pre-collision coding or separate calibration samples are included. Independent erasures and every allowed terminal policy can be simulated from this larger experiment. Distinct nuisance values under the two hypotheses are legitimate because both guarantees are uniform. This proof does not compare two sources with a common externally known calibration.

## LA2181B · PROVED · A matched physical path
Let 0≤t≤1 and set

    h=.70−.014t,   z=.70−.006t,   k=(3h−z)/2=.70−.018t,
    T=−diag(k,k,z),   p=.480−.004t,   η₁=η₂=x/p,   x=.456,   δ=0.

Every point satisfies the nuisance ranges. At s=0 the source is Bell diagonal with eigenvalues (1+z±2k)/4 on the singlet and the other odd Bell word respectively, and (1−z)/4 twice on the even words. The smallest is at least .075 since k≤z≤.70. The equal marginal perturbation [s·σ⊗I+I⊗s·σ]/4 has norm |s|/2≤.075, proving positivity throughout the ball with unit trace. This keeps the physical full-ball condition even though a uniform audit must in particular work at the center. The ES2167B orbital isometry preserves these states.

The flag law is Bernoulli x at either site for all t. At s=0 condition on the number j of no-click sites. Each such site has posterior occupied probability r=(p−x)/(1−x), independently. Undo the π rotation at each clicked site. An unobserved π rotation interchanges the two odd Bell words and leaves the equally populated even sector invariant. The conditional odd weight difference is therefore k(1−2r)^j. The complete one-pair law after reading the Bell basis is

    P_t(j,·)=w_j [1+z+2k(1−2r)^j, 1+z−2k(1−2r)^j, 2−2z]/4,
    (w_0,w_1,w_2)=(x²,2x(1−x),(1−x)²).

The third entry pools the two even words. Their split, the order of the flags given j and the assignment can be regenerated independently of t. The conditional density matrices commute in the same Bell basis. Thus even a joint effect on all surviving registers has declaration probability given by a randomized rule on the product of these nine-atom laws, by taking its diagonal on the product basis. This reduction covers the entire record, including single clicks and zeros. Any number of extra flags alone at this same operating point has identical law across hypotheses.

## LA2181C · PROVED · A product testing inequality
For positive probability vectors P,Q write A=Σ√(P_i Q_i), H=(1−A)/A, D=max_i |P_i−Q_i|/(2 min(P_i,Q_i)). Under the tilted probability R_i=√(P_i Q_i)/A put L_i=log(Q_i/P_i)/2. The elementary logarithm bound gives |L_i|≤D. Then

    E_R cosh L=1/A,   E_R sinh L=0,
    E_R L²≤2H,         |E_R L|≤DH/3.

Indeed cosh u≥1+u²/2 and |sinh u−u|≤|u|(cosh u−1)/3 by comparing the power series termwise. For independent factors set B=ΣH and M=ΣDH/3, summing over factors. The minimum sum of the two errors equals the overlap Σ min(P_product,Q_product) by pointwise choice. It is exactly

    (Π A) E_{product R} exp(−|ΣL|).

The product is at least exp(−B) by log(1+H)≤H. Convexity of the exponential, Cauchy–Schwarz and independence give the error floor

    exp[−B−√(2B+M²)].

This bound is one-sided. It is not the optimal testing curve. All subsequent exclusions use only lower bounds on the sum of errors. At size .05 an error floor b implies power at most 1.05−b.

## LA2181D · NO-GO · Whole-record certification
Use the null t=1 and alternative t=0. The [rational replay](checks/control.py) gives [error floor .145756](experiments/control.txt) at 20000 pairs. At size .05 power is at most .904244 for this pair even in the larger experiment. Therefore uniform .95 power is impossible for the full lossy record under the stated assumptions. This concerns source certification. It leaves the unconditional reconstruction guarantee of SA2180E intact and does not assert that .686 is necessary for useful reconstruction.

The same lower bound excludes up to 5859 additional independent signal pairs. At least 25860 total pairs are necessary by this certificate, with no sufficiency claim at that count. The obstruction includes both source variation and inaccessible occupations. It is not an effect of destroying a particular terminal outcome.

## LA2181E · PROVED · A continuum of audit costs
For t>0 test h≤.70−.014t against .70. Each atom P_t(i) is a cubic or lower polynomial in t. Write a_i=P_0(i) and u_i for the sum of absolute nonconstant coefficients obtained by exact interpolation at 0,1/3,2/3,1. Thus |P_t(i)−a_i|≤t u_i, with a_i>u_i checked. Define

    C=Σ u_i²/[8(a_i−u_i)],   D₀=max_i u_i/[2(a_i−u_i)].

The squared difference of square roots gives 1−A≤Ct² since the squared sum of the two roots is at least 4(a_i−u_i). Hence H≤Ct²/(1−C) and DH/3≤D₀ C t³/[3(1−C)]. For n t²≤23000, using t³≤t², the replay gives total error at least .101636. Consequently every uniformly valid size .05, power .95 audit on this path must satisfy

    n (Δh)² > 23000 (.014)² = 4.508,   0<Δh≤.014.

This finite necessary condition survives arbitrary collective measurements after the fixed channel. The endpoint-specific exclusion in D is stronger there. The family row at 24000 is inconclusive.

## LA2181F · NUMERICAL · Independent calibration budget
At 20000 pairs, apply the product inequality to additional independent draws of one specified kind at the same nuisance point. The largest extra counts still excluded by this bound are

| Calibration observation per draw | One-draw law | Excluded through |
|---|---|---:|
| True occupation and its click | (x,p−x,1−p) | 2231 |
| True occupation only | (p,1−p) | 26434 |
| Click on a deliberately occupied site | (η,1−η) | 1164 |

These are separate experiments, not interchangeable units. A mixture uses additive B,M. The output label flag denotes the joint occupation and click, distinct from a bare flag. No such external data are used in D.

For each atom the replay rounds √(P_i Q_i) down by integer square root at scale 10¹⁵. It evaluates H and D with rational arithmetic, rounds the exponent's positive square root upward at the same scale and evaluates the odd Taylor polynomial of degree 19 for exp(−x). Taylor's remainder is nonnegative. The polynomial decreases on x≥0 since its derivative is minus the even degree 18 polynomial, itself at least exp(−x). Thus the exclusion count search by bisection is justified. Endpoints and successors are checked. Millionth floors and ceilings are outward.

## LA2181G · PROVED · Revealed-occupation control
As a control supply the actual occupations and the rotation angle (or restrict to known δ=0). Reverse each occupied rotation. Full calibration of p and η alone would not give these labels. Surviving pairs now yield singlet indicators of probability (1+3h)/4, independent across trials. Take the first 18400 complete pairs if available, otherwise make no declaration. Their availability fails with probability below 10⁻⁸ by applying SA2180G's upper tail bound to failures of mean 20000(1−q²) at count 1600. Use SA2180F's randomized upper-tail rule of size .05 on 18400 Bernoulli outcomes. Its boundary count is 14161 and conditional power exceeds .958964 at .70 by the exact binomial recurrence. Thus power exceeds .95 with the original signal loss. This control separates the loss of signal pairs from the information hidden by the spectator channel.

## LA2181H · PROVED · A finite sufficient budget without true labels
With the original unknown nuisances use 100000 pairs and take the first 18200 double-click complete pairs, making no declaration if unavailable. Each retained singlet indicator has exact probability (1+3h)/4 by SA2180B. The count mean is at least 100000 q²(.4465)². The lower tail bound of SC2179F is below 1/2500. The same randomized binomial test at boundary 14008 has conditional power above .957307, so uniform power exceeds .956907 at size .05. The code uses successive integer binomial weights and the exact fractional decision at the boundary as in SA2180F.

This suffices for a standalone audit. It costs 200000 incident signal electrons plus spectators and supplies no simultaneous reconstruction or macroscopic gain claim. The exact minimum between 25860 and 100000 pairs remains open. Next seek a joint estimation and source-audit procedure using the other flags, charging the total budget once. Independent priority, hardware control and the wider pillars remain open.
