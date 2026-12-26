# CLOSED · What the average forgets

## Record check

Route 041-1 tests the [design](DESIGN.md) after the [screen](bibliography/). The two-request optimization below is a post-design control. No priority claim is made.

## Proposition SG1 — PROVED

Use the usual Pauli matrices X,Y,Z. At fixed $0<r\le1$ encode a uniform sign $s$ as $(I+srA)/2$ for $A=X$ or $Y$. Both ensembles have average $I/2$, conditional eigenvalues $(1\pm r)/2$, and unrestricted optimal success $(1+r)/2$. Indeed the signed density difference is $rA$ with eigenvalues $\pm r$, so the positive eigenprojection maximizes its expectation over effects.

Use the same four effects $E_{ij}=(I+(iX+jZ)/\sqrt2)/4$ for signs $i,j$. They sum to identity and have eigenvalues zero and one half because X and Z anticommute. For X the word law is $(1+sri/\sqrt2)/4$, and for Y it is uniform. The likelihood rule, optimal word by word including randomized decoders, gives respectively $(1+r/\sqrt2)/2$ and $1/2$. Thus even the complete detector together with the unconditional density and unrestricted score fails to determine the accessible score. The conditional signed signal relative to the accessible effects matters. This is not a counterexample when the full labelled input is given.

## Control SG2 — PROVED

Replace Y by Z for a second task disclosed after capture. For a common arbitrary POVM write $M(dt)=(I+m(t)\cdot\sigma)\mu(dt)$ with $\mu=\mathrm{tr}(M)/2$. This follows by entrywise Radon–Nikodym differentiation in dimension two, since a positive matrix of zero trace vanishes. Positivity gives $|m|\le1$ almost everywhere, and normalization makes $\mu$ a probability with zero mean vector. Normalize each optimal advantage as $v_A=(2p_A-1)/r$. Taking the positive sign of the likelihood difference gives $v_A=\int |m_A|d\mu$.

Consequently $v_X^2+v_Z^2\le1$ by Jensen. Equality requires constant absolute X and Z components, vanishing Y component and unit length almost everywhere, and these conditions suffice. Every nonnegative point $(a,b)$ in the disk is realized by $(I+iaX+jbZ)/4$ with sign indices i,j, by the same eigenvalue and likelihood calculation. This proves the entire frontier with arbitrary classical postprocessing. It is also the compatibility region for the specified unbiased binary marginals along X and Z, since such marginals force at least the corresponding advantages, and this parent realizes them.

For comparison, the centered Gram matrix of X,Z in a state with Bloch coordinates $(x,y,z)$ has diagonal $1-x^2,1-z^2$ and upper entry $-xz-\mathrm{i}y$ by Pauli multiplication. Its determinant is $1-x^2-y^2-z^2$. Thus the very positivity constraint on each normalized effect that enters the disk proof is the two-observable Robertson–Schrödinger determinant condition for that normalized qubit operator. Every POVM decomposes the fixed average $I/2$ into those operators. This provides an exact low-dimensional check, not a general identification of effects with states on infinite algebras.

## Decision

Negative for the original question. No other routes were attempted. Next test whether ordered contrasts on restricted algebras yield a common support inequality with a sharp equality witness for the fermionic problem. The qubit trace normalization cannot simply be assumed in that setting.
