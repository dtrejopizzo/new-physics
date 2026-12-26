# Finite precision without a hard energy cutoff

## Record check

12 December 2026. Post-CN7 question in the [protocol](DESIGN.md). Rechecked [the register](../../05-meta-and-planning/ROUTES-INDEX.md) and [brief](../../01-context/RESEARCH-BRIEF.md) for reconstruction, finite angles, Radon, approximation and minimax error. The [literature supplement](bibliography/CALIBRATION-REVIEW.md) includes ideal and noisy homodyne reconstruction. The objective here is a single-use Bayesian decision following auxiliary calibration. This uses an independent preparation budget and the vacuum envelope in [CN1](CANONICAL.md).

## CN14 · PROVED · A uniform calibration guarantee

Let every admissible seed satisfy $\operatorname{tr}\sigma N\le E$. Allow M equally spaced **sharp seed quadrature** calibrations modulo $\pi$ with n independent preparations per direction, independent of all signal trials. Count all Mn calibrated copies and M settings. For a conjugated auxiliary reverse the sign of the momentum axis. No seed labels or extra quadrature data are available during signal readout. Calibration in this theorem is ideal. Detector smearing or drift in the calibration stage changes the bound.

Define $\Delta=\pi/(2M)$ and
$$
 B=n^{-1/2}+(\sqrt{\pi(2E+1)}+2)\Delta .
$$
The term $n^{-1/2}$ is zero if the **complete** line laws are given. For $0<\gamma<1$ put $b=B/\gamma$ for empirical calibration, or $b=B$ with exact laws. With probability at least $1-\gamma$ for the calibration sample, the following procedure produces a classical density $\tilde f$ with
$$
 {\rm TV}(f_\sigma,\tilde f)\le
 \delta=\min(1,2\sqrt{(2E+2)b}).
$$
The probability and error apply to each fixed seed with the same constants. This is not a statement about a common draw across different seeds.

**Construction.** In (1) replace $\chi_\sigma(-\xi)$ by the empirical characteristic evaluated at the same radius on the closest signed calibration line. Choose ties antipodally and retain $e^{-|\xi|^2/4}$. The inverse transform h is real and bounded. For a fixed vector the empirical part has expected absolute error at most $1/\sqrt n$ before multiplication, since the complex exponential has modulus one. For two directions of radius r separated by at most $\Delta$, the characteristic functions differ by at most
$$
 r\Delta\sqrt{2E+1}+r^2\Delta/2.
$$
Indeed factor the two Weyl unitaries using the group law. The scalar commutation phase contributes at most half the symplectic product in absolute value. For the difference vector d, the spectral inequality $|e^{iu}-1|\le|u|$ gives $\|(e^{id^T R}-I)\sqrt\sigma\|_2\le|d|\sqrt{2E+1}$ in Hilbert–Schmidt norm. Use trace Cauchy–Schwarz and $|d|\le r\Delta$. This does not require a photon-number tail model.

By Fourier inversion the expected supremum error in h is bounded by the integral of expected absolute errors divided by $(2\pi)^2$. The radial integrals of $r,r^2,r^3$ against $e^{-r^2/4}$ are $2,2\sqrt\pi,8$ respectively, so the bound is $B/\pi$. This controls all frequencies without treating values at different radii as independent. Markov's inequality yields the bound $b/\pi$ on the stated event. In the deterministic case the bound holds directly.

Clip h below at zero, restrict to a disk of radius T and normalize. The deleted tail of the true law is at most $(2E+2)/T^2$ by its second moment. Clipping cannot enlarge pointwise error on this disk. Normalization at most doubles the one-norm error, so the total variation is at most $bT^2+(2E+2)/T^2$. Take $T^2=\sqrt{(2E+2)/b}$. If the unnormalized mass is zero the original error is at least one and any probability density suffices. The surrogate need not be an admissible quantum seed. It serves only to compute a rule for an already physical measurement.

### From density error to risk and an actual decision rule

For $H>0$ restrict the click estimates to norm at most H and set the erasure estimate to zero. Use the posterior mean under $\tilde f$ projected onto that closed disk, the optimal constrained estimate. Let $\tilde R_H$ be its computed per-incident risk under the surrogate. Define
$$
 e_H=2s e^{-H^2/(2s)},\qquad
 K_H=4H\sqrt{2s}+2H^2 .
$$
Then on the same event the true optimum in (2) is bracketed by
$$
 \tilde R_H-\eta(K_H\delta+e_H)
 \ \le R_\sigma(s)\ \le\ 
 \tilde R_H+\eta K_H\delta .
$$
The excess error of the implemented clipped surrogate rule on the true measurement is at most $\eta(2K_H\delta+e_H)$.

Indeed, for a fixed displacement, the two laws on clicks differ by at most $\delta$ in total variation by translation. The loss minus the common $|\theta|^2$ is bounded by $2H|\theta|+H^2$. Integrate the difference against the common prior and use $\mathbb E|\Theta|\le\sqrt{2s}$. The same bound applies to the infima over constrained rules. Under the true law the cost of constraining the posterior mean is the expected squared distance to the disk. Conditional Jensen for squared distance bounds it by $\mathbb E[(|\Theta|^2-H^2)_+]=e_H$, since $|\Theta|^2$ is exponential of mean $2s$. This proves both assertions.

For prescribed regret first choose H for the clipping term, then increase M and n so the second term reaches the desired tolerance. This is a conservative existence guarantee, with no claim of sample optimality. It counts physical preparations. The displayed integrals define the estimator mathematically. For empirical calibration on bounded disks, finite computation can approximate them by truncating the radial Fourier integral at U (additional uniform density error at most $e^{-U^2/4}/\pi$), then integrating the continuous kernels separately on each angular sector using the recorded finite samples. Include this extra approximation in b before normalization. A posterior denominator on any compact outcome disk has a positive lower bound from the Gaussian prior and bounded surrogate support. Outside that disk one can set the estimate to zero, bounding changes for the surrogate by Gaussian tails enlarged by T and using the same TV transfer.

Thus [CN7](FINITE-CALIBRATION.md) is compatible with uniform approximation. Finitely many projected laws leave some exact ambiguity, but that ambiguity can be bounded in a specified loss, even uniformly over an energy class with unbounded support.
