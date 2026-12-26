# Experiments

Read after the [design](../DESIGN.md). Model tuning only. No experimental data.

After fixing weight 8, evaluated the conditional numerator for t=i/1000 with i from 20 through 149 and a=j/1000 with j from 1 through i−1 in binary64. Used the expression in the [proof](../FINAL-MEMO.md) with the constant scalar contributions omitted. Largest grid value 2.3507050699922543 at (86,42). This exploratory grid includes settings where fixed decisions might not optimize the score. No global optimality inferred. Frozen choice tested using the [exact script](../checks/) with Python 3.9.6, no dependencies or seed. Only printing converts fractions to float. Center columns give weighted, primary and secondary success. Last row uses a conservative rational comparator.

```
weights 0.32936215639111527 0.17248244653568895 0.4981553970731957
center 0.6374632261106808 0.651595426438871 0.5244056234851591
lower, upper, gap 0.6374535451806307 0.6373418333333334 0.00011171184729730923
```
