# CLOSED · Extending the minimum work segment

## Record check

[Prior frontier](../phase-124-thermal-loading/FINAL-MEMO.md), [cooling precedent](bibliography/), [exact enumeration](checks/). Priority OPEN.

## QTL1 · PROVED · Supporting line

Use register M at zero energy and bath pairs A,B each at (−e,e), e=ln 4 in thermal units. Start in the product Gibbs state. Let H be total bare energy, Z=n(M−)−n(M+), b its final mean and W the mean increase of H. For every charge preserving unitary W ≥ e b. Indeed within each total charge sector, configurations ordered by energy also have nondecreasing H−eZ across distinct energy levels. Gaps ≥2e suffice directly. At gap e the bath charge changes parity since H/e equals bath charge modulo two. Thus register charge changes parity and Z changes by just one in magnitude. Within energy ties order by tilted cost. Gibbs probabilities already decrease in this order, proving minimality by the partial-sum argument of phase 124 applied to many-body levels.

Equality permits rearrangements within tilted ties. These suffice to maximize b on the face since at every strict tilted cut the top cumulative probability must be attained (summation by parts). Hence each block receives exactly its sorted probability multiset for optimal permutations. General squared unitary matrices are doubly stochastic within sectors and convex combinations of permutations by Birkhoff's theorem, so only minimizing permutations contribute at equality. Sorting largest weights onto largest Z in each block gives b=84/125 by the accompanying exact enumeration in order M−,M+,A−,A+,B−,B+ with weights 4^(2−H/e)/2500. Block rotations connect identity continuously to that permutation, attaining the entire segment.

## QTL2 · PROVED · One pulse

Swap M with B. Then M and A have occupations (p,1−p), p=4/5, and B is fair. All six are independent. This costs e(2p−1). Apply exp(−iφ(T+T*)) with T=m−† a+† b+ a− in mode notation. It rotates 0011 to 1100 in order M−,A+,B+,A− up to fermion signs, leaving spectators fixed. Both directions preserve charge and tilted cost. The forward and reverse probabilities before rotation are (1−p)p²/2 and p(1−p)²/2. Each net forward event raises Z by one. Thus at φ=π/2 the contrast is 3/5+p(1−p)(2p−1)/2=81/125 at work e times that contrast. Every number conserving quadratic drive is capped at 3/5 by the input one-body spectrum even with this increased budget.

This prices mean bare work with cyclic endpoints and fresh thermal inputs. Interaction control and time remain separate resources. Next test correlated continuum packets.
