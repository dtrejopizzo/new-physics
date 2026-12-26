# A clocked orbital test with finite arms

## Record check

12 December 2026. See [design](DESIGN.md) for the record and literature precheck, [source review](bibliography/), [GL1–3](../phase-028-orbital-readout/COLLISION.md), [GT1–3](../phase-028-orbital-readout/TRIAL.md), [GX1](../phase-028-orbital-readout/RECOVERY.md) and [the monitoring assumptions](../phase-027-memory-witness/CUT.md). Routes 028-28 and 028-31 left a finite time and a short certificate open. Here the input restriction, open ends, synchronized capture, masks and linear readout are part of the detector. The infinite-time stationary scattering operator does not occur. The lead size, times and error allocation were chosen after 028. The first run in this phase used the parameters below. They have not been optimized.

## NC1 · Definition · Exact question about a finite device

Use the depleted band and two occupied guide labels of GL1. On the sector with exactly one electron per guide, the ordered creation map realizes the two orbital factors. Internal labels are arbitrary spectators. Assume no transfer of particles between guides. Work in units $E_0=h/T$ and $\hbar/E_0=T/(2\pi)$ with $T=100$ ps. At time $-32$ take the incident isometry of [NI1](INTERFACE.md) followed by projection to sites $-384,\ldots,-1$. Call this contraction L. In particular, for an incident unit energy amplitude $\psi$ in $L^2([.05,2.05],du)$,
$$
 (L\psi)_{-n}=\int_{p_-}^{p_+}\sqrt{v/(2\pi)}\,\psi(u)e^{i(32u-np)}\,dp,\qquad
 u=4(1-\cos p),\quad v=4\sin p,\quad 1\le n\le384 .
$$
The endpoints have energies .05 and 2.05 and positive momenta. The independent reference occupies the reflected sites with amplitudes $Lf$, for $f=\cos(\pi(u-1.05)/2)$. Fix $g=e^{i\theta}f$ for either a delay $\theta=2\pi u$ or a translation $\theta=-32\sqrt u$. Angles are in radians. Keep both launches subnormalized. A failed load of either carrier rejects. This specifies a coherent capture instrument. An arrival count which measures the occupied site at launch would destroy the superposition.

Both open chains have all sites $-384,\ldots,384$, with zero amplitude on exterior ghost sites. For nearest-neighbor hopping $A_1$ of weight $-2$, let
$$
 A=A_1\otimes I+I\otimes A_1,\quad H_0=8I+A,\qquad
 H=H_0+2000P,\quad P=\sum_{j=-40}^{40}|j,j\rangle\langle j,j|.
$$
The self-adjoint matrices have full domain. The signal path qubit selects the bypass or active Hamiltonian with equal amplitudes. Start the two arms together. Evolve for $t=112$ to time $+80$ and then freeze both. Let $G$ project onto configurations in which **both** sites have magnitude at least 41. All other outcomes reject, including trapped, early-returned or late carriers in the masked region. Any reflection from a hard end is part of this exact model. Membership in G measures occupied output sites at the deadline, without a velocity test or a first-crossing assumption.

Write B for simultaneous site inversion and $w=L\psi\otimes(\mathrm{mirror}\,Lf)$. Read the sign of the product of path X and both individual inversion parities. Accept on minus only. Orthogonal path readout and commutation of G with both parities give
$$
 1-q_\psi=\tfrac14\|G(y_H-B y_0)\|^2,\qquad
 y_H=e^{-itH}w,\quad y_0=e^{-itH_0}w .
$$
Equivalently,
$$
 q_\psi=1-\|w\|^2+
 \tfrac12\big(\|(I-G)y_H\|^2+\|(I-G)y_0\|^2\big)
 +\tfrac14\|G(y_H+B y_0)\|^2 .
$$
The three nonnegative terms are launch, collection and parity costs per incident. The formula defines an effect Q by linear extension. It also describes correlated signals by tracing over spectator labels.

