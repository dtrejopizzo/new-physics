# A charge-preserving eraser from an aperture bank
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2551](../phase-2551-coherent-decoder/LAW.md), [2549](../phase-2549-coherent-eraser/LAW.md), [2545](../phase-2545-interacting-echo/LAW.md). This replaces the paired interaction, not the required nonlinear control. Summary corrections for phases 2549–2551 are recorded in their final memos.

## NR2552A · CONDITIONAL · Access
Use CD2551's two groups and a fresh independent bank per group of nine orthogonal real even aperture modes plus six independent tail modes from IE2545A. Their joint restriction is tracial. Extract the bank pair before the local settings. Allow mode-selective hopping, density phases, fixed-charge path meters and ideal meter and bank readout. Keep CD2551's other tolerances. Number conservation means invariance under common U(1) rotations of the CAR, including preparation and readout reservoirs in charge accounting. It does not require a finite total sea occupation.

## NR2552B · PROVED · Sharp selection probability
Measure the eight adjacent occupation XORs using one PC2532 parity meter per edge. Each syndrome fixes a binary string up to complementation by recursion from its first bit. Choose the first odd edge, or declare a missed group if none. The selected modes a,d have exactly one electron, with conditional state I/2 on that sector since the two complementary strings have equal weights. Discard the other modes. The six tail occupations remain independent. The success probability is 255/256. For m≥2 modes the same construction attains 1−2^(1−m).

This is optimal for any preparation confined to the bank that preserves bank charge in every outcome and must deliver exactly one electron in two selected bank modes. The empty and completely filled sectors cannot do so, and together have weight 2^(1−m). A meter may supply information but cannot exchange charge with the bank in this bound. No optimality against external injection is claimed.

## NR2552C · PROVED · Replacement gate
On the selected sector B=a* d+d* a is a self-adjoint involution and anticommutes with Z=1−2n_a. Put X₆=Σ_{j=1}^6 2^(−j)n_j on the tail. Use the two controlled Z kicks of CE2549 around
    exp(−i(πr/2+X₆/6)B),
with spectator marked occupation r. All generators are bounded and commute with number. In bonding and antibonding modes B=n₊−n₋. Two passive basis changes and fourteen commuting density phases therefore implement the middle gate, with opposite signed angles on the two modes. The outer kicks cost two more density phases. Read B by a balanced splitter and number counting. Correct by iβ on the occupied spectator branch for the measured eigenvalue β. Map any invalid bank count to a fixed correction without discarding the trial.

For path j and spectator bit r, after correction the conditional phase is (−1)^(jr) exp(−iβ(−1)^j X₆/6). This follows by conjugating B through the kicks and using (iβ)^r exp(−iβπr/2)=1. Thus the phase transfer of SB2550B holds also on an arbitrary input with a reference system. Its visibility multiplier is
    g₆=Σ_{k=0}^{63} cos(k/192)/64 > .98
by cos t≥1−t²/2. No limiting argument or anomalous pairing is needed. The erased output is still prepared by interactions.

## NR2552D · NUMERICAL · Complete resource and error ledger
Run both banks even on unused attempts. Eight extra electrons and sixteen density phases per group suffice for bank checks in two disjoint layers (left endpoints then right). The existing and added checks therefore cost at most 58 meter electrons and 244 density phases per bundle. Across 100000 bundles this costs up to 5.8 million meter electrons, 24.4 million check phases and 3 million aperture mode uses including tail modes. At most 22000 retained events consume 22000 spectator electrons, 352000 additional density phases and 22000 bank readouts. This excludes the signal and standard particles already in the bundle definition. No extra pair reservoir enters. Assume ideal passive rotations for the added operations and independently symmetric unobserved angle errors ≤.0012 radians on each density phase.

With q=.98 min(Qs,Qν)·255/256 and e=.004⁴+122·.0012²/4 the preselection charge is e by the CD2551C trace-distance argument. The extra sixteen postselection gates cost at most 16·.0012²/4 in trace distance with no division by herald probability. Use projected score allowance
    b=.005+4e/(q−e)+4·16·.0012²/4.
Use g₆≥.98 in the previous visibility floor. The [certificate](experiments/control.txt) gives combined alternative failure ≤.022084 for both angles within .11 radians and both Bell rejections. Familywise false rejection remains ≤.007214. Faults can affect heralding but settings are chosen only afterwards. This is conditional model power, not a demonstrated device.

## NR2552E · NO-GO · Unfiltered substitution
Simply replacing the Majorana generator by hopping on two unrestricted tracial modes fails. On the empty and full sectors B=0, both kicks cancel and no entangling phase is produced. For an initially balanced product and the CE2549 correction convention, those sectors retain a product output even with a fixed correction for invalid B. Their total weight is one half. They cannot reproduce the ideal entangled pure graph output at zero tail. This does not forbid other controls or larger banks.

## NR2552F · NUMERICAL · Replay
[Control](checks/control.py) enumerates the complementary strings for banks of seven through ten modes, checks a rational visibility floor and recomputes concentration bounds. Priority, mode synthesis, latency and energy costs remain open.
