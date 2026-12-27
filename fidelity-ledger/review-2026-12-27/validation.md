# Local verification, 27 December 2026

The source review revises 23 source references, the optional computation guide and the expert core. The comparison starts at `f4052cba674a4655cdb386078a533850f0c2ab8f`. The records in the parent directory describe earlier builds.

## Implementation checks

The numerical examples ran in an existing Python 3.12.7 environment with NumPy 1.26.4 and Matplotlib 3.9.2. All 19 unit tests passed. The reward, accumulation and timing demonstrations produced five plots, three design matrices and three settings files. The seven independent algebra checks reproduced the stored values. They ran on a scratch copy of the checker to preserve the original output.

## Historical evidence

The September evidence checker compares the current file bytes with those used for 12 recorded answers. Repeated uses of the same file count separately.

| Check | Starting commit | Reviewed version |
| --- | ---: | ---: |
| Library digest mismatches | 1 | 1 |
| Core input mismatches | 12 | 12 |
| Reference input mismatches | 7 | 16 |
| Distinct reference files involved | 3 | 6 |
| Other errors | 0 | 0 |
| Total mismatches, excluding the distinct-file subtotal | 20 | 29 |

The checker exits 1 on both versions. Revising the references adds nine mismatches against the earlier inputs. The evaluations, results, original checker, tests and demonstration code remain byte-for-byte unchanged. No fresh answers were generated or graded. The historical judgments apply to their recorded inputs. These counts give no estimate of a change in reasoning quality.

## Links and audited corrections

The local checker found zero errors before and after revision. All 34 recorded corrections still match the text exactly. Its categorical-word filter returned 439 lines before revision and 390 afterward. Those counts are prompts for editorial inspection. A lower count does not establish greater accuracy. The discovery symlink resolves to the repository root.

The optional probe checked 47 URLs. It returned 24 HTTP 200 and 14 HTTP 203 responses. All nine unverified links were already present at the starting commit. Five returned HTTP 403 and four returned HTTP 503. Access failures alone cannot establish a broken citation. The probe does not assess source accuracy.

The [machine-readable check summary](checks.json) includes hashes of all 25 runtime files. The [source review](../source-review-2026-12-27.md) and [allocation review](../allocation-2026-12-27.md) document the separate editorial decisions.
