# CLOSED · The cost of a delayed request

## Record check

See [design](DESIGN.md) and [screen](bibliography/). The uncompressed resource here is the captured quantum pair before reading its occupations, as in DT5. The comparison with randomized projective settings was added after deriving the arbitrary POVM bound. No priority claim.

## CS1 — PROVED · Sharp cost for arbitrary readout

Use a uniform binary label for either of two tasks on one copy. Measure before disclosure of the task. Conditional inputs are block diagonal in charge 0,1,2 with a common task average. Write the full differences of the two density matrices for each task on the one-particle sector in suitable coordinates as
$$
 bI+LZ,\qquad mI+HX,\qquad 0\le b<L,\quad 0<m<H .
$$
Axes can be rotated and labels exchanged. Write $c_j$ for half the sum of absolute differences on the empty and double sectors. Let $V_j=2P_j-1$ with optimal decoding. Charge refinement preserves every possible strategy and can only help, since coherences across sectors never enter probabilities. Scalar sectors contribute $c_j$ independently. Set
$$
 R=c_1+L-V_1,\quad W=V_2-c_2-m,\quad
 K=\frac{H^2-m^2}{m(L-b)} .
$$
Then $R\ge0$, $W\le KR$, and the supremum of W at loss at most $t$ divided by $t$ tends to K as $t\downarrow0$. The same slope applies in success units since both changes halve.

Indeed every one-particle POVM is a probability distribution of Bloch vectors with mean zero as in [SG2](../phase-041-signal-geometry/FINAL-MEMO.md). This is the normalized trace representation of the sector, not a trace on the sea. The preparation determinant test there gives $x^2+z^2\le1$. Conversely every such distribution gives effects with these coordinates by setting the unused component to zero. With expectation over this distribution, the sector scores are $E|b+Lz|$ and $E|m+Hx|$. The zero means yield
$$
 R=E\min\{(L-b)(1-z),(L+b)(1+z)\},\quad
 W=2E(-m-Hx)_+ .
$$
Hence the ratio is bounded by the maximum of
$2(H\sqrt{1-u^2}-m)_+/[(L-b)(1-u)]$ for $u=|z|<1$. The poles add no numerator. Substituting $q=\sqrt{(1+u)/(1-u)}$ reduces the numerator after division by $1-u$ to the positive part of $2Hq-m(1+q^2)$, maximized at $q=H/m$. This proves the bound, including coarse records by monotonicity. At zero loss only the poles occur, so the second sector advantage is m.

For sharpness put $z_*=(H^2-m^2)/(H^2+m^2)$, $h=\sqrt{1-z_*^2}$. Give the direction $(-h,z_*)$ mass $p$, and two directions $(a,\pm\sqrt{1-a^2})$ total mass $1-p$ with $a=ph/(1-p)$. Their mass difference (positive minus negative pole) is $-pz_*/\sqrt{1-a^2}$. These are nonnegative masses for small p by continuity at zero. Their means cancel exactly. The gain is $2p(Hh-m)$ and the loss is $p(L-b)(1-z_*)+O(p^2)$ since $1-\sqrt{1-a^2}\le a^2$. Loss is analytic near zero with positive derivative, hence invertible there. This establishes the stated limit. The scalar sector reports may be merged with matching sign decisions. The three effects are not three captured signal modes.

## CS2 — PROVED · Randomized basis control

For a projective basis the distribution is antipodal and the sector scores are $\max(b,L|z|)$ and $\max(m,H|x|)$. With the basis recorded, arbitrary randomization gives the sharp slope
$$
 K_{\rm basis}=\max\left\{\frac{H-m}{L-b},\frac{H^2-m^2}{2mL}\right\}.
$$
For $|z|\le b/L$ choose zero to maximize the ratio. Above that threshold the preceding quadratic gives the second term if $z_*\ge b/L$. If not, the optimum in this range is at the threshold and dominated by the first term. In this latter case the second displayed term is also dominated, since $(L-b)/L<2m^2/(H^2+m^2)\le2m/(H+m)$. Mixing the maximizing basis with Z achieves the line for sufficiently small loss. Both terms are strictly below K. At $m=0$ the finite-slope hypothesis fails since a rotation through angle t costs $L(1-\cos t)$ and gains $H\sin t$ near zero. For $m\ge H$ the second sector score is constant.

## CS3 — CONDITIONAL · Electron implementation

Use the two orthonormal spectral rails, ideal filled sea, passive common loss and two fixed tilted captures of [Paper 01](../../04-papers/01-two-mode-discrimination/main.tex), sections 6–7. Task one uses the Y eigenstates of the rails. Let T be their two-column aperture transfer from the rail basis to the captured pair before loss. For any source axis n define $a_n=\eta\mathrm{tr}(T\sigma_nT^*)/2$. Choose task two along $(a_Z,0,-a_X)/\sqrt{a_Z^2+a_X^2}$ when defined, otherwise any transverse axis. Both preparations average to the same mixed one-electron excess by linearity on the incident rail space. Each sign separately is a Slater excitation. Equal prior, source band, copy count, aperture and capture are identical. Label choices are hidden until after acquisition and only the task is disclosed for decoding.

For task j let D and E be half differences of double and empty probabilities. Wick expansion gives $D-E=a_j$ and one-particle difference $(-D-E)I+\ell_j\cdot\sigma$, with $\ell_j$ the traceless coefficient of $\eta T\sigma_j T^*$. Taking determinants for every linear combination of the two axes gives $\ell_i\cdot\ell_j=\eta^2|\det T|^2\delta_{ij}+a_i a_j$. Thus the chosen axes make the sector contrasts perpendicular. This realizes CS1 with $H=\eta|\det T|$, $L=\sqrt{H^2+a_Y^2}$, biases $|D+E|$ and scalar advantages $|D|+|E|$ per task. The average-commutant split of [CG1](../phase-042-conditional-gram/FINAL-MEMO.md) here reduces to a charge-refined split, and its one-particle positivity is precisely the Pauli Gram determinant used above. Unlike an unrestricted disk, the scalar offsets determine whether the cost is linear.

## CS4 — NUMERICAL · Prospective test

At 80 percent efficiency the [calculation](checks/) gives maximal primary success about 0.65261843, at which the best secondary success is about 0.51198482 versus 0.65152653 alone. The sharp slopes are about 25.45 and 12.11 respectively (use the formula and stored parameters for exact rounding). A violation of either upper line beyond calibrated joint uncertainty challenges that model. These are local slopes, not predictions of a finite gain obtained by extrapolating them.

At the same fixed capture the arbitrary class permits extra readout resources. To match hardware ceilings, allow both strategies a charge-preserving dilation with one extra empty output rail and the same classical recording capacity. In the one-particle sector the three rank-one effects give three rows of an isometry by completeness, extendible to a three-mode unitary. Count total charge to distinguish the scalar sectors. With a second particle present every two-count word carries the same scalar-sector decision. The basis control leaves the ancilla idle. This requires ideal lossless processing after common attenuation and number resolution on all three outputs. It is not a claim of improved performance with two binary counters alone. No detector data or device-specific calibration are supplied.

## Decision

Routes 043-1 and 043-2 answer the fixed-plane question. The prior-art status of the tangent and the scope beyond two captured modes need independent challenge. Varying the capture plane is outside the comparison.
