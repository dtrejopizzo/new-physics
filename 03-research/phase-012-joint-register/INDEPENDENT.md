# Temporal verification of four fixed readouts

12 December 2026. Check of the [joint-register design](DESIGN.md) at the selected plane and axes.

## Record check

Read the [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [005 time calculation](../phase-005-detector-response/INDEPENDENT.md), [009 independent check](../phase-009-information-disturbance/INDEPENDENT.md), [009 time code](../phase-009-information-disturbance/checks/temporal.py), [target](JOINT-TARGET.md), [decoder](DECODER.md), [visibility program](checks/visibility.py) and [second witness](checks/witness.py). Searched the project for sign floor, orientation, principal value, inversion and reflected gates. The earlier direct calculation supplies a check on the C-pair sign and a tested discretization for the sea. This control implements the existing protocol. It proposes no separate route or priority claim.

## Protocol before the run

Repeat at Gauss–Legendre orders 320 and 384. Rotate sampled gates in the direct orientation. Also check conjugate reflection **after** rotation. Compare the four Pauli coefficients of every word, the two y laws, raw equal-prior sign success, each reciprocal inverse length and visibility between orders with absolute tolerance $10^{-11}$. Check the same tolerance on the sign and visibility against the [C-plane](experiments/visibility.txt) and [J-plane](experiments/witness.txt) records after estimation. Check sampled Gram matrices, Fourier sign, normalization, positivity, reflection, inverse residuals and an oblique pure state to $10^{-11}$, inverse coordinates between orders to $5\,10^{-9}$, derivative prices to $2\,10^{-6}$. Preserve the selected gates and axes on failure. Differences much below the tolerances require the separate outward calculation.

## JD1 · NUMERICAL · Direct reconstruction

Run [the standalone program](checks/direct.py) from this directory with standard-library Python. The [retained output](experiments/direct.txt) used Python 3.9.6, deterministic binary64 and no external inputs.

    python3 -I -S -B -W error checks/direct.py

### Inputs and conventions

Use the two integer arrays PAIR of length 160 in each row from [the C calculation](checks/visibility.py) with real and imaginary units $10^{-9}$. They agree entry by entry with the old temporal control. For J use the two length-32 integer rows SELECTED from [the J calculation](checks/witness.py), real at odd sine indices and imaginary at even indices, in units $10^{-7}$. All indices start at one. On the translated dimensionless aperture $x=t/T+1/2\in(0,1)$, $T=100$ ps, sample the sums in $\sqrt2\sin(k\pi x)$ and their derivatives. Orthonormalize by Gram–Schmidt in row order using quadrature and propagate the same coefficients to the derivatives. For an axis n normalized from the following inputs choose the two gate columns $(u,v)^t,(-\bar v,u)^t$ with $u=\sqrt{(1+n_z)/2}$ and $v=(n_x+i n_y)/(2u)$.

| Gate pair | Setting | Axis input |
|---|---|---|
| J | J | $(0,1,0)$ |
| C | Original | $(0,0,1)$ |
| C | Normal | $(0.0411814325475512101,0.9951352858003803549,-0.0894977796837820945)$ |
| C | Rim | $(63746879334,-1105309877585,9938522345395)$ |

Normal uses the decimal approximation printed as Unconstrained in the visibility output. No optimum or axis was fitted here. In the direct convention, apply the complex coefficients to the basis waveforms themselves. For the second check send each resulting waveform to $\bar g(1-x)$ and each derivative to $-\bar g'(1-x)$. Both orientations retain all four words per incident electron.

### Physical law before inversion

Use $y=2x-1$ and projected rail amplitudes from the overlaps with $e^{-i\pi(21/20)y}[\operatorname{sinc}(y-j/2)+\operatorname{sinc}(y+j/2)]$, $j=1,3$, without normalizing the restriction. The inner product is linear in its second argument. The [time routines](../phase-009-information-disturbance/checks/temporal.py) use Gauss–Legendre nodes from the Legendre recursion and Newton iteration, compensated summation of real and imaginary parts and the sharp zero-temperature sea kernel
$$
 A(f,g)=\tfrac12\langle f,g\rangle+
 \frac{i}{4\pi}\int_0^1\!\int_0^1
 \frac{\bar f(x)g(z)-\bar f(z)g(x)}{x-z}\,dz\,dx .
$$
Use $\bar f'g-\bar f g'$ on the diagonal. The sign check is $A(1,x)=1/4-i/(4\pi)$. This directly integrates the antisymmetrized principal value. The spectral sine-integral matrix and Taylor projection coefficients of the optimization are absent.

For the pure spinor c let q be its two gate overlaps and $M=(4/5)(A+qq^*)$. Write $a=M_{11},b=M_{22},h=|M_{12}|^2$. The [one-electron word law](../phase-009-information-disturbance/COINCIDENCES.md) is
$$
 (ab-h,\ a(1-b)+h,\ (1-a)b+h,\ (1-a)(1-b)-h)
$$
in order $11,10,01,00$. Evaluate on the six Pauli poles. Before computing any inverse, take half the sum of the larger probabilities word by word on the two y inputs. This is the raw equal-prior sign success. For each word use half differences along each axis to obtain $d_x,d_y,d_z$ and the common mean of opposite poles for w. The effect is $wI+d\cdot\sigma$. This also tests the mixed centre without substituting a mean covariance into a determinant. Check the prediction separately on $(2,1+2i)^t/3$ with Bloch coordinates $(4,8,-1)^t/9$.

Use Gauss–Jordan elimination with partial pivoting on the four real rows $(w,d_x,d_y,d_z)$ augmented by the identity. Reject a pivot of magnitude at most $10^{-12}$. The inverse columns have form $(1,r_i^t)^t$ by normalization. Test both inverse identities and take the least reciprocal length $1/\|r_i\|$ by [JR1](DECODER.md). This procedure uses no analytic facet coordinates, optimality conditions or previously computed inverse entries. The archived scores and prices enter only after the two calculations.

### Result and limits

| Direct setting | Sign success | Visibility | Limiting word | Sign versus half gain |
|---|---:|---:|---|---|
| J | 0.60863880210 | 0.11555427287 | 00 | Below |
| C original | 0.66762300186 | 0.00428592067 | 11 | Above |
| C Normal | 0.56800587023 | 0.04293799739 | 11 | Below |
| C Rim | 0.66680153702 | 0.00952837246 | 11 | Unresolved by quadrature |

Both orders passed the prescribed checks on the first run. The [word tables](experiments/direct.txt) give all sixteen effect coefficients per setting and both sign laws at both orders. The printed 13th decimal can change between orders, as for the 00 reciprocal length at Rim. The dimensionless summed squared derivative norms are approximately 784.5830200 for J and 1642.0816094 for all three C settings. This calculation leaves the drive-price test to the separate control analysis. After conjugate reflection the y derivatives reverse sign, the y laws exchange, the other effect coordinates stay fixed and both scores are unchanged.

On direct C original and Rim, just 10 favors the positive label. On Normal **both** single words favor it. This recovers the corrected unrestricted score in [JR8](BASIS.md) and catches a decision rule that retains only one single word. At J, 10 favors the positive label and 01 the negative one, with 11 and 00 tied to numerical precision. The score of the larger-visibility J setting falls below the imposed floor. The floor is about 0.66680153702458454 and the certified Rim score exceeds it by only about $2.1\,10^{-15}$. The strict Rim decision relies on [the outward comparison](experiments/visibility.txt).

Agreement between orders diagnoses transcription, reflection, Fourier signs and affine inversion. The two grids share the sea discretization, statistical law and pulse lists. Their agreement supplies no rigorous truncation bound, independent hardware validation or search over untested planes. The visibility column refers to the primary full-support target. For the von Mises target it gives a sufficient visibility by JR1.
