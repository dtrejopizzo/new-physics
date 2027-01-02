# Relative coherence replaces absolute phase alignment
## Record check
[Screen](bibliography/), [moving bath](../phase-2732-moving-bath/LAW.md), [orbit](../phase-2731-labelled-drift/LAW.md). Reopen 2732-3 and 2732-6 with distinct simultaneous labels. No common-phase log or inter-pair storage.

## RR2733A · CONDITIONAL · Access
Use MB2732's delayed incident square and moving multiplier F. In each round permit a target or trusted standard independently chosen for each arm, sharing the same F but conditionally independent accepted preparations. N includes all inputs. Past-dependent F and the latent channel are chosen independently of the current private choices. A transverse mean in arm j is multiplied by a_j exp(iφ_j) with 0≤a_j≤1 from dephasing and equal detector efficiencies within that arm. Measurement fluctuations are independent conditional on latent variables and labels. Put

    h = E[a₁a₂ exp(i(φ₁−φ₂)) | past,F].

Assume h is real and ≥γ>0 in known relative axes. Each phase may then suffer a label-dependent offset of magnitude ≤δ. The absolute rotations can be uniform or correlated with blocking. In particular identical rotations with the previous gain floors give γ≥(0.999·0.994)². Reference states must be prepared in known relative coordinates. Sharing a classical multiplier does not assert independence for simultaneous excitations of a single correlated many-body sea.

## RR2733B · PROVED · Local counts
On each captured pair of modes independently choose X or Y with equal probability, count both rotated occupations, and let d be their signed difference. Return Z=2d for X and Z=2id for Y. Its expectation given the channel is the complex transverse mean. Thus Z₁ conjugate(Z₂) estimates the product of those means, has modulus ≤4 and removes an arbitrary common rotation. Only two local passive rotations and four counts are needed. No two-input interference is assumed.

## RR2733C · PROVED · Stable reference
Write f_F for the complex planar response before gain in MB2732D. Use the pure standard s=(1,0) in arm two. The compression bounds hold over the unit disk: the normalized added covariance differs from lρ in trace norm ≤26e and the transverse background norm is ≤12e by SC2724C, where e=10⁻⁷ and 0.4≤l≤0.7. Thus |f_F(s)−l|≤38e. By MB2732D the derivative of f_F on the square differs from lI by at most 0.001. The derivative of f_F(x) conjugate(f_F(s)) differs from l²I in operator norm by at most 0.001+38e since |f_F(s)|≤1 (single-sector Pauli norm). The symmetric part is therefore ≥0.158 I. This estimate is uniform before averaging over the moving bath.

## RR2733D · PROVED · Feedback
In arm one flip a private fair coin between target θ and current standard x_k, starting at zero. Multiply the product mark by +2 or −2 respectively and call the planar result Y_k. Its squared norm is at most 64. Conditional averaging cancels the common additive response. Rotation errors change the difference of products by at most 4δ since each product of means has magnitude ≤1 and each relative offset is at most 2δ. With κ=0.158γ, C and the mean value integral imply

    (x_k−θ)·E[Y_k | past] ≤ −κ||x_k−θ||² + 4δ||x_k−θ||.

Project x_k+2Y_k/[κ(k+2)] onto the square. As in MB2732E, starting at k=1 the squared risk before update obeys

    R_{k+1} ≤ (1−2/(k+2))R_k + 32δ²/[κ²(k+2)] + 256/[κ²(k+2)²].

Hence R_k≤16δ²/κ²+256/[κ²(k+1)] by induction. Use floor(N/2) updates. This is a rate guarantee, not a competitive finite-shot constant.

## RR2733E · PROVED · Relative lower bound
Use the white member and the LD2731C reflected targets, distance 2t, 0<t≤0.04. Their captured states are rotations by ±β of a common state, β≤13t. For γ≤1/4 take ideal gains, φ₂ uniform and φ₁=φ₂+u, with independent u of density (1+2γ cos u)/(2π). The common uniform phase absorbs any rotation shared by both inputs. For two targets the averaged state is therefore identical under reflection, as it is for two standards. With exactly one target the only change is a shift of u by ±β, with orientation reversed if the target is second. This follows by translating the uniform φ₂ when the second input is rotated.

Even a joint receiver can be simulated given independent latent draws from the shifted density: negate a draw for the reverse orientation using evenness of the baseline, and use fresh baseline randomness for unmixed pairs. Label choices may be adaptive. The LD2731D chi-square bound then gives worst squared risk ≥t²/4 at t=min(0.04,1/(200γ√N)).

For exact aliasing at t=min(0.04,δ/(400γ)), transport the relative phase to the oppositely shifted density in mixed rounds as in LD2731E. Apply the displacement to the target arm only, reversing the sign convention for arm two. The change of the uniform common coordinate by a function of u preserves its conditional uniform law. The displacement is ≤8πγβ≤δ and both worlds now yield identical states for every label pair. At γ=0 uniform independent phases already suffice. For γ>1/4 use the ordinary no-drift testing lower bound PC2729E and directly cancel target angles with t=min(0.04,δ/13). These submodels use no access to outcomes in selecting the current phase.

## RR2733F · PROVED · Separation
The minimax squared risk is Θ(min{1,(1/N+δ²)/γ²}) for positive relative floor. In particular, on the very channel of MB2732C, with δ=0, the two rotations coincide and γ=1. Same-label rounds there have worst risk at least 0.04² even with joint quantum readout. Mixed labels recover the square at order 1/N using local counts. The difference is in permitted preparations. The result does not establish an advantage over separate readout with those same preparations or infer a universal uncertainty law.

## RR2733G · NUMERICAL · Control
[Checks](checks/) verify constants and the product identity on rational examples. B–F DERIVED. Priority open.
