# The exact central information budget of a finite qubit refinement

## Record check

12 December 2026. Read [the design](DESIGN.md), [brief](../../01-context/RESEARCH-BRIEF.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [ID10–ID11](../phase-009-information-disturbance/FRONTIER.md), [central and worst risk](../phase-019-optimal-reconstruction/RISK.md), [kernel](KERNEL.md), [instrument](INSTRUMENT.md) and [priority search](bibliography/PRIORITY.md). The variable here is an operator refinement of *specified* qubit coarse effects with separate label caps. Project and external searches included qubit tomography, Gill–Massar, prescribed frame norms, Schur–Horn completion, matrix information floors and fidelity. This is a post-inspection choice distinct from a single imposed binary contrast in 009. No fractional mixture with a free setting flag is allowed.

**CITED.** [Massey, Ruiz and Stojanoff, v1, pp. 6 and 15, Proposition 3.1 and Theorems 4.7–4.8](../../00-references/positive-kernels/1302.3859v1.pdf) give frame completion results via majorization. [Barnum, v1, Appendix A, Theorem 12](https://arxiv.org/pdf/quant-ph/0205155v1#page=23) gives the fixed-effect fidelity ceiling as reconstructed in ID10. We prove the needed real matrix facts below.

## KF1 · PROVED · One calibrated effect

Specify the two-dimensional span in KK1. In Pauli coordinates write each fixed coarse effect as $A_b=p_b(I+m_b\cdot\sigma)$ with $p_b>0$, $\sum p_b=1$, $\sum p_bm_b=0$. Retain the coarse label including any null. A finer label i in b has weight $p_b\lambda_i$ at the maximally mixed input and vector $x_i$, with $\sum_i\lambda_i=1$ and $\sum_i\lambda_i x_i=m_b$. Restrict the number of nonzero labels to $k_b\ge1$ and $|x_i|\le v_b\le1$. Assume $|m_b|\le v_b$ or the task is infeasible. A null that cannot be split has $k_b=1$.

Let $J_0=\sum p_bm_bm_b^\top$. At the center the information increment in b is exactly $p_b C_b$, with $C_b$ the covariance of x under those conditional probabilities. A proposed increment is feasible if and only if
$$
 C_b\succeq0,\quad \operatorname{rank} C_b\le k_b-1,\qquad
 \operatorname{tr}C_b\le v_b^2-|m_b|^2. \tag{1}
$$
The upper bounds follow by centering and the second moment. For sufficiency suppress b, set $R^2=|m|^2+\operatorname{tr}C$ and factor
$$
 Z=\begin{pmatrix}1&m^\top\\m&C+mm^\top\end{pmatrix}=LL^\top
$$
with exactly $1+\operatorname{rank}C$ independent columns by the Schur complement. Put $D=\operatorname{diag}(-R^2,1,1,1)$. As $\operatorname{tr}(L^\top D L)=0$ there is an orthonormal basis in which all its diagonal entries vanish. Choose a unit vector with zero Rayleigh quotient between the extreme eigenvalues and iterate on the traceless perpendicular compression. Rotate the columns of L accordingly. Each is nonzero and D-null, so its first coordinate is nonzero. After sign choices each has the form $\sqrt{\lambda_i}(1,x_i)^\top$ with $|x_i|=R$. The upper row and lower block give exactly the requested law. KK1 makes these simultaneous positive subforms one POVM. This proof is on the promised code, with unconstrained implementation of the effects.

**Best mean return.** For a returned logical qubit and entanglement fidelity at the maximally mixed state, ID10 and concavity of the square root give
$$
 F_e\le\frac12\left(1+\sum_b p_b\sqrt{1-|m_b|^2-\operatorname{tr} C_b}\right). \tag{2}
$$
Equality is possible for every feasible set of increments by the equal-radius construction and the square-root instrument. It requires constant radii within each b by strict concavity and a maximizing instrument for every effect as in ID10. This is a ceiling with a specified quantum output, distinct from the worst-axis criterion in [KI2](INSTRUMENT.md).

## KF2 · PROVED · Which matrix floors can be reached?

Require a real matrix floor $J\succeq J_{\rm req}$ and optionally a lower bound on $F_e$. Let $h_1\ge h_2\ge h_3\ge0$ be the sorted positive parts of the eigenvalues of $J_{\rm req}-J_0$. Set $r_b=\min(3,k_b-1)$. Choose numbers
$$
 0\le s_b\le p_b(v_b^2-|m_b|^2),\qquad s_b=0\text{ if }r_b=0 .
$$
Form a descending list q containing $r_b$ copies of $s_b/r_b$ for each positive $r_b$, padding by zeros to at least length three. Then feasibility is equivalent to the existence of these numbers with
$$
 \boxed{\sum_{i>j}q_i\ge\sum_{i>j}h_i\quad(j=0,1,2)}
 \tag{3}
$$
and the right side of (2), with $\operatorname{tr}C_b=s_b/p_b$, at least the requested fidelity. This is a finite convex feasibility test, since the sum after removing the j largest entries is the minimum over the corresponding linear sums. No orientations, label probabilities or instrument parameters remain in the test.

**Proof.** For each $p_b C_b$ of trace $s_b$, factor into $r_b$ columns padding by zero. Rotate the columns to equal squared norms $s_b/r_b$ by the traceless diagonal argument. Concatenate columns. Its frame operator has eigenvalues $c_1\ge c_2\ge c_3$ and the Gram matrix has the same eigenvalues with zeros appended. The largest j diagonal entries of the latter sum to at most the largest j eigenvalues, by expanding an axis projection in its eigenbasis. Thus the descending c majorizes q. By eigenvalue monotonicity $c_i\ge h_i$, proving (3).

Conversely set $c_2=h_2,\ c_3=h_3,\ c_1=\sum q_i-c_2-c_3$. These are ordered and $c_i\ge h_i$ by (3) at zero. The other tests give majorization. For clarity, start with the diagonal spectrum c padded with zeros. To set the first diagonal entry $q_1$, choose neighbors $c_j\ge q_1\ge c_{j+1}$ and rotate their two-plane to that Rayleigh quotient. The complementary compression has the remaining eigenvalues with this pair replaced by $c_j+c_{j+1}-q_1$. For prefix lengths below j its prefix sum dominates the next q entries since each original entry there exceeds or equals $q_1$. For lengths at least j subtract $q_1$ from the old prefix sum of length one larger. This is the required induction, with the constant spectrum and one-entry cases immediate. The resulting Gram matrix factors into real columns in dimension three of the stated lengths. Orient their total frame operator along the eigenbasis of $J_{\rm req}-J_0$ in matching order. It dominates that difference, even for negative eigenvalues. Grouping the columns by b and applying KF1 gives the claim.

**Corollary.** With no fidelity requirement, take the maximum $s_b$ on each nonfrozen block because each remaining sum is nondecreasing. Test $J_{\rm req}=\tau I$ in (3). The largest passing $\tau$ is the sharp weakest-direction central information. For instance with two equal scalar coarse effects, each binary refinable, $v_b=1$, the unrestricted trace ceiling is one. Yet $q=(1/2,1/2,0)$ forces $\tau=0$. With three labels on each branch, $q=(1/4,1/4,1/4,1/4)$ permits $\tau=1/3$. This calculation counts both branch and sublabel. Imposing a common marginal on the sublabels changes the result, as [the joint test](CELLS.md) proves.

**Limits.** Equation (3) is for the center only. The global worst case can be elsewhere. A physical parent, support restrictions or an additional coordinate marginal impose further constraints. Likewise a single fixed measured instrument may give less than (2). The construction cannot be applied to a mixed probe by silently granting access to its purifying system.
