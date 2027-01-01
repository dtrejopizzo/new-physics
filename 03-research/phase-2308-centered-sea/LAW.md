# A centered sea without a known line shape

## Record check
[2307](../phase-2307-sea-phase-calibration/LAW.md) used an exact step and macroscopic separations. [2096](../phase-2096-thermal-reference/LAW.md) treated a different thermal experiment. See [screen](bibliography/). The lag and graph were chosen analytically. All times are in aperture units.

## CS2308A · CONDITIONAL · Physical interface
Keep the source, profile, scalar drift, public group survival floor and private choice timing of 2307A. Replace the incident field on each rail by one output of a fixed known splitter

    ψ = √q ψ_source + √(1−q) ψ_sea,   0<q<1.

The orthogonal output is discarded. Source and sea are independent input ports with CAR on their direct sum. The source port has one electron per rail in signal trials, vacuum in blanks. The independent gauge-invariant quasifree seas have real stationary occupations 0≤f≤1 matched within each block. These may vary predictably between blocks. This is an explicit change of injection model. Simply adding a positive electron to an already occupied thermal mode need not be physical. The normalized target is still the gated incident source pair, not the total output. No downstream propagation or interaction is inferred.

Write r(ω)=f(ω)−1_{ω<0}. Require ∫r=0 and ∫(1+ω²)|r|≤C uniformly. These are number balance relative to a specified zero and a tail condition, not mere knowledge of a half-height crossing. In particular f=1/(1+exp(ω/θ)) for unknown 0<θ≤Θ qualifies by oddness of r and exponential domination on the positive axis. The limiting step qualifies too. Temperatures are dimensionless in energy units ℏ/T. No particle-hole symmetry is required.

## CS2308B · PROVED · What remains universal at short lag
At nonzero lag z the kernel is A₀(z)+D(z), where A₀=−i/(2πz) by 2307B and D=∫r(ω)exp(iωz)dω/(2π). By balance and the elementary sine and cosine bounds,

    |Re D|≤C' z²,     |Im D|≤C' |z|.

Thus dividing by A₀ gives a real perturbation of order z² but an imaginary perturbation only of order |z|³. An unbalanced r generally produces a linear phase term. This distinction is needed below.

## CS2308C · PROVED · Local blank score
Put J=n^(1/10). Choose L=4^ceil(log₄ J), h=1/L, m=√L, d=m h=√h. Let φ_i be the unit height triangular hat centered at x_i=ih for 1≤i<L. Use edges at distances between d and 2d. Take nominal conjugate drives c h(φ_i+ζφ_j) as in 2307B. Let F_i denote the true profile value and define a known divisor

    K_ij = h^−2 ∫∫ φ_i(t) φ_j(s) A₀(t−s) dt ds.

Its modulus is comparable to 1/d by constant sign on separated supports. Equivalently A₀(x_i−x_j) differs by relative O(h²/d²) by symmetry and Taylor, but use the exact divisor. Average the blank bit times conjugate ζ over private fourth roots and divide by (1−q)c² h⁴ K_ij. For β=η|g|² its conditional expectation is

    β [u_i conjugate(u_j) + F_i conjugate(F_j) b_ij] + O(h²/d + h d² + h² d),
    u_i = h^−1 ∫ φ_i F,

where b_ij is the ratio of the hat-averaged D kernel to K_ij. It satisfies |Re b_ij|≤C d², |Im b_ij|≤C d³ by B. Indeed the sharp-kernel ratio weight A₀/K_ij differs from one by O(h/d) and has average one. Subtracting the constant product F_i conjugate(F_j) from the variable part gains another O(h) by Lipschitz continuity. The D weight is O(d²), so replacing the profile by center values there costs O(h d²). The exponential survival error in unscaled probability is O(h⁶) as in 2307B, giving O(h² d). Conditional second moment is O(d² h^−5) since click probability is O(h³). All constants are uniform. Replacing F_i by u_i in the second term costs O(h d²). Retaining these same u_i across edges is essential: an independent O(h) phase approximation per link would be too large.

