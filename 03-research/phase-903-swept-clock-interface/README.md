# Swept coherent input and pointer interface

## Question

Can a local path interface route both the unknown rail and the pointer without cat states while preserving the finite noisy score?

## Closing criterion

Give an energy-preserving implementation with explicit latency, noise and guard accounting or isolate a failure.

## Starting point

902 requires fresh cat states, coherent sink disposal and arrival routing.

## Status

CLOSED

**Outcome** Coherent path sweeps replace cat meters and route the input at an explicit latency cost.

## Reading order

[Design](DESIGN.md), [sources](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [experiments](experiments/).
