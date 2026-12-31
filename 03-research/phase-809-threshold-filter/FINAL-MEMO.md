# CLOSED · Uniform collapse of passive information at the quarter turn

## Record check

[807 MVR2–3](../phase-807-moving-reference/FINAL-MEMO.md) bounds short windows and fixed block lengths. [808 LRF1–4](../phase-808-long-reference/FINAL-MEMO.md) leaves a nonuniform constant at the quarter turn. [805 CPF2](../phase-805-collective-phase-frontier/FINAL-MEMO.md) controls the single-shot likelihood. Here the adverse path law changes. Its third harmonic is exactly zero after every prediction. [Search limits](bibliography/README.md), [exact checks](checks/filter.py), [receipt](experiments/filter.txt). Priority OPEN.

## THF1 · PROVED · A single rate across all step caps

Keep the entire MVR1 experiment, including private assignments, predetermined paths, fresh input states, paid pilots, known response for design and adaptive classical control of passive counting. Let N≥m≥2, T∈[0,1] the optimal disk-center trace per shot, d the maximum inter-shot phase step in radians within a block. Define

    B = N T cos²(d) min(1,mT,T/d)    for 0≤d<π/2,
    B = 0                              for d≥π/2.

Omit T/d at d=0. Uniformly in all displayed parameters the minimax squared chord risk for an angle and integrated squared chord risk modulo rotation for the LPM1 unit Hölder field respectively have orders

    min(1,1/B),      min(1,B^(−2β/(2β+1))+1/(Bh²)).

The comparison constants can depend on β. At B=0 both orders are constant. This is a risk equivalence, not an identity for Fisher information.

Indeed MVR3 covers the threshold and above. At cos d≥1/4096 in the subcritical range LRF1 applies with the single fixed upper cap arccos(1/4096), so the factor cos²d changes only universal constants. Below that cosine and before the threshold, d>1 gives B=NT²cos²(d)/d. Paired random ordering in MVR2 supplies the upper bound. The remaining necessity follows from THF2–3 and the continuous prior argument of LRF4. The cutoff 1/4096 is a proof convenience only.

## THF2 · PROVED · Exact finite recursion for a least-favorable-rate prior

Write c=cos d with 0<c≤1/4096. Start each block uniformly and independently on the circle. At each step independently add zero with probability r/(1+r) and otherwise add ±d with equal conditional probabilities, where r=3c−4c³. Sample the whole path before the experiment. Since cos(3d)=−r, the third increment moment vanishes. Its first two moments are real and equal to

    k=(r+c)/(1+r),     l=(r+2c²−1)/(1+r).

Then 0<k≤4c≤1/1024 and −1+k≤l<0 since r+2c²≥c. The second moment can remain close to minus one for many shots.

Given a transcript prefix let the predictive first three moments of exp(iδ) be kx,y,0. At the first shot x=y=0. Relative to the adaptive midpoint kernel the likelihood for an outcome conditional on δ is

    1+u exp(−iδ)+conjugate(u) exp(iδ),

where 2|u|=a≤1, midpoint expectation E₀u=0, E₀a²≤T. The requested phase enters only by a unit factor in u. This follows by expanding the planar likelihood of CPF2, including cells with no signal. Write

    L=1+2k Re(conjugate(u)x).

The conditional observation law is L times midpoint. Multiply by the first and second harmonics, integrate and predict through the next independent increment. This gives exactly

    x'=(kx+u+conjugate(u)y)/L,
    y'=l (y+k u x)/L.

For a last shot one may append a dummy increment. No fourth or higher moment can enter because every prediction kills the third moment. In particular |x|,|y|≤1, since x is the preceding posterior first moment. Also L≥1−k. This holds at arbitrary transcript-dependent settings. No moment closure approximation is used.

## THF3 · PROVED · Uniform derivative bound

Use the smooth real vector parameter of LRF2–4. At every possible prefix let the requested angle have gradient norm ≤D. Differentiate holding the prefix fixed, so ||∇u||≤aD/2. Write X=||∇x|| and Y=||∇y|| in the complex Euclidean norm. Let E denote the law of actual observations at the parameter, conditional on the past when applied to the next shot. We prove by induction in unconditional expectation

    E |x|² ≤8T,      E X² ≤32T D²,      E Y² ≤2 D².

For the first two estimates use ||∇L||≤ka(X+D). Integrate the squared numerator divided by L against midpoint. This gives E|x'|²≤4k²|x|²+4T. Likewise for X' use the numerator gradient minus x'∇L before dividing by L. Its norm is at most 2kX+a( D+Y/2+kD). Squaring and using 1/L≤2 gives

    E (X')² ≤ 16k²X² + 16T D² + 4T Y².

Here 8(1+k)²≤16. These inequalities propagate the first two bounds.

For the weakly damped second moment, put v=(y+k u x)/L and R=k∇(u x)−v∇L. We have |v|≤1 as a posterior moment, |v−y|≤3ka, and ||R||≤2ka(X+D). Conditionally,

    E (Y')² = l² E₀ [ ||∇y+R||² / L ].

The linear contribution needs centering. E₀(1/L)≤1+2k²T follows by expanding 1/L=1−(L−1)+(L−1)²/L. The part k∇(u x)−y∇L has zero midpoint mean, because u is centered at every requested angle. Thus ||E₀ R||≤3k²T(X+D), and using |1/L−1|≤2ka gives ||E₀(R/L)||≤7k²T(X+D). Also E₀ ||R||²/L≤8k²T(X+D)². Apply 14Y(X+D)≤7Y²+7(X+D)². It follows that

    E (Y')² ≤ l² [(1+10k²)Y² + 32k²T(X²+D²)].

Since (1−k)²(1+10k²)≤1−k and 32k(32+1)≤2, the third bound propagates. All three initialize at zero and reset at every block.

Finally the visible conditional trace Fisher information is E₀||∇L||²/L≤4k²T(X²+|x|²D²). Its expectation is at most 160k²T²D². Conditional scores have mean zero. Summing over N shots bounds total visible trace by 2560NT²cos²(d)D², independently of block length, parameter dimension or classical adaptation. LRF4 now applies without any parameter-dependent cap constant. The prior is supported on permitted paths, so the resulting Bayes lower bounds apply to worst-case paths.

## THF4 · PROVED · Joint limit and scope

For d tending to π/2 from below and m≥2 the scalar consistency condition is exactly NT²(π/2−d)² tending to infinity, since 2s/π≤sin s≤s on that interval. For the field multiply this expression by h². The criterion follows from both sides of THF1 and h≤1/2. In particular a very long record alone cannot compensate for an arbitrarily fast approach to the threshold.

The receipt tests the moment constraints and conservative induction constants on a rational grid and compares the finite recursion in unnormalized form with a longer Fourier expansion for real likelihoods. The analytic bounds cover complex adaptive phases. The test does not establish optimal constants or laboratory feasibility. The entire converse uses classical counting before each subsequent shot. Next test whether a protected quantum record across attempts changes this rate at matched resources.
