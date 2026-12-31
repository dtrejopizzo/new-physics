# CLOSED · A common transfer scale from an internal two-body reference
## Record check
[Screen](bibliography/). Reopen [1579 C](../phase-1579-randomized-port/FINAL-MEMO.md) by changing the upstream operation. Use the [1553](../phase-1553-bath-pattern/FINAL-MEMO.md) disk, collection rows and vacuum, with no companion or bath readout. The allocation, pulse and numerical box are post-design. All gates and priority OPEN.

## CP1580A · PROVED · Exact disk inverse
Order the two blocks as (1,3) and (2,4). On each measure the second quantization of a Pauli matrix (one-body sum), implemented by a two-rail basis change and number difference. This vanishes on empty and double occupations. The product D of the differences lies in [−1,1]. In block order, the source sector with one per block has diagonal (2,1,1,2)/8 and entry (00,11)=z/4 with its adjoint. Both complementary kets retain their signs. The other two words are double occupations. The full one-body density is I/2.

Apply a fixed Hadamard on block one before the port. Choose analyzer axes XZ, ZX, ZY. Pulled back through the Hadamard these are ZZ, XX, XY. Direct contraction gives 1/4, Re(z)/2, −Im(z)/2 respectively. The last sign uses Y₀₁=−i. Define scores 4D, 2D, −2D respectively.

For every independent diagonal bath pair law, even selected after seeing the axes, the conditional score means are

    g (1, Re z, Im z),     g=(η λ t)²,

where λ is common gate acceptance. Indeed the product is normally ordered across disjoint blocks. Terms changing source charge vanish. In mixed terms the source contraction is either cross-block zero or the trace of one Pauli times 1/2. Pure bath terms vanish since one factor is off-diagonal. Only the pure source term survives with four amplitude factors. Common independent loss contributes two intensity factors. Thus a known correlation calibrates the unknown disk without a separate standard. This changes the allowed source controls.

## CP1580B · PROVED · Finite window and response
Take independent fresh chiral lines per trial with vacuum outside the named inputs. Use angular frequency, unitary Fourier convention and common incident packet with constant amplitude 1/√B on [B,2B], B>0, zero elsewhere. All occupied inputs have positive incident energy. Its time density is bounded by 2/(π B u²) at u≠0 by integrating the exponential. Choose L=27/B. On |u|≤L accept fully. Over the next τ on each side taper the capture amplitude by cos(π(|u|−L)/(2τ)), then zero. A pointwise vacuum splitter realizes this by a Lipschitz angle of slew π/(2τ), so take τ≥π/(2Ω) for angular slew cap Ω. Total aperture is 2(L+τ). Use static frequency-flat rail scattering throughout the aperture, preselect analyzers before arrival and allow setup time between trials.

Projection into the counted lines maps each occupied packet to the same tapered packet on its own rail with squared norm λ≥1−4/(π B L)>19/20. Orthogonal lost lines complete the isometry. Hence counting whole transmitted rails gives exactly the common thinning used in A. This is a time-domain dilation with vacuum auxiliary lines, not a positive-frequency projection after switching. It prices slew, not strict control Fourier support, filled-sea dynamics, or reset throughput.

## CP1580C · PROVED · Joint calibration and reconstruction
Before each fresh uniform axis draw let t≥.4, η≥.9 and λ≥.95 be predictable, with port intensities nonnegative and summing to at most one. Allow arbitrary past dependence. The diagonal bath law may react to the current draw. Multiply the selected score by three and put zeros in the other entries. Average these vectors over N trials to obtain (a,v). Put G equal to the realized average g and h=(.4·.9·.95)². Estimate z by projecting v/max(a,h) onto the unit disk.

The errors e=v−Gz and f=a−G are averages of martingale differences. Conditional second moments before centering are bounded by 3(4+4)=24 for the vector and 3·16=48 for the scalar by exclusive selection. Centering reduces these bounds. Orthogonality gives E||e||²≤24/N and E f²≤48/N even for random G. Since |max(a,h)−G|≤|f|, nonexpansion of disk projection and the L² triangle inequality give

    risk ≤ (√24+√48)²/(N h²) < 140/(N h²) < .103 at N=100000.

All shots count, including zeros. This proves consistency for a continuous two-real-parameter family. An initial 72 numerator from the untruncated residual was discarded because denominator clipping changes that residual. If gain depends on the setting, even the ratio of population moments is biased: double t on ZX alone and its inferred coordinate quadruples before projection.

## CP1580D · NO-GO · Coherent nuisance
At t=b=.4 let the bath supply an independent copy of the rotated family with opposite disk point. Swapping source and bath preserves every collected row and interchanges the two hypotheses. Even states have an ordinary product on even observables and the fermionic swap exchanges the preparations. Thus the collected states agree for z=±1 with their respective opposite baths. Averaging squared distances gives worst risk at least one, attained by zero. This requires a coherent nuisance class, outside A.

## CP1580E · NUMERICAL · Controls
[Exact probes](checks/local.py) reproduce the three contractions, diagonal cancellation and revised [risk bound](experiments/local.txt). Next characterize which coherent bath tensors can be rejected by upstream cycling under a common physical response, and whether a filled positive-energy channel admits the same transfer. No hardware advantage is inferred.
