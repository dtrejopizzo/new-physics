# Phase drift with no pilot shots
## Record check
[Design](DESIGN.md), [screen](bibliography/), [direct converse](../phase-2049-integrated-support/LAW.md), [survival](../phase-2036-slew-frontier/LAW.md), [signed moments](../phase-2035-programmable-risk/LAW.md), [intrinsic phase](../phase-2032-intrinsic-risk/LAW.md). The quintic coefficient, resolution, drift radius and burst extension were selected after analysis. Priority open.

## MD2050A · PROVED · Experiment and robustness
Use IS2049A with known equalized survival η=.996 and the same peak and slew requirement IS2049E. Before the balanced rotation apply an unknown relative phase δ_i in the early/late basis. Allow any fixed sequence, including sign-dependent errors, with average e_i=sin²(δ_i/2) at most ε=.0004 separately in each of the two groups of 50000 trials. Conditional on that sequence the preparations are independent. Mixtures of such sequences are included. This covers rms phase at most .04 radians per group by |sin x|≤|x|, or twenty complete flips per group with the rest ideal. It excludes errors reacting to measured outcomes.
The stored worst squared phase risk is below .006667 rad² against direct minimax risk above .006691. Thus the guaranteed relative reduction exceeds .35 percent. The bound on the sequence is an assumption. The estimator does not learn it or use extra shots.

## MD2050B · PROVED · Reduction to pair records
In the notation of IR2032A let τ=±1, P=V+τU, R=(A+C)/S, y=RU/V. By SL2034A the sign-corrected one-body matrix has equal diagonal b+P/2 and real cross entry P/2. A relative phase changes the balanced output means to η(b+(1−e_i)P), η(b+e_i P). The double probability η²b(b+P) is unchanged by rotation. These three numbers determine the two-bit law, hence it is exactly a random swap of independent ideal bits with probability e_i. The swapped bits need not be independent.
Rescale both bits X,Y by 1/η. Average τX and X−Y to form Uhat,Vhat. For positive Vhat report f(R Uhat/Vhat) clipped to [−.8,.8], f(x)=x−.075x⁵. Otherwise report zero. The common rescaling cancels.

## MD2050C · PROVED · Sign bias
Write m=E Vhat, n=E Uhat, s=1−2ε, and let J,D denote sum and difference of group mean swap probabilities. Then m=V(1−J)−UD≥sV because each P≥0. Also n=U(1−J/2)−VD/2. Thus for y'=Rn/m,
    |y'−y| ≤ ε(R/2+.8+.8²/R)/s ≤ Δ
where Δ is delta in H using 11<R≤.214927/.019048. This follows by expanding the numerator and using |D|≤ε, J≤2ε. In particular |y'|<.81. Reflecting θ and exchanging signs preserves the class so take θ≥0, allowing y' negative.

## MD2050D · PROVED · Centered records
Define B=(Vhat−m)/m, L=(R(Uhat−n)−y'(Vhat−m))/m. Let W(x)=x(1/η−x), b₁=.054. Each marginal variance differs from its ideal value by at most e_i P/η by the derivative of W. The covariance is −e_i(1−e_i)P². Hence each entry changes in absolute average by at most E=ε(.235/η+.235²) since V≤.215 and |U|≤.019050. This uses only group averages.
At |y'|≤z the variance of L is at most
    H(V,z) = [(R²+z²)W(b₁+V)+z²W(b₁)+(R+2z)²E+2ΔR·.019050/η]/(N s² V²).
Indeed the ideal sign covariance term is −2Ry'U(1/η−2(b+V)), nonpositive except possibly for y'<0 where |y'|≤Δ. Use concavity for balanced averages. The perturbation uses the absolute coefficient sum. For B replace the numerator by W(b₁+V)+W(b₁)+4E. Both bounds decrease with V. For |E LB| use the absolute ideal sign covariance bounded by .019050/η and the absolute variance sum below .26, adding 2E and 4E respectively as in H. Independent centered summands are now whole pairs with caps (R+2·.81)/(ηNs·.174) and 2/(ηNs·.174).

## MD2050E · PROVED · Ratio moments
Use the IR2032D recurrence with these pair caps and the variance bounds at V=.174,z=.81, giving L_j,B_j. On G defined by |B|≤.08, |L|≤.66 the ratio equals y'+e with e=L/(1+B), |e|≤.72. The exponential argument of IR2032D gives complement probability below T=10⁻¹¹. Globally |B|<7.
With d=.92, the code quantities a1,a2,a3 bound respectively |E_G e|, E_G e²−H(V,z), |E_G e³|. To see this expand the inverse powers 1,2,3 through the linear term in B, bounding the remainders by B² times 1/d, 5, 10 respectively by Taylor. Restore signed moments outside G using Cauchy–Schwarz and factors 8,15 or 22 (for the second moment the constant positive term may be retained on the whole space). Matching indices gives |E L²B|≤m_B L₂ and |E L³|≤m_L L₂ for summand caps m_B,m_L. The three pairings and all-equal terms give |E L³B|≤3L₂|E LB|+4m_L m_B L₂ as in PR2035E.

## MD2050F · NUMERICAL · Enclosed polynomial loss
[Code](checks/control.py), [output](experiments/control.txt). On 4000 phase cells [t,x] use the IR2032H lower sine and upper cosine to lower bound y by y₀ at t and lower bound V at x. Thus |θ−y'|≤.012, |y'|≤z=x+Δ and |θ−f(y')|≤β=x−f(y₀)+Δ since f is increasing and 1-Lipschitz on this range. The absolute linear coefficient in squared loss is at most 2β. The quadratic coefficient is at most (1−5a max(0,y₀−Δ)⁴)²+20aβz³ for a=.075.
Expand (f(y'+e)−θ)². The cubic coefficient is −20a y'³+20a(θ−y')y'²+120a²y'⁷. For degrees four through six use
    −20a y'²+10a(θ−y')y'+210a²y'⁶,
    −10a y'+2a(θ−y')+252a²y'⁵,
    −2a+210a²y'⁴.
Higher terms come from a²(y'+e)¹⁰. On 810 cells for |y'| bound the cubic magnitude by 1.16 and the remainder from degree four above by .15e⁴, retaining the fourth coefficient's sign. The code uses |y'|³≤|y'|². Add .15L₄/d⁴ and 3T to the loss through degree three. Rational rounding gives a bound below .006667. A preliminary .05 quintic coefficient with .001 phase cells failed to certify this drift radius. That failure concerns the bound only.

## MD2050G · NO-GO · Unrestricted drift
If independent unobserved ±π/2 errors with equal probabilities are allowed before mixing, their average deletes the off-diagonal entry in the single sector on every trial. Number sectors were already separate. The ideal direct pair occupation record then simulates the entire averaged state by preparing the corresponding number basis state, followed by known losses and any readout. The same simulation works adaptively by induction for the fixed balanced capture family. Hence mandatory storage after this dephasing cannot strictly beat the enlarged direct class in worst risk. This does not apply to an independently accessible phase reference or bypass.

## MD2050H · OPEN · Operational limits
The sufficient rms radius is not an optimal threshold. The bound does not certify the physical noise level, a stochastic process with only an expectation constraint, or noise during a noncommuting pulse. A decisive test is to pay for data certifying coherence when no deterministic drift cap is available. No device validation or universal advantage is claimed.
