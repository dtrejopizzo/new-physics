# CLOSED · Spatial detection and the energy cost of visibility

## Record check

[Coverage](bibliography/). SC1327C used all commuting comparisons. CC1326C gave a sufficient approximation condition on a separating commutant. Here we instead project a single assembled preparation through a possibly nonnormal retraction. The energy model prices the input state. DERIVED, priority OPEN.

## SE1328A · PROVED · Finite spatial witnesses

Use either continuum algebra A of SC1327 and a unital completely positive T:A→N⊂B(H). A finite spatial test uses one finite block and complementary count of SC1327B, a finite-dimensional companion register R, a comparison Y with values in B(R) positive on the companion pure tests, and a normal state on H⊗R. The joint observable is the ordinary tensor action of T and Y on the compressed count. Require a nonnegative expectation for every test. By CC1326A and SC1327A the comparison may always be scaled to a difference P−B of subunital preparation maps. They can be tested in separate runs, with failure contributing zero. This is a mathematical spatial model with arbitrary finite companion preparations, not a guarantee of synthesis using passive gates only.

Suppose a positive unital linear projection Π:B(H)→N fixing N exists. Then passing all finite spatial tests is equivalent to the single continuum factorization T=M∘J of SC1327C with M taking values in N.

Indeed compress T to any finite-dimensional subspace V of H. Every matrix-input comparison for this compression is spatial by CC1326C and SC1327B, with an input supported on V⊗R. Thus each finite block compression has a preparation in the closed cone. Extend its positive coefficients by zero off V. As V increases over finite subspaces, the double compressions of each original operator converge strongly and boundedly to that operator, hence ultraweakly. Therefore T as a map into B(H) satisfies local preparation. SC1327C gives a single positive map M₀:C(Q)→B(H) with M₀J=T. Now M=ΠM₀ works. This order of operations avoids taking an ultraweak limit through Π. Conversely such a preparation passes each spatial test by finite approximation and wedge or Gaussian contraction. A failing test can use a pure state: a negative expectation gives a negative vector expectation, with finite Schmidt rank since R is finite.

For clarity the projection hypothesis holds when N is hyperfinite in standard form. Here the specified representation includes an antiunitary J₀ with J₀ N J₀=N', and N is the weak operator closure of an increasing directed family of finite-dimensional unital algebras. Conjugate this family to obtain the analogous family F in N'. Average conjugation on B(H) by the compact unitary group of each F using normalized Haar probability. Each average is unital positive, fixes N and takes values in F' by invariance. A point-ultraweak cluster subnet exists by compactness of bounded balls in the dual topology and the product theorem. Its range commutes with every fixed F by eventual inclusion and separate ultraweak continuity, so lies in (N')'=N. This proves the projection claim with no trace on N. It covers hyperfinite type III inputs in standard form. It does not identify the standard representation Hamiltonian with a particular laboratory Hamiltonian.

## SE1328B · PROVED · Energy-limited detection and exact threshold

Fix a nonnegative self-adjoint input Hamiltonian G on H with spectral domain {ξ : ∫λ² d〈ξ,E_G(λ)ξ〉<∞} and infimum zero. Energy means the closed quadratic form, finite when the first spectral moment is finite. No energy is charged to R or to comparison controls. For any E>0 allow normal joint states with mean input energy ≤E and a finite classical flag on the companion side.

If a spatial test fails with margin d>0, write its bounded Hermitian score as W. Project a negative vector onto E_G([0,L])⊗I and normalize. These vectors converge in norm as L grows, so some finite L retains margin at least d/2. This does not require the energy projections to lie in N. Choose a baseline state of energy at most E/2 from the bottom spectral subspace. Put the negative vector in a flagged branch of probability p=min(1,E/(2L)), taking L>0, and the baseline in the other branch. Replace the companion maps by their direct sums with zero on that other branch. This preserves local order and subunitality. The resulting energy is at most E, and the unconditional comparison fails by at least pd/2. No division by a rare success probability is involved.

Consequently the exact threshold of SC1327D is unchanged if tested only by finite spatial companions at any fixed positive mean input budget. Apply A and the preceding argument separately to (T+sΩ)/(1+s) for each finite s. With a *hard* spectral cutoff L let s_L be the least noise satisfying all such tests on that subspace, allowing infinity. These thresholds increase to the full cost: Ω passes every test, the admissible noise set is a closed upper ray or empty, and each strictly insufficient finite noise has a finite-cutoff witness by vector approximation. No uniform witness probability follows.

## SE1328C · PROVED · A visibility bound with no dimension factor

Normalize P and B separately to be subunital completely positive preparations with P−B locally positive. Then −I≤W≤I since both evaluated counts lie between zero and identity. Let V_E be the supremum of the negative part of expectations over tests and mean-budget states, and V_hard(L) the analog with support below or at L. For L>E,

V_E ≤ V_hard(L) + 2√(E/L).

Indeed the discarded probability q is at most E/L by spectral integration. Purify the state and project its input part. The original and normalized projected purifications have overlap √(1−q). The trace norm of their projector difference is 2√q by diagonalizing on their span. Testing the lifted W proves the inequality, uniformly in the companion and observed block. A vector with q=0 needs no change.

## SE1328D · NO-GO · Sharp exponent and no universal finite cutoff

Take H=ℓ² of the nonnegative integers with G|j〉=j|j〉 on its spectral domain. N=B(H) has the identity projection. Choose an integer m>L. Send the input plane spanned by |0〉 and |m〉 isometrically to the one-particle sector of two orthogonal bounded-window orbitals with all other modes vacuum. Pinch off the orthogonal input complement and prepare the first orbital there. This defines a channel to the continuum by evaluation on those finite Fock states, for either symmetry. Below m the channel is a constant pure Slater preparation, so every hard-cut score passes for L<m.

In the two-mode count take the charge-one block (also the odd block), signed companion basis as in CC1326B and a two-dimensional auxiliary input. Use P=Ω₂ and B=(id+2Ω₂)/4, with Ω₂(X)=tr(X)I/2. Both are subunital preparations by CC1326D. On a rank-one projector in signed coordinates the difference is its orthogonal complement divided by four. On the input plane the score is

W=(I−|u〉〈u|)/16,    u=|0〉⊗|0〉+|m〉⊗|1〉,

where u is unnormalized. The factors are 1/4 from the balanced count and 1/4 from the comparison. For p=E/m≤1/2 the normalized vector √(1−p)|0,0〉+√p|m,1〉 has energy E and negative expectation −√(p(1−p))/8. This gives V_E≥√(E/m)/√128 while V_hard(m−1)=0. Thus no uniform smaller order than the square root in C holds across channels as m grows. A fixed channel was not varied within any single comparison. The [check](checks/local.py) tests finite identities only.

## OPEN

Price the companion, the clock and the accessible energy subspace of a specific electronic representation. The sharp-order family uses coherence across input energies and a chosen transfer channel. It does not establish that a passive time-independent device realizes that transfer without a phase reference.
