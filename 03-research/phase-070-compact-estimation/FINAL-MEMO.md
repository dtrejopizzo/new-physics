# CLOSED · Compact estimation and a normal supporting functional

## Record check

[Design](DESIGN.md) and [source](bibliography/). The change from 069-1 is integration against one labelled experiment with bounded continuous reward. The adversarial parameter includes all nuisance coordinates. Minimax equality has antecedents.

## CE1 · PROVED

Let K and A be nonempty compact metric parameter and action spaces. Let rho_t be predual norm continuous normal states restricted to a unital accessible von Neumann algebra N. Let u(t,a) be continuous real reward, bounded in absolute value by B. Write u_t for its action section. Use a classical decision POVM, equivalently a unital positive map L from C(A) to N, with reward R_L(t)=rho_t(L(u_t)). Then

    max_L min_t R_L(t)
      = min_{probability pi on K} min_{y in N_* self-adjoint} y(1)
    subject to y >= f_a = integral u(t,a) rho_t d pi(t) for every a.

All optima exist. For fixed prior the inner minimizer is unique. This applies to a shared record for finitely many delayed questions with compact action sets via the tuple action and continuous weighted reward. A hidden question can enter t. The experiment must use the same decision map before disclosure.

### Proof of representation and compactness

Given L, for each positive normal functional h the Riesz representation theorem gives the measure representing h after L. It has mass h(1). For each Borel set evaluation is additive and homogeneous in h by uniqueness, so extends linearly by Jordan decomposition to the predual, bounded by twice its norm. It therefore defines an effect in N. Normal positive functionals separate and certify countable ultraweak additivity and normalization. Conversely integrating continuous functions against a POVM gives such a map by the same predual pairing. On real functions positivity bounds the operator norm by the sup norm. The constraints of real linearity, positivity and unitality are closed in the product of ultraweak compact self-adjoint balls indexed by real functions. Complexification is unique. This gives compactness and convexity.

The risks have common modulus bounded for a pair s,t by

    B ||rho_s - rho_t|| + ||u_s - u_t||_infinity.

They are pointwise continuous in L, hence uniformly continuous as a map into C(K) by a finite net in K. Their image is compact convex. Write v for the maximum of their minima. Separate this image from the open convex set of continuous functions strictly above v everywhere by Hahn–Banach. The separating functional, oriented higher on the open set, must be positive since arbitrary nonnegative multiples can be added there. Normalize it at one. Riesz gives a probability pi with every integrated reward at most v by testing constants v + epsilon. Any maximizing L guarantees v pointwise. This proves the saddle equality and attainment.

### Normal dual

Fix any prior. Let L maximize integrated reward, which exists by compactness. Define

    y(x) = integral rho_t((x L(u_t) + L(u_t) x)/2) d pi(t).

The integrand as a predual vector is norm continuous by the module norm bound and section continuity. The Bochner integral is normal. Insert a point action a by replacing L(g) by

    (1-hx)^(1/2) L(g) (1-hx)^(1/2) + h g(a) x

for positive x and h ||x|| <= 1/2. This is positive unital. The Taylor remainder bound of [069](../phase-069-normal-envelope/FINAL-MEMO.md) is uniform with factor B. Differentiation gives f_a(x) <= y(x), and y(1) equals the optimal average.

For the converse choose continuous nonnegative partitions of unity g_j subordinate to finite action balls of radius d centered at a_j (normalize the positive parts of d minus distance). Let e(d) be the maximum reward oscillation over equal parameters and action distances at most d. For any L, G_j=L(g_j) is a parent and replacing L(u_t) by sum_j u(t,a_j) G_j costs at most e(d) uniformly. Thus any feasible z bounds the integrated reward by z(1)+e(d), hence by z(1).

For optimal L and optimal z let h_j=z-f_{a_j}. These are positive and sum_j h_j(G_j) <= e(d). To establish uniqueness without multiplying errors by the number of cells, for self-adjoint x use

    |sum_j h_j(x G_j)|² <= sum_j h_j(G_j) sum_j h_j(x G_j x)
                             <= e(d) (||z|| + B) ||x||².

The first step is Cauchy–Schwarz on the two lists of elements G_j^(1/2)x and G_j^(1/2) in the respective positive forms. The second uses normalization and the common dominating functional B integral rho_t d pi(t) for both signs of f_a. Take real parts and let d decrease to zero. The interpolated reward sections converge uniformly, giving z(x)=y(x). Equality of primal and dual values for a feasible triple is equivalent to R_L >= y(1) everywhere. Then R_L=y(1) on the prior support by continuity and the integrated upper bound. This condition characterizes a saddle with its optimal dual.

### Control

Restricting actions to a finite d-net lowers the value by at most e(d). Replacing K by a finite b-net raises it by at most the displayed parameter modulus maximized at distances at most b. Both bounds follow pointwise before optimization. They concern action and parameter discretization only and give no finite-dimensional approximation of N.

## CE2 · NO-GO · Arbitrary continuous scores

On N = bounded sequences take A = {0} union {1/n for positive integers n}. Set f_0=0 and f_{1/n}(x)=x_n/n. This is norm continuous into the predual. A normal majorant would need summable coordinates each at least 1/n. Reporting 1/n on each of the first m coordinates and zero elsewhere earns the divergent harmonic partial sums. Thus even compactness and norm continuity alone cannot replace the common bounded statistical representation. This counterexample lies outside CE1.

## Next dependency

Quantify which restricted decision losses are controlled by a single recovery channel and which fail to control it in reverse. Continuous estimation here has no finite-sample rate guarantee or unrestricted instrument claim.
