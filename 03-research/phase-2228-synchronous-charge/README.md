# Synchronous charge integration
## Question
Can overlapping analog current responses replace the subcell selector while preserving the global risk separation?
## Closing criterion
Give a causal bounded-gain implementation and a strict risk comparison including electronics noise, or leave the hardware claim open. No individual sign reports.
## Starting point
[Integrated bins](../phase-2227-integrated-charge/LAW.md). Replace the 50 ps selector by continuous current weighting.
## Status
CLOSED

**Outcome** Smooth harmonic integration removes subslot handoff under a linear current model and retains the global separation at bounded pole mismatch.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).
## Reading order
[Design](DESIGN.md), [screen](bibliography/), [checks](checks/), [results](experiments/).
