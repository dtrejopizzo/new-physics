# What can the detectors certify about their own dependence?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BG](../phase-2187-blind-gates/LAW.md), [IP](../phase-2188-independent-path/LAW.md), [RF](../phase-2186-redundant-flags/LAW.md). Internal derivations, priority open.

## DP2189A · CONDITIONAL · Two private gates
Keep BG2187A's independent positive-band orbital pairs, Bloch marginal s on the radius .15 ball, physical tensor T fixed throughout, h=−tr T/3, independent spectator occupations with load .47≤p≤.53 and z rotation π+δ+ξ_i on occupation. Independent symmetric jitter has radius B≤.2, |δ|≤.2. Use two branches per site on every shot. Ordinary reads see the pair-wide gate L with mean λ≥.95 and a site gate U. Bypass reads see only a second site gate V. The two private live probabilities x,y obey x≥a=1−ε, y≥b=1−γ, ε,γ≤.05. Write w=E UV and assume |w−xy|≤τ≤.05. Private pairs are independent across sites, independent of L and of the physical process. Gates reset each pair. Each branch has at least two independent attempts of stationary unknown efficiencies ≥.95 with no false positives. Condition on fixed detector order. The extra gate changes IP2188A.

## DP2189B · PROVED · Observable interval
Estimate λ from ordinary cross-site coincidences as in BG2187B. Within either branch the conditional probability of one hit given another identifies its efficiency. Divide first-hit probabilities by the respective efficiencies and remove λ on the ordinary branch. Divide cross-branch coincidence on the same site by both efficiencies and λ. The resulting moments are

    X=px, Y=py, Z=pw.

The complete feasible load interval for flags alone is the intersection over sites of [.47,.53] with

    X+Y−Z ≤ q ≤ min(X/a,Y/b),    |Zq−XY| ≤ τq².

Indeed the four masses conditional on occupation are (Z,X−Z,Y−Z,q−X−Y+Z)/q. They reproduce all ordinary and bypass patterns, first conditioning on L. Here data are population laws in the model. Both Zq±τq² increase on the load range since Z≥.47×.90. Thus each constraint cuts out an interval. Independence requires the same q=XY/Z on both sites, satisfying all bounds. At an interior nondegenerate table with X=Y=.495, Z=.49005 the value .50 works for a=b=.99. Slightly smaller loads also work for positive τ by continuity. Thus even exact flag data need not establish independence. A separately identified p from BG2187C's complex diagnostic fixes the actual covariance Z/p−XY/p².

## DP2189C · PROVED · Worst ambiguity
Write W=min(a,b,ab+τ), and let R solve τR²+WR=ab on the positive axis. Define

    t=max(a+b−W,R),    ℓ=1−t.

Every feasible q≤p has q/p≥t. In fact u=q/p must exceed or equal x+y−w and satisfy τu²+wu≥xy. The first bound is at least max(x,y,x+y−xy−τ), increasing in both arguments. For the second, replace w by each of x,y,xy+τ to weaken it. For w replaced by xy+τ the test is τ(u²+u)≥xy(1−u), hardest at larger x,y. For x the test is τu²≥x(y−u), automatically true for u≥y and otherwise hardest at larger x,y. Exchange the variables for y. Hence the minimum is attained at a,b,W.

Conversely set p=.53 and both sites to a,b,W. For every u in [t,1] use q=pu and conditional live moments a/u,b/u,W/u. The union bound gives nonnegative cells and q≥.53×.95>.47. The lower covariance bound follows from u≥R, and Wu−ab≤τu² follows from W≤ab+τ and ab≥τu. All flag laws agree. This proves sharpness including zero failure or zero covariance.

## DP2189D · PROVED · Continuous minimax price
Let r be the largest of .47 and both sites' lower endpoints X+Y−Z and 2XY/(Z+√(Z²+4τXY)). Then 0≤p−r≤pℓ. Frequency plug-in has mean square error O(1/n) around r by clipping primitive frequency denominators at .1, Z at .4 from below, moments to [0,1] and r to the load interval. All maps then have bounded Lipschitz constants. For h≥.65, BG2187C–D's signed tomography with r, or the jitter proxy if better, gives

    inf estimator sup model E||ŝ−s||² ≍ 1/n + min(B⁴,ℓ²).

