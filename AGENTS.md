# Repository agent instructions

**Status:** Implemented
**Last Updated:** 2026-12-14
**Audience:** Coding agents
**Last verified:** 2026-12-14 against `d1ec210` plus the task checker
**Code:** `AGENTS.md`, `.github/copilot-instructions.md`, `docs/AGENT_WORKFLOW.md`, `scripts/kb/check_task.py`, `scripts/kb/check_kb.py`

All coding agents must follow the [agent workflow](docs/AGENT_WORKFLOW.md) and
[Contributing](CONTRIBUTING.md). Keep stricter design, approval and release rules.

## Knowledge Base First (Required)

Call `kb_search` on `repo-kb` before exploring. Open cited sections with `kb_read_section`.
Follow their `**Code:**` paths. Read only what you need. Do not explore with broad searches,
listings or file reads. Use them only for exact names from the KB. If the KB is wrong or
incomplete, find the answer in code and correct the KB in the same PR.
See the [documentation map](docs/README.md) and [feature and test owners](docs/CODE_MAP.md).

## Work and checks

1. Before edits, [isolate and sync](docs/AGENT_WORKFLOW.md#isolate-concurrent-sessions) a fresh task worktree with `origin/main`.
   Never change the shared main checkout or another session's worktree.
2. [Record](docs/AGENT_WORKFLOW.md#before-editing) `goal`, `inputs`, `output`, `constraints` and `done_when` outside Git.
   Run `python scripts\kb\check_task.py --plan $record` with the task file path.
3. [Check first](docs/AGENT_WORKFLOW.md#check-each-change). Reproduce bugs before fixing them. Keep local proof for every criterion.
   Follow the retry limits, [review and recovery rules](docs/AGENT_WORKFLOW.md#dependencies-and-recovery) and [cleanup rules](docs/AGENT_WORKFLOW.md#clean-up-generated-output).
4. Update the [KB](docs/kb.md) for code, config, script, command or behavior changes, including moves and deletions.
   Update the page, `**Code:**`, `**Last verified:**` and folder index. Add a page or section for new features.
   Delete removed features or mark them Superseded in the KB. Otherwise explain `KB: no change needed` in the PR.
5. Unless the user limits scope, [deliver](docs/AGENT_WORKFLOW.md#submit-and-merge) through a non-draft PR to `main`.
   Fetch and integrate `origin/main` before submission and again before merge.
   Run `python scripts\kb\check_kb.py --diff origin/main` before merge. Fix every error.
   Confirm the merge and fetch `origin/main` again. Report blockers instead of claiming completion.
6. Run `python scripts\kb\check_task.py $record` to check [final evidence](docs/AGENT_WORKFLOW.md#completion-check).
