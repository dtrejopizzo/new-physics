# Sharing a storage slot can beat every dedicated pair

## Record check

13 December 2026. [Design and adaptive choices](../03-research/phase-039-training-cost/DESIGN.md#distributed-encoding-with-no-perfect-pair), [screen](../03-research/phase-039-training-cost/bibliography/), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-345. Extend [GNF3](PROTECTED-PAIR.md) below perfect visibility. The pilot suggested the rotation. Only the analytic witness is used as evidence. No claim of priority.

Use the [GNE](OFFSET-OPTIMUM.md) source and normalization throughout. One particle, fair binary signs and requests H,J, initial transmission .8, passive capture from eight to five modes, independent additional survival q, a single common blank, no advance record, arbitrary binary effect after learning the request. The raw score R gives success $1/2+qR/115$. The unrestricted early benchmark is $1/2+32/115$. Conditional on survival use the channel $V\,\mathrm{id}+(1-V)\Delta$, where $\Delta$ removes off-diagonals in the physical storage basis. This convex mixture gives every pair visibility V. No branch flag is available.

## GNG1 · PROVED · Exact benchmark

Dedicate two physical slots exclusively to path four and the other three to the remaining paths. Allow arbitrary contractions within both groups and unrestricted decoding. Put $c=\sqrt{45}, r=2/(1+c), z=c-1+4/(1+c), M=\sqrt{16+9V^2}$. Then the exact maximum is
$$B(V)=16+z+2M.$$

Fix deterministic blank replies and absorb their signs into the contrasts. As in GNE, maximize the positive trace of each signed compression. The source and stored differences are block diagonal, so off-block decoder entries contribute nothing. The first group of three paths contributes at most $16+z$. Otherwise append a perfect fourth path scoring ten for either sign convention and simulate the first group's noise in its decoder, contradicting GNE2.

For path four the original signed Pauli vectors a,b have lengths five, $|a+b|\le8$ and $\|aa^t+bb^t\|=32$ by GNE4. If either noisy compression is semidefinite, one optimal projection is zero or identity. The replies then commute and can be recorded early including the loss branch. The fourth-path early bound is eight, since each joint effect earns at most eight times half its trace in the original traceless problem (the possible signed sums have lengths at most eight).

Otherwise each positive trace is its scalar part plus its Bloch length. Normalize the largest singular value of the contraction to one by quadratic homogeneity. For second singular value s put $u=(1+s^2)/2$. Multiplication on both sides by $\mathrm{diag}(1,s)$ maps a Pauli vector to $(s a_x,s a_y,u a_z)$ plus scalar $(1-u)a_z$, up to common rotations from the singular vectors. Thus the summed scalar is at most $8(1-u)$. The linear vector map has norm u. The squared lengths after dephasing sum to at most
$$50V^2u^2+32(1-V^2)u^2,$$
since the protected component pulls back to a vector of length at most u. Cauchy bounds the total score by $8(1-u)+2Mu\le2M$.

For attainment use GNE3 with positive signs and
$$ f=r|1,1\rangle+\sqrt{1-r^2}|2,0\rangle,\quad
x,y=(|1,0\rangle\pm f)/\sqrt2,\quad w=|3,0\rangle.$$
Read H positively on all three, J positively on y,w alone. Their diagonals suffice and yield $16+z$. On path four choose coordinates with contrasts $4\sigma Z+3X$ for $\sigma=+1,-1$ respectively, using Pauli matrices Z,X. The positive effects
$$D_\sigma=\tfrac12[I+(4\sigma Z+3VX)/M]$$
attain $2M$. This proves the benchmark even with filtering. It does not bound general pre-mixing between paths.

## GNG2 · PROVED · Distributed witness

Keep the same capture subspace and logical decoder. Set $t=\tan\theta=V/20$, $a=\cos\theta|0\rangle+\sin\theta|1\rangle$ on the qubit and take the physical basis
$$ (x+a)/\sqrt2,\quad (x-a)/\sqrt2,\quad a^\perp,\quad y,\quad w.$$
Undo the encoding before applying the stated decoder. Put $C=(1-t^2)/(1+t^2), S=2t/(1+t^2)$. By GNE3 the x diagonals are $h=(7+c-(c+1)r^2+4r)/2$ and $-j=-4r$. Then
$$ W=B+(1-V)F/M,\qquad
F=(-32+18V)S^2+
\frac{(h+j-8C)(4C-M)+(h-j-6S)3VS}{4}.$$

Indeed the identity branch is unchanged. In the diagonal branch tilting alone changes the score by
$\sum_{\sigma}[(4\sigma C+3S)(4\sigma C+3VS)-16]/M$.
Balanced mixing then replaces the two diagonal entries on x,a by their mean because neither contrast nor decoder has x,a coherence. For x entry $d_\sigma=h,-j$ the extra contribution is
$(d_\sigma-4\sigma C-3S)[(4\sigma C+3VS)/M-\sigma]/4$.
Summing gives the formula. The x,y off-diagonal never enters these diagonals.

For $0<V<1$, $.0997V\le S\le .1V$, $1-C\le V^2/200$ and $M-4C\le1.145V^2$ by rationalizing $M-4$. Also $0<h+j-8C<.192$ and $h-j-6S>5.475$. Thus
$$F/V^2\ge-.32-.192(1.145)/4+5.475(3)(.0997)/4>.03.$$
Consequently $W-B>.006(1-V)V^2$. The witness ties at both endpoints. This strict improvement is relative to dedicated pairs, without global optimality for noisy encodings.

## GNG3 · PROVED · Crossing the early bound

[Verification](../05-meta-and-planning/verify.py) encloses the probabilities below with error below $10^{-9}$.

| V | q | Best dedicated | Witness |
|---|---|---|---|
| .9352 | 1 | .778250462 | .778272014 |
| .9445 | .999 | .778251485 | .778270333 |

Both rows straddle .778260869565… strictly. Continuity extends the separation to neighborhoods within the parameter domain. The settings were selected after examining the crossover. No detector speed follows without a calibrated visibility law.

## GNG4 · CONDITIONAL · Resolution cost

Assume independent Bernoulli trials in each arm at the second setting, with all blank events retained and absolute systematic success biases bounded separately by .000002. Use a common cut at the early benchmark plus .0000045. Both means lie on the predicted sides by more than .0000024 even allowing the same bias for an early arm. With $1.1\times10^{12}$ trials per arm the one-sided Hoeffding error per arm is below .000004. This conservative sufficient count excludes calibration. A comparison of particular devices alone cannot certify an optimum. Uncalibrated rotation loss, phase drift or dependence could erase this small separation. No experiment has been run.