## CS2308D · PROVED · Sparse graph and charged error
Include edges of index difference m and 2m wherever possible. Connect every node directly to a backbone node in {m,2m,...,L−m} at distance between m and 2m if not already on it. Such a node exists for m≥6 by choosing a multiple one or two steps to the interior. Every node belongs to a triangle of consecutive m-spaced indices (extend twice in one available direction). There are O(L) edges and paths to a fixed backbone root of length O(1/d).

Use ceil(J⁸) matched blocks inside n, charging both windows. Draw a uniform edge and private phases before each measurement, after the nuisance has been set. Use inverse selection weighting on C's scores as in 2307C. For each rail the edge estimate has root mean square stochastic deviation

    O(√(L d² h^−5 / J⁸)) = O(h^(3/2))

from the average of its predictable means by conditional variance summation. This comparison is to a possibly random compensator, without conditioning on future gains. By C that average is

    βbar u_i conjugate(u_j) (1+b'_{ij}) + O(h^(3/2)),

where b' is the β-weighted average of b. It has real part O(h) and imaginary part O(h^(3/2)). The group floor bounds βbar below as in 2307C. Since |u_i−F_i|≤C h the leading modulus is uniformly separated from zero for large n.

## CS2308E · PROVED · Calibration rate
Estimate magnitudes √βbar |u_i| with the triangle formula of 2307D at each node. Clip edge moduli first to a fixed interval containing all leading moduli and bounded away from zero. Each magnitude error is O(h) in root mean square by D and Lipschitz continuity of the triangle formula there. Divide by the root magnitude for relative amplitudes. For phases use the unit complex direction of each estimated edge, with any unit fallback at zero. Relative to the direction of u_i conjugate(u_j) its root mean square error is O(h^(3/2)): the real multiplicative perturbation stays positive after adding one and changes no phase, while the imaginary perturbation and remaining errors have that order. Normalizing a complex estimate costs at most twice its absolute error divided by the nonzero target modulus. Multiply oriented unit directions along the path to the root. Telescoping and the triangle inequality in mean square root give total O(h) without assuming independent edges. The true u phases telescope exactly. Replace the u ratios by F ratios only at the path endpoints, costing O(h). Nearest-node extension and bounded radial clipping thus recover F/F_root with expected integrated squared error O(J^−2). No temperature or occupation estimator is used.

## CS2308F · PROVED · Signal risk and resources
Within the new input model the compressed terminal effect on a rail's one-electron source space is the scalar blank mean times identity plus qη times the source row projector. Indeed expanding the splitter field bilinear kills the cross terms by fixed charge and independent gauge-invariant ports. Pulling back local effects on independent rail seas preserves the product form for entangled sources. Matched subtraction therefore gives the 2306C signal primitive times q². The click upper bounds still follow from CAR and division by fixed q² changes only constants. Thus 2307E applies using E and the remaining blocks. Expected normalized gated half trace error is O(n^−1/10), with O(log log n) clock/gain pairs and one additional calibration pair.

For necessity the sharp filled step, unit profiles and constant efficiencies are allowed. On that submodel the 2301G–H argument still applies: marginal probabilities are fixed in the unitary family, joint derivative gains q² and joint probability dominates q² times the pure product-overlap contribution. The effect norm remains ≤1/4 by the action cap. Hence the adaptive lower power is unchanged. For the 2305 preset argument the fine-row noise floor only picks up the fixed factor 1−q and the coarse signal lower bound the factor q², so its order also persists. These lower bounds are for the uniform class. No optimal calibration count follows.

## CS2308G · NO-GO · Unanchored occupation
Allow a small unknown common energy translation of an otherwise centered sea. Translating both input spectra by δ and multiplying the profile by exp(−iδt) preserves all calibrated and signal laws exactly by 2307F since the splitter commutes with common modulation. For a translated step ∫r=δ. The normalized target changes for the baseline pair. Thus retaining the moment bound while dropping number balance altogether need not permit uniform recovery. This does not assert that balance is the only possible anchor.

## CS2308H · OPEN · Next distinction
[Checks](checks/control.py) test the graph and scaling, not the continuous proof. The independent splitter deliberately avoids Pauli blocking at injection. Determine the identifiable target for an actual excess excitation prepared on a thermally occupied channel rather than a separate source port. Specify the preparation map and the cost of rejected trials.
