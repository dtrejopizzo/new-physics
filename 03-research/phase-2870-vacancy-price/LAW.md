# A vacancy-weighted information price for asymmetric capture
## Record check
[Design](DESIGN.md), [screen](bibliography/), [vacancy channel](../phase-2775-vacancy-envelope/LAW.md), [control](../phase-2867-spectral-budget/LAW.md), [contrast](../phase-2868-signal-price/LAW.md), [score envelope](../phase-2869-score-envelope/LAW.md). Reopen 2869-7 by conditioning the vacancy channel on the actual lossy rows. No reflection symmetry imposed. Path slopes were selected by rational scan. The two price hypotheses below are distinct.

## VP2870A · CONDITIONAL · Interface
Keep SB2867A with the calibrated affine preparation. Let K include transmission, F be the sea covariance, A=KFK*, P=I−A and b± the two captured accepted excitation columns from CS2848B. Endpoint covariances are A+b±b±*. The two-mode vacuum environment and .8 intensity transmission imply A+b±b±*≤KK*≤.8I. All command prices below are normalized integrals before gating.

## VP2870B · PROVED · Device-specific channel
Put u±=P^(−1/2)b±. Since A≤.8I, inversion is bounded even at zero temperature. Moreover u±u±*≤I−.2P⁻¹≤.8I. Prepare a particle with subnormalized vector u± and otherwise vacuum. Add two filled auxiliary modes and take output rows [√P,√A]. These rows are coisometric, hence extend to a passive unitary. At each endpoint Wick contraction yields the desired covariance and quasifree state. By linearity the same channel maps every classical mixture. Thus the input score information bounds the actual score. This is a simulation for an upper bound, not an experimental auxiliary supply.

## VP2870C · PROVED · Asymmetric midpoint
Define p=||u₊||², q=||u₋||², s=(p+q)/2, δ=(p−q)/2 and w=|u₊*u₋|². In the one-particle block let S,T be the half sum and half difference of the two outer products. Write t=||T||₁=√(s²−w), since det T=−(pq−w)/4. For s>0 the simulation input has exact midpoint information

    J_in = t²/s + δ²/(1−s).

Indeed tr(ST)=sδ. Polarizing the two-dimensional characteristic identity gives ST+TS=sT+δS, so (2T−δI)/s is a logarithmic derivative in that block. Its pairing with T gives t²/s. The remaining vacuum term has derivative −δ. At s=0 the price is zero. This proof includes collinear columns.

Since t≤s and |δ|≤min(t,1−s), for s≤1−t use J_in≤t²/[s(1−s)]≤t/(1−t). For s>1−t use J_in≤t²/s+1−s≤t/(1−t) by monotonicity. The logarithmic derivative information also never exceeds one by the revealed-label simulation. When one column vanishes and s=t the fractional bound is attained at the input. Equality after the channel is not asserted.

## VP2870D · PROVED · Coupled caps
For delivered squared integral J on [0,∞), use r(J)=√.8(4/7)√J+10⁻⁸, g=.000365 and d(J)=.112072 r²+2gr+g². SP2868D bounds both output trace distance and covariance difference trace norm by d. The covariance difference is 2√P T√P, so t≤d/[2(1−||A||)]. Also ||A||≤r²+g² by separating the central and exterior row domains. Whenever the denominator is positive, the midpoint information is bounded by

    j(J)=min{d, d/[2(1−r²−g²)−d]}.

Use d alone if it is not. This bound and SE2869B apply to each receiver given its history. A measured or certified smaller sea norm can replace the row bound in the fraction. No floor on the sea eigenvalues is required.

## VP2870E · PROVED · Unequal shot allocation
Suppose the normalized pre-gate cost of every shot is ≤C and the expected average is ≤E uniformly in the source parameters. Set J_C=1.000001² C. Fix ρ≤1 bounding the ratio j/d for all J≤J_C by D (the denominator decreases with J). For mixed histories SE2869B is positively homogeneous in the caps on the range used here. Each slope charge is therefore bounded by d(J) times the same constant computed at caps (ρ,1), even when the command depends on earlier outcomes. The maximum of the two slope charges has the same factor. As d(J) is concave and increasing, the expected mean of this factor is ≤d(1.000001² E), or use the sharper SB2867 spectral bound. Transfer by SE2869E. This avoids applying Jensen to the maximum of two different concave functions. The additional ceiling C cannot be inferred from E alone.

## VP2870F · NUMERICAL · Exclusions
The [replay](checks/control.py) uses .895 above √.8 and upward roots. First six lines of [output](experiments/control.txt) give individual price cap, bias slope in thousandths, midpoint and distance caps rounded up in billionths and risk rounded down in billionths. With each cost ≤.72, slope .298 gives risk above .002116. The next four lines hold average cost at .70. For C=1 the ratio is below .691 and slope .303 yields risk above .002059 even using .691. Both exceed .002021337 for 100000 attempts. The script also checks 1309 rational Gram configurations. These are checks, not the proof. For unrestricted bursts the earlier .57 exclusion still applies. No improvement for that class follows from this ratio estimate.

## VP2870G · OPEN · Boundary
Determine the least concave majorant of the actual local score price under burst allocation, keeping the joint dependence of vacancy, contrast and coupling. A loose envelope may lose its gain to random rare high-power shots. Neither the macroscopic comparison nor physical attainability is resolved.
