# Thermal compression after exchange and an asymptotically sharp power
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1967 C](../phase-1967-thermal-coding/LAW.md), [1970 A](../phase-1970-suffix-tilt/LAW.md), [1973 A](../phase-1973-lacunary-converse/LAW.md), [1975 E](../phase-1975-thermal-roof/LAW.md), [1980 B–D](../phase-1980-recursive-exchange/LAW.md). The cutoff acts after the common change of basis. Its error is estimated before converting the spin residuals to Shannon regret.

## CE1981A · PROVED · Statement
For each fixed 0<p<1/2 assume λ>0, λ/p≤1/8 and 12λ(1−p)/p≤1. Use the infinite thermal pair of 1980. Write β₋,β₊ for the liminf and limsup as d grows of −log₂ Δ(d)/log₂ d. Here Δ is optimal mean Shannon regret in nats at coherent dimension d with free classical labels. Let h be binary entropy, K(q) the binary relative entropy to p in bits, q_a the largest q in [p,1/2] with K(q)≤a and F(a)=a/h(q_a). Suppress dependence on p. For every exchange power α of 1980A with θ<1,

    F(2) < F(α) ≤ β₋ ≤ β₊ ≤ F(4).

The diagonal label optimum of 1970A has exponent F(2). Thus at every fixed positive polarization in the stated signal regime, the unrestricted optimum beats that class by a power. This includes the entropy saturation boundary. Use stronger earlier upper bounds where applicable. Moreover with L=log₂(1/p) tending to infinity,

    0 ≤ F(4)−β₊ ≤ F(4)−β₋ = O(1/(log₂ L)²),
    β₋−F(2) ∼ β₊−F(2) ∼ L/(log₂ L)².

The memory limit is always taken first. Signals may vary with p within the stated hypotheses. This does not imply a uniform estimate at a fixed memory size or existence of a single exponent for fixed p.

## CE1981B · PROVED · Composing the two storage operations
Choose n retained spins before compression, m and the recursive rotation V as in 1980D, independently of the final memory budget. Against either full transverse spin the rotated prefix estimate S has root intertwining error e_n=O(2^(−αn/2)). The baseline after discarding the suffix is exactly ρ, the n-site thermal product, since V conserves total excitation. No independence under a signed hypothesis is required.

When q=q_α<1/2 set l=ceil(nq), Q the weight ≤l projection and P the weight ≥l projection. The second channel has success Kraus map Q into its range and one map |flag〉〈x| per rejected word x into a common orthogonal flag. Its stored proxy is Q S Q on success and zero on the flag, of norm ≤1. The success residual is −Q S(I−Q). Its squared thermal norm is at most Tr ρ P. The sum of squared failure residuals is Tr ρ S(I−Q)S ≤ Tr ρ P since (I−Q)S=(I−Q)SP by the single-flip property and ||S||≤1. Exponential Markov gives Tr ρ P≤2^(−nK(q))=2^(−nα).

In the composed dilation insert the intermediate proxy between the two errors. The first error retains its norm by the second isometry. The second error is evaluated in ρ exactly by the baseline identity. Thus each combined root error is at most e_n+√2·2^(−nα/2). The two compressed proxies are valid inputs to the common forward construction of 1975E, including the norm constraint ≤√R there. Hence the mean regret is O(2^(−nα)). Applying a scalar tail bound directly to a nonlinear posterior would require a separate argument.

## CE1981C · PROVED · Memory accounting and strictness
The success dimension plus one flag is at most 2^(nh(q))/q by 1967C. Take n=floor(log₂(qd)/h(q)). If q_α=1/2 omit the cutoff and take n=floor(log₂ d). This proves β₋≥F(α), with no external label needed. The cap F(4) follows from 1973A.

Write c=−log₂(1−p) and t=L−c. Then K(q)=tq+c−h(q). Below saturation q>p, K'=t−h'>0. The derivative of K/h has numerator K'h−Kh'. This is positive since K(q)<(q−p)K'(q) by strict convexity and h(q)>q h'(q) by h−qh'=−log₂(1−q)>0. Above saturation F(a)=a and the join is continuous. Thus F is strictly increasing. Since arbitrarily large fixed spacer counts make θ<1 at each fixed p<1/2, one has α>2 and the strict separation follows. In fact θ≥2b(1+b)2^(−g) and θ≥√(1−b²). For b≥1/2 the former exceeds 2^(−g−1), and for b<1/2 the latter does, so α<4.

## CE1981D · PROVED · Absolute squeeze at strong polarization
Take g=ceil(L/2). Then θ≤6·2^(−L/2) and for sufficiently large L,

    4>α≥2+(L−2 log₂ 6)/(L/2+2)=4−O(1/L).

Uniformly for a in [2,4] the cutoff is unsaturated for sufficiently large L since K(1/2)→∞. The identity tq_a=a+h(q_a)−c first gives q_a=O(1/L) and q_a≥1/L for large L. Using h(q)≤q log₂(e/q) then gives q_a=a/L+O(log₂ L/L²). Thus uniformly

    h(q_a) ∼ a log₂ L/L,   h'(q_a)=O(log₂ L),    K'(q_a) ∼ L.
    F'(a) = [t(−log₂(1−q_a))−c h'(q_a)]/[h(q_a)² K'(q_a)]
          ∼ L/[a ln(2) (log₂ L)²].

Indeed the numerator is a/ln(2)+o(1) by the logarithm expansion with remainder O(q_a²) and c=O(2^(−L)). Integrating from α to 4 bounds the absolute width by O(1/(log₂ L)²). Integrating from 2 to 4 gives F(4)−F(2) ∼ L/(log₂ L)² since the integral of 1/(a ln 2) there is one. Squeezing proves both conclusions. The same limits apply to the envelopes separately even if the liminf and limsup differ.

## CE1981E · PROVED · Fixed example and limits
At p=1/4096, λ=1/65536, g=8, phase 1980 gives θ<3/64. Since (64/3)^5>2^22, α>2+44/45=134/45. Use the fixed trial cutoff q=1/3 instead of solving K(q)=α. Here h=log₂3−2/3<23/25 by 3^75<2^119, and K≥4−h>3. The proof of B–C works with min(α,K), giving

    β₋ > (134/45)(25/23) = 670/207 > 3.23.

The diagonal power is below 20/7 and β₊<25/6 by 1980E. This is a bound on powers and gives no crossover memory size. The construction admits global many-body control, discards an environment and uses one erasure flag. Neither a fixed bandwidth nor a physical electron implementation is included.

## CE1981F · NUMERICAL · Controls
[Checks](checks/control.py) verify integer comparisons, dimensions including the flag, and both residual sums by exact weighted word enumeration. [Output](experiments/control.txt). The ordered limits are analytic.
