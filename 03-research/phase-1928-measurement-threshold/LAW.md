# Exact threshold for the value of observing the electron
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PR1927A–B](../phase-1927-prior-radius/LAW.md), [WS1926A](../phase-1926-window-spectrum/LAW.md), [WM1925B](../phase-1925-window-mass/LAW.md). Use their positive-energy ideal aperture model. Write x=ET/ℏ, capture requirement 0<α≤A(x), retained mass m, y=x/m, β=A′(y), a=A(y)−βy, g=g_y and D=√(1−m). The zero-data risk R₀ is the infimum of worst trace distance over constant states. Random guesses cannot lower it by convexity.

## MT1928A · PROVED · Critical slope
Let P project onto the constant unit time mode on the unit window. Define

    b = ‖(I−P) K H^(−1/2)‖².

This bounded extension exists by PR1927A. Equivalently b is the supremum of ‖(I−P)Kf‖²/⟨H⟩_f over nonzero finite-energy vectors, with unnormalized quadratic forms, by dense range of H^(1/2). The form Q−βH has a positive direction perpendicular to g exactly when β<b.

Indeed β≥b gives nonpositivity on ker(PK) and the same codimension argument as PR1927A applies. Conversely choose f with positive residual form ‖(I−P)Kf‖²−β⟨H⟩_f. There are vectors z_j with constant time coefficient one and energy tending to zero: normalize the low-energy logarithmic waves of WM1925B by their constant coefficient, whose real part grows at least proportionally to log(1/a_cut) as their lower cutoff tends to zero. Their nonconstant time components vanish by boundedness of b. Subtract the constant coefficient of Kf times z_j from f to obtain f_j with PKf_j=0. In the basis z_j,f_j the form matrix tends to a diagonal matrix with entries one and the strictly positive residual of f, by Schwarz for energy and the nonconstant component. Its span is eventually positive and intersects g-perp nontrivially.

## MT1928B · PROVED · Rigidity of the constant estimate
Suppose m<1. For every constant state σ its worst risk obeys

    R(σ) ≥ D + (1−D)(1−⟨g,σg⟩)/2.

Here and below H multiplies by dimensionless energy. Since Hg is not proportional to g, one can prescribe 2√m Re⟨Hg,k⟩ arbitrarily with k perpendicular to g in Dom H by density and subtraction of the g component. Take f_w=√(m+w)g+w k for w>0 small. Choose k so that its energy is x−η w+O(w²), where 0<η<a/β. Because Qg=βHg+ag, its capture is α+(a−βη)w+O(w²). Its squared norm p_w tends to m and is below one. Complete f_w to a unit vector by adding √(1−p_w) ψ_w with ψ_w supported in a low-energy interval (0,o(w)) and perpendicular to f_w,Hf_w,Qf_w,g. This is possible by infinite rank and ensures both constraints. As w decreases, ψ_w tends weakly to zero by shrinking support.

The completed projectors differ in trace norm by o(1) from the projectors of √m g+D ψ_w. For this latter vector use the positive spectral projection of its projector minus the projector of g. In the basis g,ψ_w the difference has eigenvalues ±D and the test has gg entry (1−D)/2. Its expectation against σ tends to that entry times ⟨g,σg⟩ by compactness of σ. The variational trace-distance test gives the bound. Thus any sequence of guesses approaching D must converge in trace distance to the pure state g by the pure projection bound. This excludes an unattained infimum at D whenever g itself fails.

## MT1928C · PROVED · Necessity and sufficiency
For m<1 and β<b choose a finite-energy unit h perpendicular to g with d=⟨Q−βH⟩_h>0 by A. It can be taken in Dom H by form truncation and subtraction of the g component. Phase it so Re⟨Hg,h⟩=0, hence also Re⟨Qg,h⟩=0. Choose 0<l<d/a and 0<η<(d−la)/β. Now take

    f_w=√(m−lw)g+√w h+w k,

where k is chosen as in B so that −ly+⟨H⟩_h+2√m Re⟨Hg,k⟩=−η. Energy is x−ηw+O(w^(3/2)) and capture is α+(d−la−βη)w+O(w^(3/2)). Complete as in B. The squared overlap with g is exactly m−lw, so this admissible pure state has distance √(1−m+lw)>D from g. By B and the triangle inequality R₀>D.

For β≥b the form bound by a times the projector of g gives R₀=D as in PR1927B. For m=1 the class is the singleton optimizer by WS1926A. Since WM1925B gives the common lower bound D and convergence to D even for window-only measurements, we have the equivalence

    Some finite N strictly improves on R₀  ⇔  m<1 and A′(x/m)<b.

It holds for expected trace distance and for distance of the mean output, with classical re-preparation. On the improving side all sufficiently large finite N work. This gives neither the least N nor a one-shot advantage.

## MT1928D · PROVED · A unique transition and explicit brackets
A′ is continuous and strictly decreasing by differentiable strict concavity (one-sided limits follow by secants). It tends to zero at infinity by boundedness and diverges at zero by WS1926B and A(0+)=0. Hence A′(y_c)=b defines a unique critical y_c. PR1927A gives y_c>1/100. To bound the other side test f=1 on [0,4] and zero elsewhere, of energy eight, against the normalized odd time mode √12 t orthogonal to constants. For 0≤u≤4 the integral of t sin(ut) over the unit window is at least u/12−u³/480 by sin z≥z−z³/6 for z≥0. Integrating in u gives 8/15. Therefore b≥12(8/15)²/(16π)=16/(75π)>1/15. Since A′(15)<1/15, we obtain y_c<15. For fixed x<y_c the improving regime is exactly α<x A(y_c)/y_c by strict increase of p A(x/p). For x≥y_c every feasible requirement below maximum permits improvement.

[Exact controls](checks/control.py), [output](experiments/control.txt). The brackets are sufficient inequalities, not estimates of the critical value. Priority OPEN.
