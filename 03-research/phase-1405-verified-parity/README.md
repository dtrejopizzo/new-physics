# Verified parity
## Question
Does split storage with imperfect workspace initialization and readout retain a finite gain, and is it needed for a positive certificate?
## Closing criterion
Bound undetected faults and compare both encodings on the same timing grid. Leave unresolved if neither certifies gain.
## Starting point
Reopen 1404-3 and 1403-3 with imperfect readout and sharper transverse disturbance.
## Status
CLOSED

**Outcome** Verified split conversion tolerates arbitrary fresh workspace values, but retuned binary storage already certifies a gain without it.

## Reading order
[Design](DESIGN.md), [coverage](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [output](experiments/).
