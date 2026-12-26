# Finite commands crossing the two targets

## Record check

12 December 2026. [Design and dated changes](DESIGN.md), [prior routes](../../05-meta-and-planning/ROUTES-INDEX.md), [literature](bibliography/), [G7](../phase-004-global-modes/SPECTRAL-CHECK.md). Searched the project and context for sine projections, taper, gate price, pulse shaping and total variation. The frozen manuscript provides the target and unpriced pulse representations. A fixed sine span provides witnesses here. The full-space converses are separate.

## DR9 · PROVED · Exact finite compression

Use the normalized sines $\phi_n=\sqrt2\sin(n\pi s)$ and the positive-exponential line transform of Paper 02. On these functions
$$
 Af(s)=f(s)/2+\tfrac{i}{2\pi}{\rm PV}\int_0^1 f(t)/(s-t)\,dt .
$$
This follows by exponential regularization of the negative half-line projection. Antisymmetrizing the product cancels the diagonal singularity. With $\operatorname{Si}(x)=\int_0^x\sin(v)/v\,dv$ one obtains
$$
 A_{nm}=\tfrac12\delta_{nm}+
 \begin{cases}
 -2i[n\,{\rm Si}(m\pi)+m\,{\rm Si}(n\pi)]/[\pi^2(n^2-m^2)] & n+m\ {\rm odd},\\
 0 & n+m\ {\rm even}.
 \end{cases}
$$
For $n\ne m$ integrate the Wronskian of $\sin(n\pi(t+u))$ and $\sin(m\pi t)$ on $0<t<1-u$. Multiplying their product integral by $\pi(n^2-m^2)$ gives $n(-1)^{n+m}\sin(m\pi u)-m\sin(n\pi u)$. Subtract the swapped integral, divide by u and integrate. Equal indices cancel.

For $b_j$ of [EP1](ENDPOINT.md), form the degree 70 profile of [phase 003](../phase-003-fermionic-readout/ENCLOSURE.md), floored to $10^{-36}$ per term. The code checks the same $10^{-30}$ uniform error, hence also each overlap error by unit norm. Define $T_r=\int_0^1(-iy)^r e^{in\pi s}ds$, $y=2s-1$. Integration by parts gives
$$
 T_r=\frac{(-i)^r(-1)^n-i^r}{in\pi}+\frac{2r}{n\pi}T_{r-1}.
$$
For even r take the imaginary part for the sine integral. For odd r take minus i times the real part. Parity suppresses the other terms. Integer Machin bounds, alternating Si remainder after descending terms, interval complex arithmetic and exact square-root bracketing by integer roots control cancellation. A large fixed scale is needed because intermediate terms near $160\pi$ are much larger than their sum.

For a trial isometry Q let $M_\pm=\eta Q^*(A+|u_\pm\rangle\langle u_\pm|)Q$, $d_\pm=\det M_\pm$. In word order $11,10,01,00$ use $(d_\pm,M_{11}-d_\pm,M_{22}-d_\pm,1-\operatorname{tr}M_\pm+d_\pm)$ separately for each label. $p=\frac12\sum_w\max(P_+(w),P_-(w))$. No discarded shots.

## DR10 · NUMERICAL · Search and verification

The exploratory binary64 routine starts from the two projected signal lines. It differentiates the signed 10-word difference minus a multiple of B, projects onto the real tangent space of orthonormal frames, preconditions components by $1/(1+5\lambda(n\pi)^2)$ and retracts by Gram–Schmidt with step adaptation. The reported final projected residuals concern this search. There is no local or global optimality test in it. The search is deterministic on the recorded platform. Last-bit branching need not be portable. The accepted 160-component vectors are also fixed separately as integer arrays in [the pricing code](checks/price.py) and [the independent calculation](checks/independent5.py).

The [64-sine run](experiments/pulses.txt) reached the first target but missed the second even at zero penalty. The [160-sine run](experiments/wide.txt) records the post-inspection sweep, all selected real and imaginary integers, the Gram-corrected B and eight word probabilities. The unit is $10^{-9}$ before Gram–Schmidt, in increasing n order with x then y. The selected trial uses the least B among qualifying sampled points. Every row below is enclosed after reorthonormalizing those exact decimals. The comparator optimizes the readout basis on the span of the first two sines with the four-branch formula, at identical efficiency.

| Setting | Search penalty | B (rounded) | Success (rounded) | Scope |
|---|---:|---:|---:|---|
| First two sines | — | 49.348022 | 0.5537260142 | Best on minimum-B plane |
| 64 terms | 0.000010 | 657.295618 | 0.6655640075 | Strict |
| 160 terms A | 0.000020 | 541.321792 | 0.6649180640 | Strict |
| 160 terms B | 0.000004 | 988.940043 | 0.6669428288 | Half |
| 160 terms C | 0.000001 | 1642.081609 | 0.6676230019 | Extra margin |

The accepted intervals in the output have width at most $10^{-19}$ for the displayed scores. These intervals describe ideal mathematical inputs. All three direct trials guess plus exactly on word 10. Conjugate reflection interchanges the labels, so then guess minus exactly on 10. The [independent time-domain quadrature](INDEPENDENT.md) checks sign and normalization. The [physical cost](PRICE.md) uses both orders. The minimum-B pair is affordable for each of the three settings. In the restricted class of all real planes in this fixed frame, [EP4](ENDPOINT.md) gives an upper bound $p_s$ at any budget. The retained class under zero traces is empty by EP1. The unconstrained retained benchmark and the achievable controls answer different comparison questions.
