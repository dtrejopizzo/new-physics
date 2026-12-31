# A limit on prior optimization
## Record check
[Design](DESIGN.md), [screen](bibliography/), [previous cuts](../phase-2040-coupled-support/LAW.md), [priced comparator](../phase-2036-slew-frontier/LAW.md). Prior optimization and its converse were added after sign splitting alone failed to change the rounded floor. The physical ordering remains open. The negative result closes only the method question.

## SR2045A · PROVED · Experiment
Keep PA2039A and PR2035A, two direct counted ports with arbitrary parallel delays and clocks in [0,1], fixed minimum-rms gates, classical feedback and 100000 fresh captures including calibration. Restrict the unknown stationary nuisance to the PR2035A path at each phase. This gives a lower bound on worst squared phase risk because the full parameter box includes that path.

## SR2045B · PROVED · Oriented roofs
In CS2040F fix each sign σ before bounding excess t and absolute path derivative u. Upper bound u+pt using only the support of σd+pt with d the signed derivative. Intersect with u≥0 and t≥0. Each resulting polygon includes its true signed branch. Use the product of the two corresponding different polygons and cut by CS2040E. In the reverse edge pass exchange both polygons and their score slopes. The information score is invariant under simultaneous derivative reversal and row exchange. Maximizing over four branches and reflecting negative phases by conjugation gives the even step upper bound V with 80 slabs per half. Only independently valid single cuts are minimized.

## SR2045C · PROVED · Cost of a prior
Write w=0.8 and let a real normalized prior amplitude f belong to H¹₀(−w,w). Integration by parts against f² times the record likelihood yields unit covariance of estimation error with joint score. Boundary terms vanish and the parameter score has zero conditional mean. The squared prior score integrates to 4∫|f'|² since f' vanishes almost everywhere on the zero set. Fresh conditional scores are orthogonal, including randomized controls. Thus Cauchy–Schwarz gives inverse denominator risk floor with
    D(f)=∫ (4|f'|²+100000 V f²).
The denominator uses an upper envelope, not actual information.

## SR2045D · PROVED · Improved test
Put t=πθ/(2w), f=(cos t+c cos 3t)/√(w(1+c²)). Orthogonality gives derivative cost π²(1+9c²)/(w²(1+c²)). On x=|θ|/w the induced density has cosine coefficients (1+c²,1+2c,2c,c²)/(1+c²) at frequencies 0,π,2π,3π by product expansion. Section H at c=.06 gives risk above .006379 rad².

## SR2045E · PROVED · All priors
Take φ=cos t+.04 cos 3t positive inside since r=cos 3t/cos t=2cos(2t)−1≥−3. For smooth compactly supported f expand the square and integrate the cross term to obtain
    D(f)=4∫φ² |(f/φ)'|²+∫(100000 V−4φ''/φ) f².
The second multiplier is 100000 V+(π/w)²(1+.36r)/(1+.04r). It is bounded, so the lower inequality after dropping the square extends by H¹₀ density. This argument does not require even priors.

## SR2045F · NO-GO · Fixed envelope
Section H bounds the multiplier below by 153.754 everywhere up to slab boundaries. Therefore every such inverse denominator is below .006504, strictly short of the SF2036F upper certificate .006669 with .996 common survival. Selecting any prior, even one localized on a subinterval, cannot settle the comparison by this envelope and unweighted score inequality.

## SR2045G · OPEN · Physical ordering
This places no upper bound on actual direct minimax risk. A stronger coupled information envelope, a different nuisance path or a better stored estimator could change the verdict. Test simultaneous support inequalities next.

## SR2045H · NUMERICAL · Reproduction
[Code](checks/control.py), [output](experiments/control.txt). Inherit CS2040H interval padding and clock proof. Add all negative slopes from −34 to −15 thousandths and use equal cut indices 21 through 27. Integrate each cosine through degree 40 with outward π and alternating tail (arguments ≤3π). For E lower bound r at each right endpoint by the degree 22 cosine lower polynomial using upper π. At x=1 the same polynomial is below −1 by the first omitted term minus the next, exceeding the possible overshoot error in magnitude (π uncertainty squared). The rational fraction increases with r. Use upper π for negative curvature and lower otherwise. An initial .065 trial wrongly required positive numerator near the boundary and failed its assertion. Only the denominator must be positive. The final test uses .04 and signed rounding. Trial selection is exploratory.
