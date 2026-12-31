# All-order inversion at rational log odds and a universal calibration channel
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1996 B–D](../phase-1996-entropy-inversion/LAW.md), [1993 A](../phase-1993-flagless-scores/LAW.md). Use 1996 notation with natural logs. The external classical input is that e is transcendental.

## SB1997A · PROVED · Rational plus logarithm
Put q=(1+b)/(1−b)>0. For each k, either triangular coefficient U=A_k or B_k of 1996D has the form

    U(q)=R(q)+S(q) log q,    R,S in ℚ(q),   q≠1.

Indeed take finitely many sites as in 1996C, using X. The diagonal entries of the reference are q^h/(1+q)^N for integer h between 0 and N. The Jordan perturbation has entries polynomial in the weights with rational functions of q as coefficients. In the resolvent trace integral of 1996B the square roots pair by cyclicity, leaving rational terms in the integration variable s with poles only at negative reference eigenvalues. Collect equal poles before partial fractions. Coefficients are rational functions of q, with denominators from eigenvalues, their differences, and normalization, hence regular for positive q≠1. Higher pole powers integrate to rational functions. Simple pole coefficients sum to zero by decay at infinity of order at least two. The resulting negative weighted sum of log eigenvalues cancels the common normalization logarithm and leaves only log q. The basis change from symmetric monomials to power sums is rational (1996C). This proves the assertion for both coefficients, including the differentiation defining B_k.

## SB1997B · PROVED · No exceptional order at rational log odds
Reversing all spins with X changes q to 1/q and preserves the transverse X experiment. Thus U is invariant. The displayed decomposition is unique since log q is not rational on an interval (otherwise a rational derivative would have a simple pole with nonzero residue at zero). Consequently R(1/q)=R(q), S(1/q)=−S(q).

Fix any nonzero rational r with q=exp(r) in range. This q is transcendental since a nonzero integer power of it equals a nonzero integer power of e. If U vanished then R+rS would vanish at this q and hence identically, by clearing rational denominators. Inversion gives R−rS identically zero too. Both functions would vanish identically, contradicting the nonzero trace limit in 1996D. This works simultaneously at every order. The trace case r=0 already holds. Thus each of the three raw curves individually identifies the weights at every known rational log odds in range, a dense explicit set. Any genuine exceptional log odds must be irrational. No lower bound on coefficient magnitudes follows.

## SB1997C · PROVED · Original bias from raw loss
The coefficient of λ² in L is a² times the one-site coefficient by 1996D. For a single unit weight the perturbed Bloch vector is (λ,0,b). Its cross entropy against the reference is unchanged because its diagonal is unchanged. The entropy of a qubit at radius u has derivative −atanh u by differentiation of the two eigenvalues (1±u)/2. Substituting u=√(b²+λ²) gives

    [λ²]L = a² atanh(b)/(2b),

with value a²/2 at zero. The series atanh(b)/b=Σ_{j≥0} b^(2j)/(2j+1) is strictly increasing for 0≤b≤1/20. Hence the raw loss germ self-calibrates the nonnegative bias at known amplitude scale and hidden weight. If negative biases are allowed only the magnitude is identified by this statistic.

## SB1997D · PROVED · One common local channel
Fix b*=tanh(1/32), so log odds is 1/16 and 0<b*<1/20. At every site independently choose X dephasing with probability 1/4, Y dephasing with probability 1/4, or replacement by the state of Z bias 2b* with probability 1/2. Each dephasing averages conjugation by the chosen Pauli and identity. On Bloch vectors this gives

    (x,y,z) ↦ (x/4,y/4,b*).

It sends every reference to the chosen thermal reference and each local signed Jordan direction P/2 to P/8. Since every score perturbation is an absolutely convergent sum of single-site directions tensored with the remaining reference, the transformed experiment has unchanged weights and amplitude λ/4. Apply also on the hidden site for F or L. Restriction commutes with this local processing. For inversion from V alone only visible processing is needed. A simpler variant sets b*=0 and uses 1996D directly. The nonzero choice demonstrates that inversion can also be guaranteed with a nontracial product background.

## SB1997E · PROVED · Normal extension and scope
Work between the input and output product reference representations, without identifying the two infinite factors. For a bounded output observable take its conditional expectations onto the first n sites by slicing the tail reference. Apply the finite Heisenberg channels and embed in the input algebra. These operators are uniformly bounded by the original norm and compatible under input tail slicing by reference preservation. Any ultraweak cluster point has those finite slices. They determine it uniquely since matrix elements between local vectors in the input product GNS space are determined by the slices and these vectors are dense. Hence the limit exists, is unital and completely positive by the same argument at matrix levels, and preserves the reference pairing. For an increasing bounded positive net, the difference between the image of its supremum and the supremum of its images is positive with zero faithful input reference expectation by normality of both references. Thus the map is normal. Evaluation on local observables and normality prove D on the entire algebra.

## SB1997F · PROVED · What the protocol buys
The raw loss curvature and one processed V curve identify the original bias and weight multiset for every allowed b by B–E and 1996D. The smaller open amplitude interval after scaling suffices for Taylor coefficients. Decreasing order fixes site labels. Equivalently one may use two loss germs if the full experiment is available. Processed data alone erase b exactly, as D shows for any two distinct biases with common weights. The protocol assumes exact entropy data, known local controls and access to the raw full and visible divergences for calibration unless b is supplied. It does not model an entropy measurement on a single copy. Preprocessing cannot remove the finite-shot obstruction of 1996F because it is a channel. The raw single-curve question at irrational log odds remains open. This does not establish that any exceptional zero exists.

## SB1997G · NUMERICAL · Controls
[Rational checks](checks/control.py) verify the local map on a Bloch basis and bracket the chosen bias and curvature by elementary series. [Output](experiments/control.txt) does not test transcendence or infinite products.
