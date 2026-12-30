# Local validation — 30 December 2026

| Check | Result |
| --- | --- |
| Akor test suite | **43/43** using the local Akor checkout and its discovered partners. |
| Akor–Orgo Worlds–Orgo Tandem check | **`PASS_REVIEW_ONLY`** with 11 planned tasks, one simulated case, zero database writes and zero network calls. |
| Koali | Chromium showed Akor among the offline review sources. LevelUpDiag-Koali reported **105/105** ecosystem checks in run `20261230T202437Z-ebeead76`. Akor validation is optional at ecosystem startup. |

From the Akor checkout, run the same owner checks with Python on the path and the local Orgo and Orgo Worlds partner repositories available:

```powershell
python -m unittest discover -s tests -v
python -X utf8 -B run_akor.py --verify-tandem
```

The workspace record is `Bilan-kOA-2026-12-30.md`. The independent ecosystem summary is under `.levelupdiag/runs/20261230T202437Z-ebeead76/summary.json` in Koali Spaces.

These results cover local pedagogical review and synthetic planning. The receiving owner must verify the teacher, learner scope, permission and approved WorldRelease before admitting an operational classroom workflow. See [Integration Contracts](Integration-Contracts.md) and [Testing and Acceptance](Testing-and-Acceptance.md).
