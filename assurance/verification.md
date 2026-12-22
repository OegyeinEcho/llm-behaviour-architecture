# Verification instructions

From the root of the revision under review, run the checker and record the commit SHA alongside its output.

```sh
python3 tools/check_portfolio.py
```

This standard-library script checks CSV field widths and headers, unique IDs, summary outcome agreement, allowed historical labels and existence of simple relative Markdown/HTML link targets inside the repository. It does not check external websites, fragment anchors, arbitrary Markdown syntax, visual rendering, hidden data, actual model runs, statistical validity or original private evidence.

## Reproducing the historical audit comparison

Compare the merged portfolio to the frozen research baseline `50fc480559da75575973f31263381236d38907e8` and main baseline `d5609a42e4428bfd7f38280be110ca38f51b41c6`. Inspect the diff and original blob hashes, not just commit counts. The commands below pin the [PR #1 merge](https://github.com/OegyeinEcho/llm-behaviour-architecture/pull/1) so later changes cannot alter the comparison.

```sh
git diff --name-status 50fc480559da75575973f31263381236d38907e8 bc6d9a0b37f546183e64ad5f261e7b522240c42a
git diff 50fc480559da75575973f31263381236d38907e8 bc6d9a0b37f546183e64ad5f261e7b522240c42a -- COPYRIGHT.md CITATION.cff data/test-matrix.csv research/
```

The second command should print nothing. Check the original detailed matrix text after the short new interpretation notice. Review new text for private identifiers, manuscript material and SOC dialogue; a heuristic scan is not proof of absence.

## Negative controls

On a disposable copy, change the CSV status for one case without changing the Markdown summary; the checker must exit non-zero and identify the mismatch. On a second copy introduce a broken relative link; checker must exit non-zero. On a third copy duplicate a CSV ID; checker must exit non-zero. Do not alter original records to test these controls.

Document checks are a narrow deterministic execution, not an evaluation of assistant behaviour. For that use [the framework](framework.md) and [synthetic exercises](synthetic-exercises.md). A clean structural check does not imply all audit findings are resolved.

## Executed check on audit candidate (21 December 2026)

A local scratch copy was reconstructed from the retrieved repository file contents plus the proposed branch edits. It was not a live model run or a Git clone. Python 3.12 executed the checker: 18 CSV rows, 18 Markdown summary rows, 60 local link targets, 14 recorded Pass and 4 Partial labels, exit 0. Disposable negative controls returned exit 1 for a mismatched LBA-001 status, a nonexistent README link and a duplicate CSV ID. An additional negative control with both matrices empty also returned exit 1. No historical files were changed in these controls.

The final branch readback and diff are separately verified using GitHub; this record describes the local deterministic check.
