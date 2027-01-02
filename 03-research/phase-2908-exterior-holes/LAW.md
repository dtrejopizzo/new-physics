# Local invisibility with finite excitation energy
## Record check
[Design](DESIGN.md), [screen](bibliography/), [thermal gates](../phase-2907-thermal-gates/LAW.md), [window blockade](../phase-2904-window-blockade/LAW.md). Reopen 2907-7. The construction controls the negative-frequency holes of an otherwise filled sea and the positive particles separately.

## EH2908A · CONDITIONAL · Quantifiers
Fix any bounded interval I and four orthonormal smooth compact positive-band columns U. Use the attempted addition instrument with no pre-aperture rotation or access to an environment. Give the receiver the herald and the entire algebra on I on success. Fix 0<α<1, β>0 and any C₋>0. There exists a fixed gauge-invariant pure quasifree bath with some strictly positive vacancy v and finite excitation energy relative to the sea. Its negative hole form is bounded by C₋ times the multiplier exp(−β|f|^α) on negative frequencies. The positive particle form has the same type of bound for some finite C₊. This bath erases every normalized two-particle addition in the four columns, including all disk inputs. Thus for floors a≤v the worst-case squared disk risk is exactly one. No prescribed large vacancy, uniform energy budget or stationary equilibrium is asserted.

## EH2908B · PROVED · Exterior test functions
Choose α<γ<1. There is a smooth compact nonnegative unit-integral bump with Fourier decay ≤C exp(−c|f|^γ). Indeed convolve uniform probabilities of widths j^(−1/γ), j≥1. The sum of independent bounded variables converges absolutely with bounded support; its characteristic function is the product of sinc factors. At least floor(|f|^γ) factors have |f| times width ≥1, each bounded by 1/π in modulus using ordinary frequency. The product is integrable with every polynomial weight, hence Fourier inversion gives the claimed smooth density. Translates, positive dilations and fixed modulations retain this decay with changed constants. Their finite linear span with support outside the closed interval is dense in exterior L² by smoothing compactly supported continuous functions with shrinking bumps and approximating the convolution by Riemann sums in L².

The map g↦U* g from this span onto four coordinates is surjective. Otherwise a nonzero combination of compact-band columns would vanish off I, impossible by analytic continuation. Choose a column map B of exterior test functions with U*B=I₄.

## EH2908C · PROVED · Equalized exterior holes
For exterior test functions define the seminorm q(g)=||1_{f<0} exp(β|f|^α/2) ĝ||₂. It is finite by B. There are four exterior orthonormal columns K orthogonal to B and U with arbitrarily small q per column. To see this, take four disjoint normalized exterior bumps and modulate each to frequency R→+∞. Their q tends to zero by the decay bound after translation. Their overlaps with B and U tend to zero by the Riemann–Lebesgue lemma. To correct the overlaps exactly, use a fixed linear right inverse on the finite-dimensional image of g↦(B*g,U*g) on the test span, obtained by choosing preimages of a basis. Subtracting the correction costs vanishing L² and q norms. Gram normalization tends to identity and preserves the constraints.

Take c>0 small with c²B*B<I₄ and put

    G=cB+K(I₄−c²B*B)^(1/2).

Then G*G=I₄ and U*G=cI₄. By choosing c small then K as above, ensure Σ q(G_j)²≤C₋. All four G columns retain exterior support. This equalization removes any information in the success frequency.

## EH2908D · PROVED · Sea and energy
Let V be the finite-dimensional positive-frequency span of U and P₊G. Write P_V for its projector. Use as hole projection

    L=P₊−P_V+GG*.

The summands P₊−P_V and GG* are orthogonal, so the particle covariance 1−L is a projection. In the finite subspace V plus the span of P₋G this simply replaces the occupied orbitals by another Slater configuration, leaving the sharp sea on the orthogonal complement. No trace of the infinite sea is required. The negative hole compression is P₋GG*P₋, bounded by the required multiplier by weighted Cauchy–Schwarz and C. Positive occupations are dominated by P_V. An orthonormal basis of V has finite positive weighted norms by B and compact spectral support of U. Cauchy–Schwarz gives a finite C₊. Relative energy is the sum of integrals of h|f| against the positive particle and negative hole diagonals of these finite-rank compressions, finite by the same decay. The four-input vacancy is det(U*LU)=c⁸ by the quasifree empty-event determinant (expand the four vacancy projections by Wick). The construction need not conserve the sea's relative charge.

## EH2908E · PROVED · Full delivered record
LU=cG. Creation in any occupied direction kills the Slater vector, by zero hole norm, and can be anticommuted through other creations. Consequently creation in any U column acts as c times creation in its corresponding G column on the bath, also in products. On the six-dimensional exterior square of input labels, the resulting map is c² times an isometry since all G orbitals were empty. Every normalized pair therefore succeeds with probability c⁴. Let K be the corresponding normalized exterior pair creation in G. It is even and commutes with every local observable A on I by disjoint support. Also K* K acts as identity on the G vacuum sector for this normalized pair. Hence the conditional expectation is exactly ω(K* A K)=ω(A). The same holds for mixtures, and the failure flag probability is fixed. With independent fresh copies all adaptive local records and all joint local measurements are identical for every disk point. Opposite unit points give average squared error at least one, attained by the zero estimate. This proof allows changing the reference within U. It does not cover additional modes or monitoring failed branches beyond the flag.

## EH2908F · NUMERICAL · Arithmetic audit
[Exact check](checks/control.py) evaluates the exterior Gram reduction in a finite splitting for degrees one through four, including every off-diagonal entry. [Results](experiments/control.txt) are controls only. The existence of the spectrally constrained continuum bath follows from B–D.

## EH2908G · OPEN · Boundary
The comparison with TG2907 is between uniform guarantees over classes. Exponential control suffices at any fixed positive floor with positive RMS slack. Every stretched exponential power strictly below one allows some positive floor with exact failure even at unrestricted local bandwidth. The same adverse bath need not obey a chosen thermal equilibrium law. The argument leaves logarithmically weakened exponential bounds, stationary baths and prescribed energy caps unresolved. Next test stationarity or a fixed finite temperature distribution before claiming a laboratory transition.
