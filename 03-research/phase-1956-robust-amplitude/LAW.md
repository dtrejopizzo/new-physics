# Sharp price of not knowing the amplitude
## Record check
[Design](DESIGN.md), [1955](../phase-1955-optimal-record/LAW.md), [screen](bibliography/). The record includes the random setting. No adaptation to the amplitude is allowed.

## RA1956A · PROVED · Dual envelope
Under 1955A suppose F*>0. Write y=u² and k(y)=2j(√y)/y=Σ_{n≥0} c_n y^n with c_n=1/((n+1)(2n+1)), B=k(1)=2 log 2 and L=log B. Extend at zero by k(0)=1. Each feasible procedure gives a continuous profile f(y)=2H(u)/u²=E[z² k(yz²)]. Let b be the pointwise supremum. It is continuous by uniform equicontinuity and bounded below by F*. Labeled mixtures give convex combinations. Define V=sup_f inf_y f(y)/b(y), y in [0,1], equivalently the open interval by continuity.

For a probability ν on amplitudes squared set M(a)=∫k(ay)dν(y). If

    ∫ sup_{0≤a≤1} k(ay)/M(a) dν(y) ≤ C

for every ν, then V≥1/C. Indeed f(y)≤sup_a k(ay)/M(a) times ∫f dν by positive mixing. Take sup then integrate to obtain ∫b dν≤C sup_f ∫f dν. For any adversarial probability π choose ν proportional to π/b. This proves the game bound by minimax (continuous bilinear pairing of probability measures with the compact convex uniform closure of the ratios, compact by Arzelà–Ascoli). Equivalently V=min_π sup_f ∫f/b dπ. A maximizing profile in the closure is approximable uniformly by feasible records. No general assertion of physical attainment under arbitrary resource restrictions.

## RA1956B · PROVED · Speed of the kernel scores
Use t=log k(a) in (0,L) and density w=k(ay)/M(a) relative to ν. Let h=∂_t log k(ay), p=E_w h, D=E_w h(1−h). Then ∂_t w=w(h−p). With μ(a)=a k'(a)/k(a), h=μ(ay)/μ(a) lies in [0,1] since μ increases by the variance identity for weights c_n a^n. We claim

    ∂_t h ≥ −(84/25) h(1−h)/(L−t).

For 0<y<1 let N have masses proportional to n c_n a^n for n≥1 and r=E y^N. The log derivative of μ with respect to log a equals E N−μ(a). Therefore

    −∂_t log h ≤ (E N−E[N y^N]/r)/μ(a)
                 ≤ E[(N−1)(1−y^N)]/μ(a) ≤ a(1−r)/((1−a)μ(a)).

Subtract one from N in both means before dropping the denominator r. For the final step, n c_n and (1−y^n)/n decrease for integers n≥1 by cross multiplication and averaging geometric powers respectively. Thus the law tilted by 1−y^N is dominated in mean by the geometric law proportional to a^n (negative covariance with a decreasing weight). Also k(ay)≥1+r(k(a)−1) since size biasing the positive-index series decreases its mean of y^n. Thus h=r k(a)/k(ay) gives 1−r≤B(1−h).

Finally a(L−t)/((1−a)μ(a)) ≤ (B−k(a))/((1−a) k'(a)) by concavity of the logarithm. Now

    (B−k(a))/((1−a) k'(a)) ≤ 12/5.

Compare coefficients at degree n−1. For n=1 the ratio is 6(B−1)<12/5. For n≥2 the numerator coefficient Σ_{j≥n} c_j≤1/(2n) by telescoping and the denominator is n c_n. The ratio is at most 15/8. Since B<7/5 this proves the claim. At y=0,1 the score is constant.

## RA1956C · PROVED · Integrated envelope
All derivatives on compact interior t intervals pass under the integral by uniform convergence. Put P(x)=x(1−x). Then

    p' = Var_w h + E_w ∂_t h ≥ P(p)−(1+(84/25)/(L−t))D,
    E_w (h−p)_+ ≤ P(p)−min(p,1−p)D.

The second line follows by subtracting the positive part from h(1−p) on either side of p. Integrating the positive derivative of w bounds the envelope in A by 1+∫ E_w (h−p)_+ dt by continuity at the endpoints and Tonelli.

Compare p with q(t)=1/(1+exp(L/2−t)), so q'=P(q). Put δ=p−q and W=1−P(q(0))/P(q). Then W≥0, vanishes at both ends and W'=(1−W)(1−2q). Since L<1/3, W≤sinh²(L/4)<1/100 and |W'|≤(101/100)L/4<9/100 using |tanh x|≤|x|. In particular W≤(9/100)(L−t). Integrate W'δ by parts and use the lower bound on p'. Expanding P(p)−P(q)=(1−2q)δ−δ² yields

    ∫(P(p)−P(q)) dt
      ≤ ∫ [−(1−W)δ² + W(1+(84/25)/(L−t))D] dt.

Indeed replace (1−2q)δ by W'δ+W(1−2q)δ. The derivative terms with W cancel the linear terms after integration. Boundary terms vanish by bounded δ. The coefficient of D is below 0.313. Meanwhile (1−W)δ²+min(p,1−p)D ≥ (0.45−1/(16·0.99))D since min(q,1−q)>0.45, 0.99δ²−|δ|D≥−D²/(4·0.99) and D≤1/4. Thus ∫ E_w(h−p)_+ dt ≤ ∫ P(q) dt = (√B−1)/(√B+1). This proves A with C=2√B/(1+√B). The argument used the full continuum of amplitudes.

## RA1956D · PROVED · Sharpness
Consequently V≥(1+1/√B)/2. Take 1955B with axis 1 of strength ε and weight √B/ε², axis 2 of strength one and weight one. Ignore common normalization. Profiles converge uniformly to √B and k(y). Every record is dominated simultaneously by a fixed mixture of these two axis measurements by the squared coordinate bound in 1955B, padding unused mass. In the limit a mixture with first weight λ has endpoint ratios λ+(1−λ)/√B and λ/√B+1−λ. Their smaller value is maximized at λ=1/2, which also achieves that floor throughout by monotonicity on either side of k(y)=√B. Uniform convergence and positive limiting denominator transfer the minimax limit. Continuous strengths and infinitely many axes follow by the smoothing and small tail construction in 1955C, using uniform continuity of k and bounding the tail contribution by B times its unnormalized mass. This proves sharpness across experiments. Equal mixing of endpoint designs is not asserted optimal in general.

## RA1956E · NUMERICAL · Controls
[Exact rational script](checks/control.py) brackets the constant by the atanh series and checks scalar margins. The proof of the minimax value does not rely on sampling.
