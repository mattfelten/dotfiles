---
name: write-mr
description: Write a merge request or pull request — title and description. A repo with its own MR/PR template sets the rules; Matt's standard is the fallback for repos without one. Use when Matt says "write the MR", "draft the MR/PR description", "write this up as an MR", "open a PR for this", or when finished work needs an MR/PR. Also use to rewrite the description on an MR/PR that is already open.
---

# Write an MR / PR

Compose the title and the description, check it, then publish.

> **A repo with its own template sets its own rules. Matt's standard is the fallback.**

## 1. Gather

- `git log origin/main..HEAD` and `git diff origin/main...HEAD --stat` for what actually changed.
  Read the diff itself where the summary isn't enough — the description has to be true.
- The issue or task link, from the branch name, the commits, or by asking.
- Whether anything user-visible changed.

## 2. Find the template

First hit wins:

| Host | Look in |
|---|---|
| GitLab | `.gitlab/merge_request_templates/default.md`, then any other `*.md` in that directory whose name fits this change |
| GitHub | `.github/pull_request_template.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `PULL_REQUEST_TEMPLATE.md`, `docs/PULL_REQUEST_TEMPLATE.md`, then `.github/PULL_REQUEST_TEMPLATE/*.md` |

Not in a checkout, or the file isn't on disk? Read it from the API instead:

```sh
# GitLab — :id resolves from the current directory's repo; a numeric project id works anywhere
glab api "projects/:id/repository/files/.gitlab%2Fmerge_request_templates%2Fdefault.md/raw?ref=main"

# GitHub
gh api "repos/{owner}/{repo}/contents/.github/pull_request_template.md" \
  -H "Accept: application/vnd.github.raw"
```

## 3a. A template exists: follow the repo

The repo's own rules are the whole authority. `standard.md` does not apply, and the style hook
stands aside for these repos.

- **Read the repo's PR rules first:** the Pull requests / Merge requests section of its `AGENTS.md`
  and `CLAUDE.md`, plus any `CONTRIBUTING.md`. These often say exactly what may and may not go in
  the description (Sublime's `sublime-frontend`: paste the template verbatim and replace the
  placeholder with one `ref [<task title>](<link>)` line).
- **Use the template as is:** its headings, wording and order. Fill what it asks for, delete what
  it says to delete, and add nothing it doesn't ask for unless Matt asks for it.
- **Tick every checkbox that is true.** Validation, rollback and AI-tool sections included. CI
  template checks often require at least one box per section. This is Matt's rule and holds even
  where a repo's agent instructions say not to check boxes.
- **Never ship a placeholder.** Fill it in or delete the line.

## 3b. No template: Matt's standard

Read `standard.md`, next to this file, and write to it. Two sections are mandatory, `### Why` and
`### What's Changed`, and nothing else goes in unless its trigger is met. The repo's `CLAUDE.md`
can still require more; a repo mandate beats a standard default.

Then check it:

```sh
python3 ~/.claude/skills/write-mr/gate.py "<title>" <body-file>
```

`PASS` means publish. `FAIL` prints what it missed and what to do instead; fix and re-run. The same
check runs as a hook on the create call, and **any Bash command mentioning `glab mr` or `gh pr` is
read by it, heredocs included**, so build the body in a file and keep the create call in its own
command.

## 4. Write the title

Where the repo squash-merges, **the title becomes the single commit on the default branch** —
check for that before titling. Conventional Commit with a meaningful scope, unless the repo says
otherwise. Some repos enforce the format in CI, so match it exactly.

## 5. Publish

- **Check the house conventions for opening one** — draft or ready, who reviews, auto-merge. That
  lives in the repo's `AGENTS.md`/`CLAUDE.md` or in memory for that project.
- **GitHub** → `gh pr create --title "…" --body-file <file>`.
- **GitLab** → `glab mr create --title "…" --description "…"`. There is no `--description-file`, so
  the body goes inline. In a worktree-isolated session, command substitution and backticks in a
  command get refused, so a body full of backticked identifiers may have to use plain quotes.
- **Show Matt the title and body before publishing**, unless he asked for it to just go up.
- **Paste the full URL** once it's open.

## Rewriting one that's already open

Read the current description first and keep whatever is still true. Then
`glab mr update <iid> --description "…"` or `gh pr edit <n> --body-file <file>`. The same rules
apply.

## Never

- Invent a section structure a template doesn't have.
- Put behind-the-scenes content in the body: what was tried first, how the work went, references to
  a conversation. That belongs in the reply to Matt, unless he asks for it in the PR.
- Skip the check to get an unclear description through in a repo without a template.
