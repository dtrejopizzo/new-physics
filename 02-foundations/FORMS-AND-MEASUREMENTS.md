# Forms, observables and information

## Record check

Program A in the [brief](../01-context/RESEARCH-BRIEF.md) gives a product notation. Searches for Gram, domain and joint measurability found no earlier reconstruction in the program or context. The [routes](../05-meta-and-planning/ROUTES-INDEX.md) concern a different question. This is background following [T01 and J08](../00-references/observables/) at the indicated locations.

## State preparation

**CITED T01.** Use a unit vector $\psi$ in the intersection of the specified domains of the self-adjoint $A_j$, with finite norms $\|A_j\psi\|$. Put $v_j=A_j\psi-\langle\psi,A_j\psi\rangle\psi$ and use the inner product linear on the right. This is a pure-state statement. The reconstruction is
$$
 G_{jk}=\langle v_j,v_k\rangle,\quad
 z^*Gz=\|\textstyle\sum_j z_jv_j\|^2\ge0,\quad
 G=\Gamma+iC/2,\quad\Gamma=\Re G,\quad C=2\Im G.
$$
For a given z equality means exactly that the combination vanishes. The form $C_{jk}$ agrees with $-i\langle\psi,[A_j,A_k]\psi\rangle$ on the common product domain. Preserve the form otherwise. Every two-dimensional minor yields
$$
 \Delta A_j^2\Delta A_k^2\ge\Gamma_{jk}^2+C_{jk}^2/4,
 \qquad\Delta A_j^2:=\|v_j\|^2.
$$
The determinant vanishes exactly for linear dependence, including a zero vector, by projecting one vector onto the other if nonzero.

**PROVED A1, reconstruction of the canonical specialization.** In $L^2(\mathbb R^n)$, $X_j$ acts on $\{\psi:x_j\psi\in L^2\}$ by multiplication, and $P_k=-i\hbar\partial_k$ on $\{\psi:\partial_k\psi\in L^2\}$ with weak derivative. Both are self-adjoint by the real multiplication representation, using the spatial transform with negative exponent for momentum. On Schwartz vectors all products act and the product rule gives $[X_j,P_k]=i\hbar\delta_{jk}I$, with the two like-type commutators zero. Thus in position-first order $C=\hbar J$, $J=\left(\begin{smallmatrix}0&I\\-I&0\end{smallmatrix}\right)$, and $\Sigma=\Gamma$. For any real symplectic coordinate matrix S the form transforms by congruence, $S(\Sigma+i\hbar J/2)S^t=S\Sigma S^t+i\hbar J/2$. Invertibility preserves positivity in both directions. This says nothing about existence of a state with additional specified high moments.

For a conjugate pair in this domain, writing $u=v_X$ and $v=v_P$, neither can vanish since $\Im\langle u,v\rangle=\hbar/2$. Dropping the nonnegative covariance square yields $\Delta X\Delta P\ge\hbar/2$. Equality requires dependence and zero real covariance. These give $v=i\hbar u/(2\|u\|^2)$, also sufficient by substitution. In one dimension solving this first-order equation gives a normalized Gaussian proportional to $\exp[-(x-\bar x)^2/(4\|u\|^2)+i\bar p x/\hbar]$. These steps impose no condition on a measurement instrument.

## Operational definitions

A POVM is a weakly countably additive positive operator measure with total effect I. Two POVMs are compatible if one positive normalized measure on the product has both as marginals. Specify the outcome spaces, including loss and no-click events. Disturbance additionally needs an instrument, a countably additive family of completely positive operations summing to a channel with the declared outcome probabilities.

**CITED J08.** For two sharp observables on the usual real outcome spaces test all spectral projections for commutation. A general compatible pair may have noncommuting effects. In J08 (5) take unbiased binary qubit observables with orthogonal Bloch vectors of lengths $1/2$. The norm sum is $\sqrt2\le2$ even though the distinct Pauli components do not commute. Restrict arguments via Abelian subalgebras accordingly.

For a state class $\mathcal S$, outcome laws $p_\rho^j(B)=\operatorname{tr}(\rho M_j(B))$ separate states if equality of all these laws implies equality on $\mathcal S$. Name any independent copies and changed settings. For one fixed apparatus, require a single parent including setting randomization and all resource costs. For a decision task specify a parameter, prior or adversary, sample count, allowed instruments and loss. An optimum needs both an achievable protocol and a converse on that same class. A reconstruction map alone supplies neither a single-shot value pair nor a risk guarantee.
