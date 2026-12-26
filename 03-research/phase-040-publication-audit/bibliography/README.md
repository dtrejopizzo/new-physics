# Publication audit bibliography

Read the search record below before the earlier [phase 003 comparison](../../phase-003-fermionic-readout/bibliography/PRIORITY.md). Evidence comes from local metadata and primary sources.

## 2026-12-25 · Route 040-1

Google Storage read-only. The initial authentication error cleared after renewal. The object gs://arxiv-kb-tex/metadata/kaggle/arxiv-metadata-oai-snapshot-2026-12-12.zip generation 1797518771751229 matches the local ZIP in size 1921797527 and CRC32C YGtgYg==. Streaming the local ZIP member reproduces the SHA-256 of the scanned JSON below. Metadata only, no redistribution. Retrieve from the authorized bucket subject to its access terms and arXiv metadata terms. Individual TeX licenses vary. No source was executed.

All 3,294,281 rows parsed. Maximum update date 2026-12-11. Unique hits 812 across overlapping filters F 714, G 112, E 38 and T 35. All three controls recovered. Title triage included sufficiency, reversibility, trace distance, free fermions, Slater states, subsystem and hypothesis tests. One initial display filter hid Z22. The complete hit list includes it. Reproduce with Python 3 on the unzipped file at the path below in a scratch directory.

```python
import json,hashlib,re,pathlib,collections
h=hashlib.sha256()
c=collections.Counter()
latest=''
out=open('hits','w')
for i,line in enumerate(open(pathlib.Path.home()/'arxiv-kb/data/kaggle/arxiv-metadata-oai-snapshot.json','rb'),1):
 h.update(line)
 x=json.loads(line)
 latest=max(latest,x['update_date'])
 s=' '.join((x['title']+' '+x['abstract']).lower().split())
 if not any(k in s for k in ['fermion','quasi-free','quasifree','slater determinant','determinantal point','electron','sufficien','gaussian state','hypothesis test']):continue
 a=any(k in s for k in ['fermion','quasi-free','quasifree','slater determinant','determinantal point'])
 b=any(k in s for k in ['trace distance','trace norm','distinguishab','discriminat','hypothesis test','statistical sufficien','sufficient subalgebra','helstrom','total variation','trace-distance'])
 tags=[]
 if a and b: tags.append('F')
 if a and any(k in s for k in ['truncat','compress','mode select']) and any(k in s for k in ['covariance','correlation matrix','gaussian state','quasifree','quasi-free']):tags.append('T')
 if 'electron' in s and any(k in s for k in ['electron quantum optics','single-electron wave','single electron wave','electronic coherence','electron coherence','leviton']) and any(k in s for k in ['tomograph','discriminat','distinguish','time-energy','energy-time','detection']):tags.append('E')
 if b and any(k in s for k in ['gaussian state','sufficient subalgebra','quantum sufficiency','quantum statistical experiment','reversibility of quantum','preservation of distinguishability']):tags.append('G')
 if tags:
  c.update(tags)
  print(''.join(tags),x['id']+x['versions'][-1]['version'],' '.join(x['title'].split()),file=out)
print(i,latest,c,h.hexdigest())
```

JSON SHA-256 b5086d3697578b80599fd6309f3e6f863aa71be44a3748a6c16a6f16f01aed8f. Screened 1,523 JSONL shard indexes across the ten months listed below. Read only selected .tex members under each ID in corresponding tex/YYYY/arXiv_src_YYYY_NNN.tex.tar.xz objects where YYYY denotes YYMM. The remote index ends at 2611. Versions below are metadata versions. Shard content is identified by hash, with no assumed version equality. Columns give ID, shard stem, compressed SHA-256 and concatenated TeX bytes including separators.

```
2202.11448 arXiv_src_2202_072 dcfbd73331f6301482ed73afc343393964b0f20484c145dd8705312384d0cde1 156387
2210.11865 arXiv_src_2210_090 c6ecf698d57bde1ce156de2f4c24b98bf83a368569023a0ec52c90676163039e 110331
2409.17953 arXiv_src_2409_151 fa2ef35518c9b3b16e0c954e9aa03d322d950d699fafcd8a2a4fb29bdf7c2a09 229062
0810.4045 arXiv_src_0810_004 871a5e356e4c73b3ab5ed658fec4b7bb98fbb7699413f11e76126499e82403e9 33734
2508.09417 arXiv_src_2508_067 190438d7d77a5241e96e93e690a1bed50a04231803e6032603101be69ffaf21c 60749
2604.23292 arXiv_src_2604_169 4373c5ca8664dc3989a144f1a88ab737fcf6ded0dffc6841d6451a236527c2b2 96231
2605.31379 arXiv_src_2605_228 f22018f8307c380f2ef79bd53738118e04ceb5f97af3c1f056c264e0e3b745c9 137300
2609.39113 arXiv_src_2609_230 88e74b0fd854b9b0ba62b76227674c4297c4f3bd215f43b4ab6ef523d8eb3537 268236
2609.23189 arXiv_src_2609_133 61bbb3e691ff0eb8cb0d677d4b77b86e4e7be780bd336e5b8e89fccba9986c40 172148
2610.01860 arXiv_src_2610_011 35dcb35631b2890480a0632b0273a60305a650714984089159214a0ba76fb727 114157
2002.10197 arXiv_src_2002_033 92f3cd8e3af7b71730817f33da0e83c8b6b8686a6e37f1ad598cb39cedbd864d 42350
```

