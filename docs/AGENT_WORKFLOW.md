# Coding agent workflow

**Status:** Implemented
**Last Updated:** 2026-12-14
**Audience:** Coding agents
**Last verified:** 2026-12-14 against `d1ec210` plus the task checker
**Code:** `AGENTS.md`, `.github/copilot-instructions.md`, `CONTRIBUTING.md`, `scripts/kb/check_task.py`, `scripts/kb/test_check_task.py`, `scripts/kb/check_kb.py`, `Clean-Workspace.ps1`

Follow [AGENTS.md](../AGENTS.md) and [Contributing](../CONTRIBUTING.md). Keep stricter requirements.

## Before editing

1. Search the [knowledge base](kb.md) first. Check the [worktree](#isolate-concurrent-sessions) and [sync with main](#sync-with-main).
2. Save a UTF-8 JSON record in the task's private session folder outside the checkout. Never commit it or include secrets.
3. Record the goal, inputs and revision, output, constraints and observable `done_when` criteria. Choose a local check for each criterion.
4. Run the plan check below. Run the relevant checks before changing the implementation.

This example shows a completed **local-only** task. Start with empty `evidence` and `attempts`. Use the actual results, not the example values.

```json
{
  "goal": "Check the guide index",
  "inputs": "docs at d1ec210",
  "output": "Local index report",
  "constraints": "Read only, no publication",
  "done_when": {"index": "0 errors, 0 warnings"},
  "decisions": ["Use the repository checker"],
  "dead_ends": [],
  "attempts": ["1: python scripts\\kb\\check_kb.py returned 0; 16 pages, 0 errors, 0 warnings"],
  "risk": "Read only",
  "next_step": "None",
  "evidence": {
    "index": {"command": "python scripts\\kb\\check_kb.py", "observed": "0 errors, 0 warnings"}
  }
}
```

Run from the worktree root. Set `$record` to the absolute path of the session JSON file.

```powershell
python scripts\kb\check_task.py --plan $record
```

## Check each change

1. Start with one agent and one work loop. For a bug, reproduce it with a failing check for the reported reason.
2. Make the smallest change. Run the same check again and confirm it passes. Never weaken checks or lower targets to pass.
3. After each attempt, save the command, exit status, expected and observed results, and relevant output or local artifact path.
   Update decisions, dead ends, retry count, remaining risk and next step in the record. Preserve failed attempts.
4. Compare results with each criterion. Retry only with a changed hypothesis. Stop that loop at success, the same failure twice,
   three attempts total, or the time or cost limit, whichever comes first. Do not reset counts on resume.
5. If blocked, hand off the unmet criteria, evidence, risks and next safe step. Do not claim success or waive required checks.

Use [the code map](CODE_MAP.md) to select focused tests. Follow [development setup](../CONTRIBUTING.md#development-setup)
for `pytest` and `ruff check .`. Run `python -m unittest discover -s scripts\kb` for the local checkers.
Apply the [KB check](kb.md#local-checker) and all applicable release and review rules.

## Dependencies and recovery

Split work only at a real dependency boundary. Give each worker an isolated context and each writer a separate worktree.
Send only the required inputs, revision, owned paths, constraints, criteria and budget.
Return the revision, changed paths, results by criterion, commands, artifacts, attempts, risks, gaps and next step.
Wait for **all** required results. Check the combined change, not just each worker's report.

On resume, read the record first. Compare the current revision, inputs, environment and working files with the recorded state.
Reuse valid evidence. Repeat only affected checks. Confirm existing files, commits, remote branches, PRs and releases before repeating an action.
If an earlier action has an unknown outcome, reconcile it first. Never publish or merge twice.

For higher-risk changes, such as data replacement or updater changes, obtain independent review of the diff and evidence before delivery.
Resolve findings and record the review. Obtain explicit approval before any irreversible action. Stop if approval is missing.

## Completion check

Require local proof for each criterion before delivery. Verify delivery itself after the merge when applicable.
Record each check under its criterion name in `evidence`. Use a nonempty `command` and the actual `observed` result.
Use the same units and text format as the expected result. Run this final check before claiming completion:

```powershell
python scripts\kb\check_task.py $record
```

The checker returns zero for a valid contract with matching results. It returns a nonzero status for missing or mismatched proof.
`--plan` checks only the contract. The checker compares text, not the truth of the report.
It never executes recorded commands. Inspect the actual output and review the task history separately.

## Default completion contract

Unless the user explicitly limits the task to planning, investigation, or local-only work, a
request to change this repository includes the full delivery workflow: use an isolated
branch/worktree, sync with the latest `main`, implement and validate the change, commit and
push it, submit a ready-for-review pull request targeting `main`, and merge that PR.
Do not stop at an uncommitted diff, a local commit, or an unmerged PR when the remaining
steps are available. Respect required reviews, checks, and repository protections; if
anything blocks delivery, report the blocker and PR URL rather than claiming completion.

## Isolate concurrent sessions

- Assume other agents and users are working in parallel at all times.
- Every independent change must use a new, uniquely named feature branch and its own
  worktree based on the latest `origin/main`. Never develop or commit directly on `main`.
- A fresh, task-specific branch/worktree supplied by the hosting app already satisfies
  this requirement. Use it rather than creating a redundant nested worktree. Use the
  app's session and branch-management tools when available.
- Do not reuse a branch whose PR has already merged. Follow-up independent work needs a
  fresh branch/worktree.
- Inspect `git status`, the current branch, and `git worktree list` before modifying files.
  Work only in this task's worktree. Never switch branches, stash, reset, clean, rebase,
  pull, or edit files in another session's worktree or the shared main checkout.
- Preserve unrelated or uncommitted work. Stage only this task's changes, never overwrite
  another agent's work, and do not force-push shared history.
- Do not delete or prune branches/worktrees belonging to other sessions. Leave cleanup of
  app-managed worktrees to the app.

## Clean up generated output

Builds and tests here make several GB of output (`dist\`, `build\`, `.cache\`, `.venv\`).
See [the cleanup guide](CLEANUP.md) for what each path holds and how to remove it.

- Before you finish a task, remove the large output that you made in this task's worktree.
  Run `.\Clean-Workspace.ps1` (dry run), read the list, then run `.\Clean-Workspace.ps1 -Apply`.
- Keep output that the user asked for, for example a ZIP to share, and tell the user its path.
- After a release build, remove the local `dist\v<version>\` and `build\` output.
- Never delete tracked files, uncommitted work, application user data, the shared build
  environment while a build can run, or another session's worktree or output.
- Clean the shared main checkout, `.venv\`, or local branches only when the user asks.

## Sync with main

1. Before starting edits, run `git fetch origin main` from this task's worktree. Create the
   task branch from the fetched `origin/main`, or fast-forward a fresh app-provided branch
   with `git merge --ff-only origin/main`.
2. For an in-progress task branch that has diverged, commit only this task's changes, then
   merge `origin/main` into the task branch. Do not reset the branch or discard commits to
   make it match `main`. Prefer merging over rewriting a branch already pushed for review.
3. Fetch and integrate `origin/main` again before submitting the PR and immediately before
   merging it. Other sessions may have merged since the task started. Resolve conflicts
   in this worktree, preserve both changes' intent, rerun affected validation, and push
   any integration commits before attempting the PR merge.
4. After GitHub confirms the PR is merged, fetch `origin/main` again so this session has
   the latest main history. New tasks must start from that refreshed remote branch.

Use `git pull --ff-only origin main` only in a clean checkout that belongs exclusively to
this task and can be fast-forwarded. Do not switch to or pull in the shared main checkout
to keep it current: fetching `origin/main` in this task's worktree obtains the latest
main without disturbing another session.

## Submit and merge

1. Follow the existing code conventions and `CONTRIBUTING.md`. Run the existing targeted
   checks appropriate to the change and expand validation when needed. Documentation-only
   changes need no build or test run unless the repository has relevant documentation tests.
   Check workflow triggers before publishing. Do not start remote validation. Complete applicable checks locally.
2. Review the diff, commit only task-owned changes with a descriptive message, and push
   the feature branch with upstream tracking.
3. Create and submit a non-draft PR targeting `main` using the hosting app's PR tool when
   available, otherwise the GitHub CLI. Include the user-visible change, validation
   performed (or why it was not applicable), and any remaining limitations.
4. Address review feedback and required checks. After refreshing from `main`, merge the
   PR using a repository-supported merge method. Before merge, run
   `python scripts\kb\check_kb.py --diff origin/main` and fix every error.
   Use a merge queue if required. Never
   bypass protections or required approvals. Auto-merge or queue enrollment is not proof
   that the PR has actually merged.
5. Confirm GitHub reports the PR as merged. Fetch `origin/main` and verify it contains the merge commit
   with `git merge-base --is-ancestor <merge-commit> origin/main`. Report the PR URL and outcome.
   If permissions, conflicts, required reviews, or failures prevent merging,
   clearly report the incomplete state instead of silently leaving the task unfinished.
