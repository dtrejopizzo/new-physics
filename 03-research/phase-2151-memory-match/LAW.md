# Third-port access with quantum memory on both sides
## Record check
[Design](DESIGN.md), [search](bibliography/), [output blocks](../phase-2104-output-mixing/LAW.md), [memory recursion](../phase-2105-collective-scores/LAW.md), [pilot](../phase-2141-paid-pilot/LAW.md). The nuisance path and polynomial certificate were selected during analysis. Independent priority and proof review open.

## MM2151A · CONDITIONAL · Contract
Use the same stationary rectangle, independent incident copies and annuli r_n≤|s|≤R_n of PP2141 with R_n≥2r_n, R_n→0 and √n r_n→∞. Each side may retain arbitrary finite quantum memory growing with n. The reference receives ports 1 and 2 after the OM2104 interface and traces out port 3 before any processing. Permit arbitrary normalized second-lead filter and loader chosen classically per fresh site, including feedback from quantum instruments. No access to unused ports, extra calibration states or coherent control of the source channel. The triple receiver uses the same interface with port 3 retained and the paid pilot. Compare minimax expected squared Bloch error times n. This tests access to a correlated port whose own occupation is independent of s. It does not distinguish quantum from classical origins of that correlation or compare to arbitrary upstream signal encodings.

## MM2151B · PROVED · Two-port compression
Use local coordinates after loading and let α,β be filter overlaps with squared length l≤1. By TI2103A–B the four diagonal entries interpolate with weight l between discard and either matched two-bit law. The only coherence is between 10 and 01. In OM2104B add the charge-one 1,2 and charge-two 13,23 entries, with the same sign since the discarded mode comes last. Their transverse coefficient is

    η γ L (α+β)/8,     L=.99.

Indeed the loss term −ηβ/2 cancels against the spectator-occupied contribution inside the parentheses. All central coherences and all dependence on the other bath parameter disappear. Thus the transverse signal only enters through γ times the transverse coordinates.

At center the symmetric information matrix is diagonal with longitudinal entry ≤J and both transverse entries ≤P(γ)/2. Here J is the matched diagonal information Σ derivative²/probability and

    P(γ)=16(η γ L/8)²/(p_10+p_01)

uses the matched central probabilities. Longitudinal information is convex under the diagonal interpolation and the discard information is p/(1−p), p=ηL/4, attained by port 1 alone and bounded by J. A transverse off-diagonal derivative k contributes 4|k|² divided by the sum of the two populations by the Jordan equation. The overlap square is at most 2l and the population sum is at least l times its matched value. Equal real overlaps attain both bounds at center. Hence optimizing over arbitrary filters is included. At |s|≤R_n the metric is bounded by the central one on the same tangent divided by 1−R_n by affine domination at fixed γ.

## MM2151C · PROVED · Confounding path
Fix a unit u, t=3r_n/2 and any interior γ₀ near 1/2. Set s=t u+h/√n and

    γ=γ₀ exp(−u·h/(√n t)).

Keep the other bath parameter fixed. Every fixed local box |h_j|≤M lies in the parameter set eventually. This chooses a stationary nuisance at each parameter point. No variation between shots is needed. The longitudinal derivative in local h units multiplied by √n is the loader axis v. The transverse derivative of γs multiplied by √n is γ(I−s uᵀ/t), tending uniformly to γ₀(I−uuᵀ). Thus the split can mask radial changes for every loader simultaneously.

Write x for the mean of (u·v)² over shots, histories and the prior in D. By B, normalized local information in direction u is at most Jx+o(1), and its trace on the perpendicular plane is at most

    J(1−x)+P(γ₀)(1+x)/2+o(1).

The transverse projection trace is tr[(I−vvᵀ)(I−uuᵀ)]=1+x. The error terms are uniform over settings by B. These bounds apply to arbitrary final records: along each direction product attachment adds symmetric information, a classical branch record plus conditional memory has classical information plus average conditional quantum information, and intervening instruments contract their sum by the score variational formula of CS2105B. Settings are frozen given history. This allows all quantum memory after attachment and gives the reference at least the memory access of the triple protocol.

