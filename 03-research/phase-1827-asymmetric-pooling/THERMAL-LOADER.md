# Positive-band injection into a finite-response receiver

## Record check

[Design](DESIGN.md), routes 234–236, [926](../phase-926-slew-aperture-loader/FINAL-MEMO.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [HF–HI](SWITCHED-COUNTS.md), [HZ](MIXED-STORAGE.md), [screen](bibliography/). Reopen HZ by replacing vacuum collection with explicit continuum rows. Band and response constants chosen after analysis. Priority OPEN.

## AP1827IB · CONDITIONAL · Continuum comparison

Use eight independent chiral lines with one-particle space L²(R) each, time in units of capture duration T, angular frequency in 1/T above the Fermi edge. Each trial has fresh fields. Take

    g(t)=sqrt(8/3) sin²(πt) on [0,1], zero elsewhere,
    h(t)=exp(−512it)g(t),   f=P_[256,768] h / ||P_[256,768] h||,

with positive frequency waves exp(−iωt). Inject the two 1819 logical copies on the eight f modes. Assume a graded product with a fixed gauge-invariant quasifree complement, e.g. compress the Fermi multiplier to the complement before preparing the signal. This replaces packet occupations and removes their thermal correlations. It requires source preparation, not mere addition to an intact thermal state. No compact support is imposed on f. Only the collection rows are time limited.

Both sides collect at most five orthonormal aperture rows followed by uniform empty-port transmission η₀=.8. For independent collection each row plane is local to its source as in HF. Uniform attenuation commutes with a passive change of basis by rotating vacuum inputs. Move it before collection, including on the complement. For k rows from one source the projections onto its signal span occupy at most k dimensions. Retaining those attenuated signal dimensions, adjoining the fixed attenuated complement and passively mixing simulates the entire output by a parameter-independent channel (only finitely many complement projections enter). This works conditionally on earlier records. Thus HH's independent lower bound 10125/2546 survives arbitrary temporal shaping, even with occupied extra modes. It depends on the common mandatory loss.

For HF use the five orthogonal rail combinations times h. The normalized g and its first derivative vanish at the endpoints, so its weak second derivative has squared norm (2π)^4/3. Plancherel gives

    δ=1−|<f,h>|² ≤ (2π)^4/(3·256^4).

Each output annihilator splits into a signal component of amplitude sqrt(η₀(1−δ)) and an orthogonal environment component of norm sqrt(1−η₀(1−δ)). Only squared weight η₀δ comes from the occupied complement. To bound resulting faults, the normalized environment modes alone would cost a division by 1−η₀(1−δ). Instead first mix the orthogonal residual rows with vacuum to form these normalized modes. Their expected total occupation is at most 5η₀δ/[1−η₀(1−δ)]. Gauge invariance separates vacuum and nonvacuum blocks. Thus the safe mixture fault bound is this latter quotient, even if occupations are correlated. Conditional on vacuum the channel is precisely HZ with η=η₀(1−δ). The mixture is used only in the proof.

For fault probability p the report norm bound 4 gives mean shift ≤8p and second moment increase ≤16p. HZ's preprojection mean bias is ≤b=.00183+8·.0001+6·.00015 by its C and pulse fault bounds. Therefore the scaled risk is at most

    3.93+16p+16(1+b)p+50000(16bp+64p²).

This requires no symmetry of the thermal corruption. See the [exact check](checks/thermal_loader.py) and [output](experiments/thermal_loader.txt).

## AP1827IC · CONDITIONAL · Causal capture control

Assume a fixed resonant level at 512ℏ/T on each retained line and ideal frequency-flat rail mixing before loading. In its rotating frame use the passive scalar port of 926 with H(t)=1−η₀∫_t^1 g² and coupling b(t)=sqrt(η₀)g(t)/sqrt(H(t)). The terminal propagator is sqrt(H) by differentiation. Thus the input kernel is sqrt(η₀)g, with the remaining amplitude from the initially empty level. For pole time .01 command u=b+.01b'. Both b and b' vanish at both ends. Since H≥.2, the bounds 2,6,33 on g and its first two derivatives give

    |b'| ≤ 6·9/4 + 2³·12/2,
    |b''| ≤ 33·9/4 + 3·4·6·12/2 + 3·32·56/4

by differentiating H'=η₀g². Hence |u|<6 and weak |u'|<82 in units T^(−1/2) and T^(−3/2). These are envelope budgets. Include T before HZ's wait and switch, e.g. T=Δ gives total 2.001Δ before final readout. HZ still requires its quoted storage speeds and coherence after loading.

OPEN. Independent source resets, a prepared band mode, wide-band Markov ports, resonant levels and ideal rail mixers remain assumptions. Neither a finite train on a common sea nor a measured hardware bandwidth or a macroscopic gain follows. Test the fresh-field assumption by bounding the joint law for repeated windows sharing a sea.
