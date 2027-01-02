# Local equalization
## Question
Can local transport and local pointer gates retain the grouped guarantee under unknown site-dependent downstream losses?
## Closing criterion
Derive an end-to-end finite design or a failed error budget. Distinguish losses before and after routing, and count internal hardware and latency.
## Starting point
[2412](../phase-2412-grouped-capture/LAW.md) routes 1 and 6 reopened by local dissipative transport and separate counters.
## Status
CLOSED

**Outcome** Independent local permutations preserve five-bit recovery through unequal downstream losses while the same upstream blind band can erase phase information.

Read [design](DESIGN.md), [proof](LAW.md), [conclusion](FINAL-MEMO.md).
## Reading order
[Design](DESIGN.md), [screen](bibliography/), [law](LAW.md), [checks](checks/), [results](experiments/).
