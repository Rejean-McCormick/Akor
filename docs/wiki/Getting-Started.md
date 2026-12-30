# Getting Started

## If you just want to read the wiki

Start with [Home](Home.md), then [Vision and Name](Vision-and-Name.md), [Collaborative Learning Principles](Collaborative-Learning-Principles.md) and [Village Bakery Walkthrough](Village-Bakery-Walkthrough.md).

These pages are readable from the product repository. Start with the [local validation](Local-Validation.md) to see the current capabilities and their scope.

## Run the local review

From the Akor repository on Windows, run `LANCER_REVUE_AKOR.bat` with Python 3.10+ and Node.js 18+ available. The launcher discovers the supported flat or split workspace. The [development guide](../DEVELOPMENT.md) lists the partner repositories and the path overrides.

```powershell
python -X utf8 -B run_akor.py --verify-tandem
```

The separate Tandem check reports `PASS_REVIEW_ONLY` for the synthetic review. The `Ekole_Pont_Missions_v4_1` bundle is the historical precursor to the Akor preflight.

## Publishing the wiki

Maintain product guides in `docs/wiki/`. Merge selected changes page by page into the separate `Akor.wiki` checkout, preserving newer pages and wiki-only content. See [wiki maintenance](../DEVELOPMENT.md#wiki-maintenance) for the link conventions.

## Next development step

Implement a reviewed **solo** bakery mission on an isolated Orgo test environment using fictional accounts. Do not start with production school data. See [Roadmap](Roadmap.md), [Integration Contracts](Integration-Contracts.md) and [Testing and Acceptance](Testing-and-Acceptance.md).