For the lower bound take c=max(cos B,.47/(.47+1.06ℓ)), q=.53−.47(1−c)/(2c). Then q/.53≥t. Use C's tables at these two loads. At the high load use BG2187F's isotropic −.70I, s=(.10,0,0), δ=0, jitter ±arccos c. At the low load contract both incoming transverse planes by c, with no jitter. Both tensors are physical on the entire ball as in BG2187F. For every visible nonzero branch pattern the unnormalized occupied mass is unchanged and the transverse multiplier equals −c in both descriptions after input contraction. For the zero pattern, writing H=p(a+b−W), the two unnormalized transverse factors are

    1−p−(p−H)c = (1−q−(q−H))c.

Axial factors agree. Tensoring and applying L, detector coins and survival preserves equality of the full labelled quantum outputs. Both h exceed .65. Squared separation is .01(1−c)² of the claimed order. The independent 1/n input floor follows from OO2184G as in IP2188E. The unknowns here include the input tensor. Known tensors can change the conclusion.

## DP2189E · PROVED · Sharp source boundary
With c as in D put Δ=.70(1+2c²)/3−.686. Uniform consistent testing of h≤.686 versus h=.70 is possible exactly for Δ>0. Indeed BG2187E's cutoff score uses only r≤p and p−r≤pℓ. With f_i=max(1,|L_i−r|/(1−r)) it has c_i f_i between c and one, c_i=E cos ξ_i. Thus the score is ≤.686 on the null and ≥.686+Δ on the endpoint. The Lipschitz frequency bound in D gives sufficient order Δ⁻² at size .05 and power .95. For Δ≤0 D's low source itself belongs to the null, proving impossibility even with collective access.

For Δ>0 take s=0 in D and change only the low source's transverse correlation magnitude to .679 to obtain a null. Both are physical throughout the ball by BG2187G. Their Bell inputs have overlap A=√(S₀S₁)+√((.85−S₀)(.85−S₁))+.15 with S₀=.7645 and S₁=S₀+.75Δ. Thus A^(2n)≤.19 is necessary by the same input simulation. Since all entries stay bounded below, 1−A is of order Δ², matching the inverse square cost.

## DP2189F · PROVED · Symmetric one-percent design
For a=b=.99 and B=.2 let l=47(1−√.97)/(106√.97) and u=1−l. The impossibility condition t≤u requires τ≥l−.0001 from the union and τ≥.99²l/(u+u²) from the quadratic, since u>.99. The former dominates by H. Thus the critical absolute covariance is l−.0001, including equality on the impossible side. This is a worst-case envelope, not a conclusion about a device at an observed correlation coefficient. At the high-load extremizer the double-private-miss probability equals l. The covariances of the two indistinguishable models differ.

## DP2189G · PROVED · Finite tolerance with asymmetric gates
Use IP2188F–G's 100000-pair switched design with ε=.01, γ=.00025, τ=.00001, B=.2. Given occupation the bypass miss bound is g=1−.99975×.9975. The all-read miss is at most

    D₀=(1−.95×.99×.9975)g+.00001

by expanding the product of the two failure indicators conditional on live gates. The covariance multiplier is at most one. Across sites both occupied misses cost at most g² by ignoring ordinary reads. Hence silent contamination is at most 2(.53/.47)D₀+(.53/.47)²g²<.00046. Use IP's first 20200 complete silent pairs with randomized size .05 at upper null .764609 and lower alternative .774643, shortfall below 1/2800.

For reconstruction keep the 1500 initial pairs and 98500 main pairs. Pair discrepancy is below .000192. Data and discordance probabilities exceed .914 and .4979. The IP coupling changes data multiplier by ≤.00042 and pilot mean by ≤.00085. Cube moment allowance .00062 exceeds 4/3 times the multiplier error. Initial flag variance remains below .126 by IP's three-discrepancy bound. The slope error remains below .0009 by H. Ideal occupied fraction ≤.533 and cos(.2)≥.980066 give actual modulus ≥.984 by half-angle projection. RF2186G's angular estimate now costs at most .079(.1/.995−.1)+(.079×.1/.995)³/3+arcsin(.00042/.984)<.00052. Use these substitutions in IP's joint bound. The initial exploratory γ=.0005 failed a sufficient rounded modulus check. This gives no impossibility conclusion for that design.

## DP2189H · NUMERICAL · Reproduction
[Exact arithmetic](checks/control.py), [output](experiments/control.txt). Critical covariance lies strictly between .006704431 and .006704432. The separate asymmetric example gives power ≥.958922, scaled unconditional risk ≤3.259818 versus the restricted separable floor 3.326019, and endpoint declaration-conditioned risk ≤3.294969. The check includes 64 endpoint/intermediate tables. It does not certify all intermediate finite budgets. IP's 200000 signal and 600000 pointer electrons still apply. Common physical gate dependence across sites and persistent faults remain outside the assumptions. No hardware or priority verdict.
