# Numerical outputs

Read [the question](../README.md) and [design](../DESIGN.md) first. This directory contains outputs of the phase checks. No measured data.

Read with [the programs and commands](../checks/). These are complete deterministic standard outputs, including checks on unprinted rational values. No postselection.

1. [Seven reports](seven.txt) lists all incident slopes, the 21 lower endpoints in units of 0.00001, phase states, the rounded ambiguous preparations and message scores. Rows are ordered by the table with rejection last.
2. [Geometric bounds](geometry.txt) lists the orthogonalization, operator and calibration comparisons.
3. [Six reports](six.txt) gives slopes, kernel, held preparations and the raw signed contrast. Its index of a deleted coordinate starts at zero.

Numbers are dimensionless. The local [verification program](../../../05-meta-and-planning/verify.py) checks identities, protects digests and regenerates these files in isolation.
