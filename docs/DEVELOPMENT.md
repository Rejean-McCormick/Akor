# Development and local usage

## Source tree

- `src/akor/preflight.py`: non-mutating adapter/compiler, derived from the previously reviewed `pont_missions.py`.
- `src/akor/education_review.py`: teacher review of a compiled education plan, with its role, curriculum and privacy findings.
- `run_akor.py`: convenient CLI without an editable installation.
- `tests/`: local safety tests and optional six-repository integration tests.
- `docs/wiki/`: the Akor wiki source maintained with the product.
- `examples/sample_review/`: generated-example snapshots, **not** a published student page.
- `output/`: ignored local preflight output.

## Prerequisites

Python 3.10 or later and Node.js 18 or later, plus six source repositories with their current contracts. There are no third-party Python dependencies for the preflight. Node is used only to run the official Orgo and Orgo_Worlds validation scripts.

```
Ekole/
  akor/
  ekole/
  ekole-quebec/
  Kontexte/
  kompose/
  Orgo/
  Orgo_Worlds/
```

The launcher also recognizes a split workspace with `Ekole/Akor/Akor` and its educational partners under `Ekole/`, and `Orgo/Orgo` plus `Orgo/Orgo_Worlds`. On Windows, launch `LANCER_REVUE_AKOR.bat`. On any OS:

```sh
python run_akor.py
python -X utf8 -B run_akor.py --verify-tandem
```

Override individual locations using `--ekole`, `--ekole-quebec`, `--kontexte`, `--kompose`, `--orgo`, and `--orgo-worlds` when repositories are not siblings.

## Tests

```sh
python -m unittest discover -s tests -v
```

The tests use the launcher's source discovery. Set `AKOR_TEST_SIBLINGS` to select a different flat bundle or workspace root. Unavailable source repositories produce explicit skips.

The [30 December local validation](wiki/Local-Validation.md) records the suite and the separate `--verify-tandem` result. Koali lists Akor under offline review sources. Start the CLI from the Akor checkout for the owner validation.

## Wiki maintenance

Maintain product guides under `docs/wiki/` and review the separate `Akor.wiki` checkout page by page before publication. Keep newer or wiki-only material in the publication checkout and merge any overlap with the product guide. The in-repository Markdown uses filenames with `.md`. The published wiki uses page slugs for its own navigation. Check links in both checkouts before publishing specific reviewed pages.

## Security

Never commit `output/`, tokens, teacher session keys, learner records, or private role clues. Run the sample mission only as a synthetic review; do not attach it to real student identities. Outputs are intentionally teacher-oriented and must not be publicly hosted as an operational student experience.
