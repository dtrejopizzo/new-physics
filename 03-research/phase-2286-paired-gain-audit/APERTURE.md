# Normal paired probes and temporal resolution
## Record check
[Design](DESIGN.md), [audit](LAW.md). Added after the product identity to distinguish the ideal equal-label experiment from a normal finite-window preparation.

## PG2286I · PROVED · A finite-width construction
On [0,1] define K+1 continuous nonnegative functions f_i by their values on interval [j/K,(j+1)/K]. Only f_j=cos(πs/2) and f_(j+1)=sin(πs/2) are nonzero in its interior, with s=Kx−j. Then sum f_i²=1. Draw i with probability p_i=∫ f_i² and prepare two independent orbitals f_i/√p_i on distinct copies. Use this rule independently for the two coordinates u,v, with separate labels, for a total of four occupied orbitals on distinct rails. Each marginal pair is uniform and the coordinate separation between paired draws is ≤2/K. This is a mixture of product preparations with a shared classical index, not copying an unknown state. Phase signs of calibration inputs do not change the joint intensity. The response law must depend on the orbital only through the actual two times.
The mean squared weak derivative per occupied normalized coordinate is sum ∫|f_i'|²=π²K²/4. On a physical interval of duration T this is π²K²/(4T²) in inverse seconds squared. This is a quadratic form on H¹ of the interval. Boundary functions have nonzero endpoint traces and zero extension need not be H¹ on the line. No positive-energy or free-space bandwidth guarantee is implied.

## PG2286J · PROVED · Cost of forcing close times
Exact v=v' has zero probability in every normal state on the distinct-copy aperture L² space: the projection multiplies by the indicator of a null set. Moreover let E be the average squared weak derivative in v' for an ensemble of normalized H¹ wavefunctions. For each scalar slice g in v', sup |g|²≤||g||₂²+2||g||₂||g'||₂ by comparing to a point at or below the mean and integrating the derivative of |g|². Integrate the other coordinates and sum spin indices, then average the ensemble using Cauchy-Schwarz. Thus
    Pr(|v−v'|≤r) ≤ 2r (1+2√E).
At probability one and r=2/K this forces E≥(max(0,K/4−1))²/4. Therefore the construction has optimal derivative order for deterministic proximity. This is not a universal lower bound on calibration resources for all designs.

## PG2286K · NUMERICAL · A finite budget illustration
For a=1/2 the centered product range is three. Use b=5/32, missing sum ≤b/8, n=20000 paired blocks per branch and accept T≤9b/16. Each wrong-side gap is at least 5b/16, so each tail is bounded by exp(−n(5b/16)²/9)<1/100. This is a separate threshold from D. The 100000-preparation budget leaves 20000 signals after 80000 diagnostic preparations. This loose defect threshold does not certify high angular precision. The [controls](checks/control.py) bound the exponential by a positive Taylor sum.
