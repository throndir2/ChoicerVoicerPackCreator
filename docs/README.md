# Documentation map

**Status:** Implemented
**Last Updated:** 2026-12-14
**Audience:** Users, developers, and maintainers
**Last verified:** 2026-12-14 against `d1ec210` plus the task checker
**Code:** `AGENTS.md`, `.github/copilot-instructions.md`, `scripts/kb/check_task.py`, `src/choicer_voicer_pack_creator/`, `MCP/`, `scripts/`, `installer/`, `Build-Portable.ps1`, `Build-Installer.ps1`

## Where knowledge lives

- [User guide](USER_GUIDE.md) answers: How do I create, edit, save, and export a pack?
- [Development guide](DEVELOPMENT.md) answers: How do I set up, build, validate, and release the application?
- [Coding agent workflow](AGENT_WORKFLOW.md) answers: How do I record a task, check evidence, resume work and verify a merge?
- [Cleanup guide](CLEANUP.md) answers: Which generated files can I remove, and how?
- [Application code map](CODE_MAP.md) answers: Which source and test files own each feature, including revisions, caption alignment, and BandIt isolation?
- [Release notes for 1.3.9](RELEASE_NOTES_1.3.9.md) answer: What changed in 1.3.9, and what work was deferred? Historical.
- [Separation comparison](SEPARATION_COMPARISON.md) answers: How was singing-preserving separation compared? Historical.
- [Knowledge-base contract, checker, and evaluation](kb.md) answers: How do agents find and update the KB, check paths and indexes, and measure search quality?
- [Search evaluation questions](repo-kb-eval.json) define: Which 30 engineering questions and expected doc paths measure retrieval quality?

The root [README](../README.md) gives the project overview and main features.
The [MCP guide](../MCP/README.md) explains how to connect an MCP client.

The bundled MCP help is in `src/choicer_voicer_pack_creator/resources/mcp-help.md`.

## Main code areas

- `src/choicer_voicer_pack_creator/` contains the Python application, project and media operations, background work, validation, export, and MCP entry points.
- `src/choicer_voicer_pack_creator/ui/` contains the Qt editor, timeline, dialogs, and task window.
- `src/choicer_voicer_pack_creator/_bandit/` contains the optional BandIt model files and their provenance.
- `src/choicer_voicer_pack_creator/resources/` contains bundled help, model configuration, and license notices.
- `MCP/` contains the MCP client setup guide; MCP server code is in the Python package.
- `scripts/` contains build support, packaged smoke checks, and external validation tools. `scripts/kb/` owns the local KB and task checkers and their tests.
- `tests/` contains the automated tests.
- `installer/` and the root `Build-*.ps1` scripts create the Windows packages.