## MM2151D · PROVED · Lower constant
Use the SP2140C cosine-squared prior on the local box in an orthonormal basis starting at u. Integration by parts and Cauchy give Bayes squared error in h at least the sum of reciprocal diagonal informations after adding π²/M² to each. Bound the two transverse reciprocals by four over their sum. Take n large, then M large and γ₀ down to 1/2, minimizing over x in [0,1] (compactness and divergence at x=0 justify the limit). With P=P(1/2) and J>P/2 the resulting lower bound is at least

    min_x [1/(Jx)+4/(J+P/2−(J−P/2)x)]
      ≥ (2+√((J−P/2)/J))²/(J+P/2).

The inequality is weighted Cauchy after substituting y=(J−P/2)x. Bias is allowed. Revealing γ would invalidate the path. A direct trace-only comparison misses the hidden radial variation.

## MM2151E · PROVED · Uniform triple certificate
For the three-port receiver use PP2141's K=2/a+1/(a−c²/d). To lower bound its effective information uniformly, write u=2γ, v=80β/9 in [1,2] here only. Decompose the local tangent triple into longitudinal Z(uv), first transverse group U and second transverse group V as in LR2142B, with transverse groups scaled at the minimum bath. Signal and fixed-product log-split have coefficients (1,u,v) and (0,u,−v). For each of the three groups use its fixed score at the minimum bath. For every combination the variational lower form twice tangent-score pairing minus current score variance is a lower bound on symmetric information. Its matrix is affine in uv because Z and the central state are affine. Longitudinal-transverse entries vanish by occupancy parity.

Write Z₀ for the longitudinal lower entry, A,B for the two transverse diagonals multiplied by u²,v², and C for their cross entry multiplied by uv. The resulting joint lower form has entries a'=Z₀+A+B+2C, c'=A−B, d'=A+B−2C. Taking the infimum over the split coefficient preserves ordering, so a≥a' and a−c²/d≥a'−c'²/d' when d'>0. This is a certificate for PP2141's calibrated receiver, with all pilot copies charged.

## MM2151F · NUMERICAL · Certificates
[Code](checks/control.py), [output](experiments/control.txt). In u−1,v−1 use degree six in each coordinate. A monomial of degree i has Bernstein coefficient binom(k,i)/binom(6,i) at index k by binomial expansion. Tensor the two coordinates. The script checks strictly positive coefficient floors for a'−a₀, d', (a'−b₀)d'−c'² at (a₀,b₀)=(.157565,.150975) and (.181738,.177172). All terms have coordinate degree at most six. Root mesh 10⁻¹¹⁰ gives score errors below 10⁻⁹⁹ by PP2141G's central pivot bound. Computed entries are below two. Telescoping finite traces costs below 10⁻⁸⁰ per matrix entry. Polynomial multiplication preserves a margin above 10⁻¹²: each endpoint entry has magnitude below 10⁴ by dimension, affine interpolation and scaling cost less than 100 in coefficient sum per entry, and the final quadratic costs below 10⁻⁶⁰ in error by the product rule. The lower square root in D is rounded down.

| Capture | Two-port liminf lower | Three-port limsup upper | Relative saving lower |
|---|---:|---:|---:|
| .90 | 22.579573 | 19.316788 | 14.4501% |
| 1 | 19.804262 | 16.649086 | 15.9318% |

Ratios use unrounded enclosures. These results compare entire continuous annuli with unknown stationary bath factors. The advantage is attributable to retaining the third output in this interface even after removing the individual-memory restriction.

## MM2151G · OPEN · Finite gate
The finite 99600-shot comparison in AE2150 remains against individual strategies only. An exploratory central trace barrier did not transfer its separation to quantum memory. Bound a finite nuisance path or develop a different finite comparison before asserting any memory-matched 100000-shot result. Hardware, independent audit and priority remain open.
