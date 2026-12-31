# CLOSED · Differential charging in a centered array

## Record check

[768](../phase-768-energy-shift-frontier/FINAL-MEMO.md) imposes a linear shift bound. Derive a cross-port contribution from a specified capacitance model and retain its noncommuting dot-pair residual. [Search limits](bibliography/README.md), [check](checks/axial.py), [receipt](experiments/axial.txt). Centering, switch duration and displacement test are post-design. No material parameters measured.

## AXC1 · PROVED · Exact expansion in a rigid-profile model

Use the six by two array at pitch D with axial box width w, z=w/D≤.004, in units E of pair energy at D. Coordinates x are measured from box centers in units w. During extraction prescribe a rigid capacitance per rail electron with normalized profile R(x)=2 cos²(πx) on [−1/2,1/2], and per dot electron with profile A(x)=4 on [−1/8,1/8], zero elsewhere. These match the squared ground and contact envelopes. The law assigns R to every occupied rail orbital, an independent effective screening assumption. It treats two charge species on the same axis as separate internal channels. Assume same-port self-charging depends only on total port number and any residual single-dot offset fits the baseline of ESF2. Inter-slot interactions are excluded.

For distinct ports at transverse distance dD define U_XY as the integral against X(x)Y(y) of (d²+z²(x−y)²)^(−1/2). Write N_i for total charge number and n_i for dot occupancy. Substituting N_i−n_i for rail occupation gives exactly

    U_RR N_i N_j + C_ij(n_i N_j+N_i n_j) + W_ij n_i n_j,
    C_ij=U_AR−U_RR,   W_ij=U_AA−2U_AR+U_RR.

The first term conserves total charges and is invisible to counts. The last term need not commute with tunneling. For symmetric profiles the second moments are v_R=1/12−1/(2π²) by integrating the cosine term twice and v_A=1/192. Put v=v_R−v_A. Taylor expansion in z²(x−y)²/d² has coefficients 1,−1/2,3/8, with absolute remainder after the quadratic term ≤5/16 times the cubed argument by the derivative bound on the positive half-line. Consequently

    |C_ij − v z²/(2d³)| ≤ 3 z⁴/(8d⁵),
    |W_ij − 9 v² z⁴/(4d⁵)| ≤ 5 z⁶/(4d⁷).

For C the two first-order remainders both lie in the same nonnegative interval. For W the constant and second-moment terms cancel. The fourth-moment difference is 6(v_A−v_R)² since the single-profile fourth moments cancel. The check encloses inverse powers by integer square roots for all 66 pairs. It yields max absolute row or column sum of C below .000000925 and sum of |W| below 8.01·10⁻¹². In particular C meets the 1/240000 allowance without programmable pair weights. The fourth-order term is strictly positive for z>0 in this range by the lower estimate at d≥1.

## AXC2 · CONDITIONAL · Continuous handoff and matched readout

Use ESF2 resource assumptions including the kinetic budget, pulse tolerances, position-independent rail control and loss schedule. After the last active hopping pulse keep dots empty and interpolate the inter-register microscopic Coulomb potential to the rigid rail capacitance over one time unit ℏ/E with weight (1−cos πt)/2 on the rigid term. All rail charges are frozen. Other static diagonal label biases may be ramped off in this interval. Keep them identical in the orbital reference. There is one electron per register and hence no same-register pair in this handoff. Both the initial multiplication potential and rigid value lie within the same pointwise interval of width at most z²/2 per pair. The interpolation contribution to the generator slew is at most (π/2)·15 z²/2. This is an assumed controllable interpolation, not a derivation of the screening dynamics.

Relative to the reference with longitudinally constant initial potential, center the spatial discrepancy by a scalar as in FAB1. Its norm is at most .000060 times the remaining microscopic weight. Thus the handoff adds at most .000030 to the vector error and changes no rail populations. It also respects the active mean energy bound: the extra work from interpolation is at most 15 z²/2, diagonal label ramps cancel in the kinetic balance because charges are constant, and the slack to 50E in ESF2 exceeds this work. The passive arm is granted arbitrary passive mixing before entering the same rigid extraction apparatus, not a nonlinear preparation-stage handoff. The readout duration remains 10 to 12 in ℏ/E, with the extra active handoff increasing the total upper time to 55 excluding loading and terminal counting.

First omit W. The previous comparison applies to this auxiliary contact by AXC1. Restore W by Duhamel: each dot projection product has spectrum in [0,1], so centering it costs at most half the coefficient in generator norm, even during noncommuting hopping. At duration at most 12 the record variation per slot is bounded by η=6 Σ|W|, independent of orbital number and allowing external memory. For a passive network across M=100000 slots telescope the product unitaries. The prior square loss cap .32 from MLS3 gives a passive floor above .000112−.32 Mη>.000110. This uses the prior lower bound before taking worst case, not a bound on the loss over the entire disk.

A first active estimate using 4 Mη on the full disk gave an upper bound near .000118 and did not separate. Instead use independent fresh preparations. Let

    ε=(.00252+.000030+.000702)²,
    p=(1−.89⁶)(1−ε)−η.

The first-survivor comparison of MOP2 and SMC3 gives success at least p+η and conditional sign bias at most .003080+2ε in the auxiliary experiment. Restoring W costs at most η in variation and leaves success at least p. Conditioning on success costs at most η/p in variation: the common submeasure restricted to success loses at most η from the larger success mass, then divide by that larger mass. Therefore use bias b=.003080+2ε+2η/p. With m=50000p the two-coordinate bound 2(1/m+3/m²+10⁻¹⁰+b²) is below .000101. This comparison is unconditional under the model. It does not validate the model.

## AXC3 · NO-GO · Limits of the geometry argument

Translate both dot profiles by w/2 along the axis while leaving rail profiles fixed. At d=1 the mixed second moment of the difference kernel now gives W=z²/4+O(z⁴): only the two cross terms acquire the added squared displacement 1/4. Since |x−y|≤2, the absolute error is bounded by 4·(3/8)(2z)⁴. At z=.004 the mixed coefficient exceeds .00000399. Thus the centered fourth-order guarantee is lost. The displacement is an electrostatic stress test, not a claim of failed information transfer.

Even at perfect centering the rigid law is not the literal microscopic Coulomb operator on all orbital levels. For a box eigenstate of index n the variance is 1/12−1/(2n²π²). Replacing ground by n=2 changes the leading diagonal pair energy by −3 z²/(16π² d³), with magnitude of the remainder at most 3z⁴/(8d⁵). This is nonzero for 0<z≤.004 and d≥1. Hence a single orbital-independent capacitance cannot reproduce even all diagonal matrix elements. The proof does not control these deviations across the passive arm or same-port microscopic repulsion.

Next test orbital-dependent electrostatics during readout, with explicit same-port regularization, before drawing a hardware conclusion.
