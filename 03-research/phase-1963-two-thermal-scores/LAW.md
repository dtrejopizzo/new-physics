# Two transverse questions on an extensive thermal factor
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1962](../phase-1962-thermal-registers/LAW.md), [1960 C](../phase-1960-factor-memory/LAW.md). The question count is two independently of memory and temperature.

## TT1963A · PROVED · Model and exact quadratic reduction
Use the faithful infinite product s of identical qubits (I+bZ)/2, 0<b<1, on the Powers factor of 1962. For P=X,Y let

    S_P = Σ_{j≥1} 2^(−j) P_j,    h_P(T)=c s({S_P,T})/2,    0<c<√(1−b²).

These bounded operators converge in norm. The sign inputs s±u h_P, 0<u≤1, are mixtures of the corresponding site perturbations in 1962 with hidden index of law 2^(−j). In particular |h_P| in the sense of order domination is bounded by αs, α=c/√(1−b²)<1, by checking the rescaled single-site densities. The site index is never supplied to the encoder or decoder. The transverse digit laws under s are independent fair signs within either basis, so each S_P is uniform on [−1,1]. Borel digit recovery away from null dyadic boundaries gives every local P_j. The scores generate the type III factor and rotate into one another under modular flow. Also s([S_X,S_Y])=2ib/3.

Store before learning the uniform question P with arbitrary standard Borel classical memory and d coherent levels under 1957 conventions. For the effective POVM E after disclosure let z=d(h_P E)/d(s E), and use the bounded real report a=z/c. With E[g] denoting integration of a report function, define

    Q=E[a²]−E[a] S_P−S_P E[a]+S_P² ≥ 0.

Positivity follows by adding the POVM Schwarz remainder to (E[a]−S_P)². Then s(Q)=1/3−∫z² d(s E)/c² by the symmetric derivative identity. The unrestricted Fisher maximum F*=c²/3 is attained by spectral readout. For equal signs labeled ±1 the posterior mean is exactly uz. Thus the reduction of squared prediction risk from the uninformed value one is u² times the Fisher value at zero, at every amplitude. This is a single, amplitude-independent measurement objective (the optimal numerical predictor uses u). Denote by Δ_d the infimum over strategies of the mean s(Q) across the two questions. The fractional deficit for both criteria is 3Δ_d.

## TT1963B · PROVED · Transfer on a finite prefix
Replace only the first n factors of s by normalized trace to form t_n. The operator comparison of local densities gives t_n≤(1−b)^(−n) s on positive elements. No global trace comparison is used. Let S_{P,n} be the first n terms and Q_n the same error operator with that target, keeping a and E unchanged. In the dilation of the POVM the error seminorm is the norm of (a W−W S_P) on the state vector, where W is the dilation isometry and a acts by spectral multiplication. The triangle inequality therefore gives

    √t_n(Q_n) ≤ (1−b)^(−n/2) √s(Q) + 2^(−n).

This holds in the GNS representation of t_n, or directly by the positive quadratic form of the dilation. Under t_n the prefix commutes with the state. In the experiment with a maximally entangled prefix reference and unchanged thermal tail, measuring the conjugate P basis on the reference prepares uniform P words on the prefix (complex conjugation matters for Y). The decoded a and the encoded midpoint have mean squared difference t_n(Q_n), by expanding moments and using the trace on that prefix.

## TT1963C · PROVED · Coherent lower bound and attainable upper bound
Let M be the memory. For each question the midpoint words are spaced by 2^(1−n). Round a to the nearest allowed midpoint with clipping. Its integer word error J obeys E|J|≤1/2+2^(n−1)√t_n(Q_n). Conditional word entropy given M in bits is at most log₂ 3+E|J| by data processing and comparison with 2^(−|j|)/3. The conjugate X,Y word bases are mutually unbiased. The uncertainty inequality proved in 1960C gives a sum of at least n−log₂ d even with unlimited classical labels. Combining B and Cauchy–Schwarz for the mean thermal error Δ of the strategy yields

    n−log₂ d ≤ 2 log₂ 3 + 2 + 2^n (1−b)^(−n/2) √Δ.

Hence with n=ceil(log₂ d)+7 and k=floor(log₂ d),

    ((1−b)/4)^n ≤ Δ_d ≤ 4^(−k)/3.

The lower bound uses 7−2 log₂ 3−2>1. For the upper bound store the first k qubits and measure their requested prefix. Its posterior score is c times the midpoint since the remaining directions have zero mean. The tail variance is 4^(−k)/3. Thus finite d always incurs positive loss, and coherent storage alone approximates the optimum. The powers bracket the decay between a constant times d^(−2+log₂(1−b)) below and a constant times d^(−2) above. They match at b=0, where the algebra instead has a tracial product state. For positive b the sharp exponent is OPEN.

## TT1963D · PROVED · Shannon limits of the result
Write H*(u) for the best conditional sign mutual information in nats after question disclosure with full input access and H_d(u) for its finite-memory counterpart, allowing redesign at each u. For any fixed effective readout H=E j(uz) with j from 1953. The series yields

    H*(u)−H_d(u) ≥ u² c² Δ_d/2 − u⁴ α⁴/(12(1−u²α²)).

Indeed spectral readout gives at least u² F*/2 and the second term bounds all readout remainders. This is strictly positive for sufficiently small positive u at each fixed d. Conversely simulate any full readout on the k retained spins with thermal tail appended. The baseline output law is unchanged, and the difference of posterior scores is bounded by α 2^(−k) by the omitted direction order bound. By the derivative of j this gives

    H*(u)−H_d(u) ≤ u atanh(uα) α 2^(−k).

The simulation uses only a POVM on the retained spins by slicing the tail. These estimates do not show a strictly positive gap at every fixed amplitude for all d. No identification of Shannon and quadratic optimizers is assumed.

## TT1963E · NUMERICAL · Controls
[Checks](checks/control.py) verify finite prefix trace domination, midpoint variance and dimension arithmetic. Real inequalities and infinite products above do not rely on truncation evidence.