## NC2 · PROVED · Finite-time protection with inefficient loading

For every t and every size with mirrored halves,
$$
                       Q\succeq (I-|f\rangle\langle f|)/4 .
$$
Here the independent reference uses the same L up to inversion. The conclusion does not require near-unit capture, infinite leads, perfect reflection, or separation of dispersive tails.

**Proof.** On the successful launch quadrant let D exchange the two orbital coordinates. This leaves the spin factors untouched. Both D and B commute with $S_t=e^{itH_0}e^{-itH}$. On $D=-1$ the contact is zero and the two evolutions coincide, so $S_t=I$ there. The product $C=BD$ preserves the launch quadrant and interchanges magnitudes. The maps $(I\pm D)/\sqrt2$ are isometries from that quadrant since its exchanged image is disjoint. In a $C=c$ eigenspace, $B=cD$. Consequently without the mask the rejection of a unit quadrant vector is
$$
 \tfrac12+\tfrac{c}{4}\left(\operatorname{Re}
 \langle w_+,S_t w_+\rangle-1\right),\qquad w_+=(I+D)w/\sqrt2 .
$$
There are no cross terms between C sectors. This is at least zero for $c=1$ and at least $1/2$ for $c=-1$. Decreasing the acceptance by the mask preserves the bound $(I-C)/4$ on the quadrant.

Set $K=L^\dagger L$, $b=\langle f,Kf\rangle$ and $F=|f\rangle\langle f|$. Pull back this inequality and include failed launches to get
$$
                    4Q\succeq4I-3bK-KFK .
$$
For a unit $\psi$, put $d=\langle\psi,(I-K)\psi\rangle$. By Cauchy–Schwarz in the positive form $I-K$,
$$
 \langle\psi,(KFK-F)\psi\rangle
 \le 2\sqrt{(1-b)d}+(1-b)d
 \le 3\max(1-b,d)\le3\langle\psi,(I-bK)\psi\rangle .
$$
This proves the incident bound. Tensor the inequality with identity for any internal register. A label-dependent transfer or a reference correlated with the signal would change the assumptions.

With the interaction off, the two copies of the propagated quadrant and its joint inversion are orthogonal **before** masking. Thus $q\ge1/2$ for every input. Equality at finite time need not persist after masking. This is a comparison of one specified parity decision. [Site-resolved outputs](PASSIVE.md) test a much larger family of decisions.

## NC3 · CONDITIONAL · Cost of stopping the measurement

The 81 paired sites span 80 spacings, about 6.63 micrometers at the [GT3 curvature scale](../phase-028-orbital-readout/TRIAL.md). The full span per guide is about 63.68 micrometers. The propagation lasts $112T/(2\pi)=1.78254$ ns. The launch anticipates the nominal origin by 509.3 ps. Assume a second signal rail for the bypass. Fold each guide about site zero to bring mirror sites together. At the stop use a layer of pairwise Hadamards for mirror signs, and one for the signal path at corresponding sites. Disable unused links. At the [NI3 control scale](INTERFACE.md), each layer takes 0.5 ps, excluding timing margins. A central-site mask can be wired into the site reporting rule. The contact and ordinary hopping must be off or compensated during mixing. This requires the indicated links and phase coherence through all rails.

A finite reporting convention for both branches allows another 300 ps after the propagation deadline, including the two layers, storage, counting, synchronization and the classical comparison. Every missing report has the stipulated default. With this allowance both circuits have a common **assumed** outer deadline of 2.083 ns after synchronized capture. No feasibility claim follows for these controllers or latencies. Hard switches are an idealization. Bounds on their integrated discrepancy and the issue of loading a continuum are in [the budget](DECISION.md). Every reference shot costs a fresh electron. The conditional phase branch has additional rails. No input clock, switching rate, output electronics or ancillary coherence is inferred from T alone.
