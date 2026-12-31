# Cost of transferring a thermal error along an orbit
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1969B–D](../phase-1969-orbit-converse/LAW.md), [1973E](../phase-1973-lacunary-converse/LAW.md). The common-path extension below was added after deriving the full-period bound.

## OB1974A · PROVED · Exact scalar price
Keep the small-signal pair of 1973. Write N=2^n, ρ the first n thermal spins with excited probability p<1/2, and τ=I/N. For a prefix density a the smallest scalar transferring every positive quadratic error Q by Tr(a Q)≤c Tr(ρ Q) is

    c(a)=||ρ^(−1/2) a ρ^(−1/2)||∞.

Indeed the inequality is equivalent by rank-one tests to a≤cρ. The factor persists with the same independent tail by tensoring and testing prefix errors. For the all-excited vector v, put z(a)=〈v,a v〉. Then √c(a)≥p^(−n/2)√z(a)≥p^(−n/2)z(a). This tests the scalar method only. The worst Q need not arise from any physical decoder.

## OB1974B · PROVED · Full periods
Let S=Σ 2^(−j) P_j on this prefix for P=X or Y and U(t)=exp(it S). Every seed a, pure or mixed, satisfies

    ∫₀^{πN} √c(U(t)aU(t)*) dt ≥ π p^(−n/2).

The P eigenvalues are −1+(2k+1)/N for k=0,…,N−1 by binary expansion. The period average removes all off-diagonal entries in this basis since the frequencies are nonzero integer multiples of 2/N there. Every P eigenvector has squared overlap 1/N with v by the single-site overlaps. Hence the average z is 1/N regardless of seed. Apply A. Starting phase shifts and probability mixtures preserve the bound. In particular optimizing the sine-product estimate alone cannot remove this cost.

## OB1974C · PROVED · Shorter paths and mixtures
Let a_l be any probability ensemble averaging to τ, including the uniform orbit of 1969B. For any common measurable unitary path V(t) of duration L,

    A_l=∫₀^L √c(V(t)a_l V(t)*) dt,
    (E A_l²)^(1/2) ≥ E A_l ≥ L p^(−n/2)/N.

The average density remains τ at every time. Apply A and Tonelli, then Cauchy–Schwarz. This includes arbitrary common pulse sequences when one uses this unweighted integrated scalar price. With nonnegative common time weights replace L by their integral. A pointwise lower coverage E a_l≥βτ gives the same result multiplied by β. A small additive trace error alone does not imply this coverage: (I−vv*)/(N−1) has trace distance 1/N from τ and zero v mass. Label-dependent paths are outside the common-path conclusion.

## OB1974D · NO-GO · Exponent obstruction
Consider exactly the sufficient-error budget of 1969B: multiply the thermal error guarantee C√g by the integrated scalar price, requiring that product to be bounded or even 2^o(n) for durations L=2^{n−o(n)}. This includes the root mean square variant in C with β=2^{−o(n)}. At trial regret g=2^(−αn), the budget is at least

    C 2^{(log₂(1/p)−α)n/2−o(n)}.

Thus its success requires α≥log₂(1/p). The same necessary threshold holds for the full-period majorant in B. At dimension scale log₂ d=n+o(n) this is a floor on the upper exponent this argument could certify. At p=1/4096 it is 12, already worse than 25/6 in 1973. Subexponential changes in the integration horizon cannot repair it. This does not lower bound the actual transferred error, which may exploit cancellations or stronger information about Q.

## OB1974E · PROVED · Scope control
Scalar domination can overcharge even an exact identity test. For Q=I the true ratio is one throughout, whereas the mean price in C grows exponentially for p<1/4 even after division by L. More generally, if only the ensemble mean squared error at one time matters, retain Q before averaging. The exact worst ratio then equals c(τ)=1/(Np^n) by A and the least eigenvalue. This also shows that replacing the ensemble by τ before scalar domination still costs an exponential. Neither test rules out using the two simultaneous intertwining identities before taking absolute values.

## OB1974F · NUMERICAL · Controls
[Exact checks](checks/control.py) verify dyadic frequencies, period residues, uniform overlap weights and rational price comparisons through eight sites. See [output](experiments/control.txt).
