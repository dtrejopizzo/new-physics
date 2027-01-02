# What a silent guard costs without prescribing a waveform
## Record check
[Screen](bibliography/), [clock](../phase-2827-held-shutter/LAW.md), [folding](../phase-2795-folded-delay/LAW.md), [static construction](../phase-2812-tail-design/LAW.md), [terminal rows](../phase-2810-selective-storage/LAW.md). Reopen 2827-7. Unlike FD2795 use the actual interior response as target and confront complementary Fourier grids. Slack, grid grouping and integer cutoff selected after inspection. The cubic sine bound was replaced by the seventh-order lower bound. Priority open.

## HI2828A · CONDITIONAL · Experiment
Use the same affine source, θ≤.01, 65-unit clock, blank finite passive bank, one field, no direct feedthrough, terminal contraction and combined retained guard Hilbert–Schmidt bound g=6.5·10⁻⁶. Count the full effective input-to-output transfer including any loss. Allow static biases already settled at clock start without an initial bank excitation. For the dimension bound assume constant coupling and Hamiltonian throughout, with arbitrary spectrum and terminal processing. Choices may vary adaptively between independent trials. No waveform is specified. Distinguish TD2812's net .8 design efficiency from mandatory .8 transmission applied to an already synthesized response.

## HI2828B · PROVED · Exact silence
More generally allow held commands on a common clock with spacing above one, with delivered coupling and generator real analytic inside each hold (including finite first-order filters and arbitrary initial transients). The retained response is analytic there: the finite backward propagator solves a linear ODE with analytic coefficients, locally given by the convergent iterated integral series on a complex disk with bounded coefficients (order j bounded by (Mr)^j/j!). Multiply by the analytic port. Every hold intersecting the open aperture on positive length extends into a guard on positive length. An exactly silent retained response vanishes there by continuity, hence on that hold by analytic continuation. Thus no information survives exact silence even with unbounded raw exposure. This gives no quantitative continuation for arbitrary switched banks.

## HI2828C · PROVED · Simultaneous spectral approximation
For a static n-slot bank let f be its actual retained vector impulse response on [0,1], squared L² norm M. By FD2795C fold the translated, time-reversed full kernel on [0,33] modulo 32. Every scalar row lies in one span of dimension ≤n since it factors through the components of exp(−rD)B for constant generator D and port B. Its distance from the corresponding circular translate of the reversed f extended by zero has combined squared error ≤2g² by the twofold overlap. Average over shifts in [0,32]. In the normalized Fourier basis the mean squared projection loss is the sum of vector coefficient energies times one minus the diagonal of the span projection. Those diagonals lie in [0,1] and sum to at most n. Thus some common n frequencies leave total squared tail ≤2g², by retaining the largest energies.

Group integer indices modulo 32. On the unit support each residue j is an orthonormal basis of frequencies Z+j/32, up to reversal and phases. Its coefficients are √32 times the corresponding normalized circle coefficients. Write p_j for the retained vector polynomial on that grid and e_j=||f−p_j||² (using reversed coordinates). Then Σ e_j≤64g² and ||p_j||²=M−e_j.

## HI2828D · PROVED · Two-grid separation
Pair each j<16 with j+16. The difference of the two polynomials has k terms on a half-integer grid after common demodulation. For 2≤k≤9 choose the largest vector coefficient. For each other frequency β at distance d from that chosen frequency, apply the normalized difference operator

    u(t) ↦ [u(t+h)−exp(2πiβh)u(t)]/2,   h=min(.94/(k−1),1/(2d)).

At each step shrink the domain on the right by h. The L² norm cannot increase by the triangle inequality. Only the chosen term survives on length at least .06. Its amplitude acquires a factor sin(πdh) for each step. Ordered distances are at least ceil(j/2)/2 for j=1,…,k−1. Thus squared difference norm is at least G_k times the sum of squared coefficient norms, with

    G_k=(.06/k) Π_j sin²(π·.94·ceil(j/2)/(2(k−1))).

The displayed angles are at most .47π. Use G₁=1. The [replay](checks/control.py) uses π>3.14159 and the alternating sine polynomial through degree seven at the smaller argument. For G the computed lower bound at 9, each k=1,…,9 gives G_k≥(10−k)G.

## HI2828E · NUMERICAL · Slot floor
For pair error E=e_j+e_{j+16}, the squared difference is ≤2E, while the coefficient sum is 2M−E. Hence E≥(10−k)GM/(1+5G) for k≤9, also true when k=0 since E=2M. For larger k use zero. Summing the deficits gives at least 160−n. For n≤151 the [certificate](experiments/control.txt) gives M≤64g²(1+5G)/(9G)<.14945.

By HS2827E the endpoint covariance trace distance in trace norm is at most .113M+2g+g², using unit operator norms for both exterior blocks and an interior transfer operator norm at most one (for the cross term use the Hilbert–Schmidt norm √M≤1). No extra attenuation factor is needed. CA2788C–E bound state trace distance by this number and give risk above .002071 with 100000 trials. Therefore at least 152 static slots are necessary for .002028031. The bound holds for any fixed finite output count and is not a sufficiency test.

## HI2828F · NUMERICAL · Large hidden exposure exists
Under the TD2812 net efficiency convention the [23601-slot construction](../phase-2812-tail-design/experiments/control.txt) is a constant solution of the shared-clock actuator equations with equal initial and command values. The free drift is static, the port can be rotated to one fixed axis. In PS2810B the omitted weights total at most a·36/(π²·11800) by summing the two inverse-square tails, a=147/16. Thus the raw guard action exceeds 780. The regenerated two-row error bound is below 6.431·10⁻⁶, including both guards, and paid risk below .002026550. The nonzero tolerance matters by B. The largest static angular detuning exceeds 2040 in aperture units, above 6 THz in cycles per second at T<48 ps. This is not a realistic hardware certificate.

## HI2828G · CONDITIONAL · Loss audit
PS2810C includes √.8 in the synthesized terminal rows. An additional .8 transmission on those same rows would reduce the nominal net efficiency to .64. A physically separate .8 transmission with the original effective response requires proving the unattenuated terminal map contractive after division by √.8 or finding another design. The existing row norm bound below one does not certify this. The 152 lower bound still applies. OPEN — determine whether the specified static bank and port admit the same effective two-row kernels with independent .8 loss, allowing arbitrary alternative terminal mixing.