## Comparison

- [Z22 v2](https://arxiv.org/abs/2202.11448v2) section 3.6 collects nonzero eigenvectors from both inputs. [Z23 v3](https://arxiv.org/abs/2210.11865v3) maximal difference and mixed strategy sections choose modes and bound distances after truncation. Neither passage gives necessity for equality on the difference support. [B25 v3](https://arxiv.org/abs/2409.17953v3) Theorem 1 mixed bound supplies the upper estimate in [PA1](../RECOVERY.md). See the [source catalog](../../../00-references/fermionic-readout/) for authors and journals.
- Anna Jenčová, [Quantum hypothesis testing and sufficient subalgebras](https://arxiv.org/abs/0810.4045v2), introduction, all priors in 2-sufficiency. Koichi Yamagata, [Quantum Sufficiency for Self-Adjoint Statistical Models via Likelihood-Type Operators on Real *-Subalgebras and Real Jordan Algebras](https://arxiv.org/abs/2604.23292v4), 2026 preprint, Framework and main results, theorem labelled thm:pos_to_CE. Its starting assumption is a sufficient positive map. The missing step for this problem is inferring recoverability from an equal-prior test alone.
- Other source sections screened for scope were 2002.10197v2 Optimal discrimination under locality restrictions, 2508.09417v2 Average subsystem distance, 2605.31379v2 asymptotic exponents, 2609.39113v1 Gaussian membership testing, 2609.23189v3 Fisher budget for tomography and 2610.01860v1 spatial recovery. These are leads, not full priority exclusions. Public queries included fermionic Gaussian trace distance truncation discrimination, Nature electron tomography and fermionic Gaussian recoverability single prior. No comprehensive journal or citation update yet.

OPEN. No equivalence located in the inspected passages. Keywords can miss alternative terminology and theorem-only matches. Neither all 812 papers nor the entire TeX archive were read. Next inspect citations and alternate descriptions of binary experiment deficiency, including post-snapshot records. Preserve the earlier [priority review](../../phase-003-fermionic-readout/bibliography/PRIORITY.md).

## 2026-12-25 · Route 040-4 · Forward and backward update

[OpenAlex combined query](https://api.openalex.org/works?filter=cites:W4385949683%7CW4226418191%7CW4411182553%7CW4415154413&per_page=200&select=title,doi) returned 101 of 101 records citing Z23, Z22, B25 or D26b. Against the [12 December screen](../../phase-003-fermionic-readout/bibliography/CITING.md), six records lacked both a matching title and a matching nonempty DOI by lowercase substring search. These are differences between index screens, not necessarily six later papers.

- Tao Lin, [Local discrimination of massive Dirac vacua with different twists](https://doi.org/10.5281/zenodo.25418107), preprint v1, 19 December 2026. Zenodo source P-206_Source.zip matched record MD5 d536c4a1880e9972f0c2b6507aed0c7c. Read P-206.tex as text. Theorem lines 28–41 and Optimal scale and physical cases lines 71–95. For a cylinder at large circumference the leading covariance difference has a controlled trace-norm remainder. A single occupation reaches the asymptotic order of many-body discrimination. The exact coefficient there concerns a one-body trace norm. This is a close independent use of [B25](../../../00-references/fermionic-readout/) Theorem 1 (9), cited at lines 72 and 115, with finite compressions. Do not claim that lifting this bound to local CAR or using occupation witnesses is original. Neither the order estimate nor the leading term provides an exact two-mode equality criterion or the strict replacement test for every nonreducing support.
- Ron Rubin, [What joint measurements buy in testing and estimating invariants of fermionic Gaussian states](https://arxiv.org/abs/2612.19191v2), 2026 preprint v2, abstract. Joint means across copies in testing the maximally mixed null against a Gibbs family. Random mode rotation and counting are prior techniques. [Optimal Trace Distance Estimation](https://arxiv.org/abs/2611.32530), abstract, concerns unknown states and sample complexity. Neither abstract states the retention test.
- Title triage only for [entropy inequalities](https://doi.org/10.5281/zenodo.23727090), [doped matchgates](https://arxiv.org/abs/2612.28837) and [testing convex hulls](https://doi.org/10.5281/zenodo.25482713). No full-text exclusion inferred.

Nature domain searches used fermionic Gaussian trace distance discrimination covariance and electron quantum optics single electron time energy tomography coherence detection phase space. Direct article retrieval failed with HTTP 503. Europe PMC core abstracts retrieved by DOI. H. Bartolomei et al., [Time-resolved sensing of electromagnetic fields with single-electron interferometry](https://doi.org/10.1038/s41565-025-01888-2), 2025, abstract final sentences, uses electronic interference to sense a microwave field. J. D. Fletcher et al., [Continuous-variable tomography of solitary electrons](https://doi.org/10.1038/s41467-019-13222-1), 2019, abstract and [earlier source record](../../../00-references/electron-coherence/), reconstructs an electronic Wigner function via a barrier scan. Neither abstract addresses this known-pair fixed-aperture comparison. The [prior Nature review](../../phase-004-global-modes/bibliography/NATURE-REVIEW.md) covers related mode optimization.

Provisional assessment remains confined to the M1 equivalence with its constructive alternative and M4 application. The quantitative recovery consequence is DERIVED. Citation indexing can lag and the latest preprints may change. No external referee has assessed priority.
