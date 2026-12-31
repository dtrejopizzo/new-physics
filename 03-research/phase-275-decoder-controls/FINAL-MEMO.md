# CLOSED · A passive counting obstruction and a three-pulse decoder

## Record check

[274-1](../phase-274-packet-interface/FINAL-MEMO.md) reopens for the joint readout. Use [CPH2](../phase-270-continuous-phases/FINAL-MEMO.md) and [ERP1](../phase-269-reference-probe/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## DCR1 · NO-GO · Uniform approximation by passive counting

Encode a reference qutrit and signal qubit as one electron each on disjoint mode sets. Order reference creation before signal creation. Fix either sign of the decoder. Write C=diag(I,X,Z), U=H±i(I−H) with H the uniform rank-one projector on three labels. The desired measurement has rank-two effects

    E_i=C (v_i v_i* ⊗ I) C,    v_i=U*|i⟩.

For any input-independent randomized passive number-preserving one-particle unitary with arbitrarily many finite vacuum ports, terminal occupation counting and unrestricted classical label assignment, worst label total variation over the full six-dimensional input sector is at least 1/1296. Adaptive intermediate detection, populated auxiliaries and other measurements with similar risk remain outside this proof.

**Upper bound on off-block occupation.** Let T_o be the sector-compressed count effects, with randomization included in the record and assignment refined to deterministic labels. For each fixed interferometer write N_f=Σ_{o containing f} T_o for a port occupation compressed to this sector, using conditional effects before averaging interferometers. Then Σ_f N_f=2I. For E=E_i, F=I−E and worst error ε,

    average Σ_f ||F N_f E||_F ≤ 2[√(4ε·2)+√(4·2ε)].

Indeed use the triangle inequality and ||F T_o E||_F≤√(tr(F T_o) tr(E T_o)) by positive factorization. Each record counts twice. For label i the averaged trace on F is ≤4ε and on E at most 2. For all other labels combined these bounds are 4 and 2ε. Apply Cauchy separately including the random seed. Hence the averaged sum of Frobenius commutator norms is at most 16√ε for each label.

**Lower bound independent of port count.** For each port compress its one-body mode vector to components a,b in the two registers. Then N_f=aa*⊗I+I⊗bb*, since cross hopping changes register charges. Write bb*=tI/2+Σ h_j σ_j, so t=||b||² and Σ h_j²=t²/4 by rank one. Expand C N_f C in the Pauli basis, with three traceless-signal coefficients B_j acting on the qutrit. Each has diagonal entries ±h_j of both signs by Pauli conjugation. Its off-diagonals can occur on only one edge, since the distinct products X,Z,XZ occupy distinct Pauli directions. Thus for each j there is an isolated coordinate k with B_j|k⟩=d|k⟩, d=±h_j.

The k row of [B_j,v_i v_i*] is (v_i)_k v_i*(dI−B_j). Since |(v_i)_k|²≥2/9, summing squared norms over the orthonormal v_i gives at least (2/9)||dI−B_j||_F²≥8h_j²/9. Orthogonality of Pauli matrices contributes a factor two, so

    Σ_i ||[N_f,E_i]||_F ≥ √(Σ_i ||[N_f,E_i]||_F²) ≥ 2t/3.

Summing over ports uses Σ_f t=2 by completeness, even with extra vacuum ports. Thus 4/3≤48√ε. This obstruction exceeds PIF3's sufficient decoder allowance. It is a full-sector obstruction. It does not establish the same bound on the restricted phase ensemble.

## DCR2 · CONDITIONAL · Charge-preserving synthesis

Assume switchable repulsive occupation coupling to selected normalized orbitals and programmable one-body reference hopping. Write n(v) for occupation of v. Apply successive generator-area pairs in units of ℏ:

1. Reference label 1 occupation times signal occupation of the negative X eigenmode, area π.
2. Reference label 2 occupation times signal occupation of the negative Z eigenmode, area π.
3. The reference one-body projector I−H for U with minus sign, H for plus sign, area π/2.

Here labels start at zero. The first two exponentials are conditional reflections giving C exactly. The last gives U up to global phase. Read the reference site, ignoring the signal. Each generator conserves both register charges. The first requires access to a delocalized signal orbital or separately implemented basis rotations. A generic site-only capacitor need not offer this control.

For duration D per pulse use angular amplitude 2A sin²(πt/D)/D on [0,D] for area A. Peak ≤2π/D and slew ≤2π²/D², with smooth joining at rest. For arbitrary coherent perturbations an integrated norm error ≤.000019 per pulse costs at most .000057 in total variation by CTL3. Alternatively let the three areas have independent zero-mean additive errors of RMS ≤.003 radians with unchanged generators. For any input the second derivative of the conjugated density in area has trace norm ≤4 on this sector. Taylor integration cancels the linear term in expectation, so even the conservative per-pulse variation bound twice the variance yields total ≤.000054 by independent composition. This concerns averaged probabilities with fresh errors and does not cover persistent bias. Both fit .000059 with otherwise ideal readout. See [check](checks/decoder.py) and [receipt](experiments/decoder.txt).

## OPEN

Can the same risk be reached by a different passive measurement when only the phase ensemble is required? Reference preparation, receiver synthesis and phase imprinting remain independent physical requirements.
