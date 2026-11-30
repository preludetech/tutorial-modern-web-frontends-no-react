---
description: Rebase the numbered tutorial branches as a chain (main -> 1-* -> 2-* -> ...), fix them up, and force push
argument-hint: "[optional: branch number or name where the change was made]"
---

Rebase the chain of tutorial branches so the history is clean and linear, every branch works, and everything is pushed.

Extra context from the user (may be empty): $ARGUMENTS

## The chain

- Tutorial branches are the local branches whose names start with a number and a dash: `1-...`, `2-...`, `3-...` and so on. Sort them by that number (numerically, so `10-` comes after `9-`).
- `1-*` is based on the tip of `main`. Each later branch is based on the tip of the branch before it.
- A change was made somewhere earlier in the chain (on `main` or on one of the branches), so every branch after it needs rebasing.

## Steps

1. **Check the starting state.**
   - Run `git status`. If there are uncommitted changes, stop and ask the user what to do with them. Don't stash or commit them yourself.
   - Run `git fetch origin`. If a local branch is behind its `origin/` branch in a way that is not explained by the local rebase (i.e. someone pushed commits that aren't local), stop and tell the user.
   - List the chain in order: `main`, `1-*`, `2-*`, ...

2. **Record the old tips before changing anything.** For each branch in the chain, save its current commit hash. Each branch's "old parent" is the recorded tip of the branch before it *before* any rebase. Also print these hashes to the user so they can recover if something goes wrong.

   Note: if an earlier branch was already changed (e.g. commits amended), the later branch's real fork point may not be the earlier branch's current tip. In that case use `git merge-base --fork-point <parent> <branch>` or look at `git log --oneline --graph main <all chain branches>` to find the commit the branch was actually built on. Show the user what you picked if it isn't obvious.

3. **Rebase each branch in order**, starting with the first branch that isn't already sitting on top of its parent's tip:

   ```
   git rebase --onto <new parent tip> <old parent commit> <branch>
   ```

   This replays only the branch's own commits onto the updated parent, so commits from the parent never get duplicated.

   If there are conflicts: resolve them by keeping the intent of both sides (the earlier branch's change *and* this branch's tutorial step), `git add` the files, `git rebase --continue`. Never use `--skip` unless the commit is truly already applied, and say so if you do.

4. **Check each branch works** straight after rebasing it, before moving to the next one:

   ```
   uv run python manage.py check
   uv run python manage.py makemigrations --check --dry-run
   uv run pytest
   ```

   If something is broken, fix it with the smallest change that makes sense for that tutorial step, and fold the fix into the commit that should have contained it: amend if it's the branch's last commit, otherwise `git commit --fixup <sha>` then `GIT_SEQUENCE_EDITOR=: git rebase -i --autosquash <parent tip>` (interactive editors aren't available, this runs it non-interactively). Keep the history clean: no "fix rebase" commits.

   Only continue to the next branch once this one passes.

5. **Show the result** before pushing:

   ```
   git log --oneline --graph main <all chain branches>
   ```

   It should be one straight line: main, then branch 1's commits, then branch 2's, and so on. Each branch tip should be an ancestor of the next.

6. **Force push** `main` and every tutorial branch:

   ```
   git push --force-with-lease origin main <all chain branches>
   ```

7. Switch back to the branch the user started on, and give a short summary: which branches were rebased, any conflicts and how they were resolved, any fixes made, and test results per branch.

## Rules

- Keep fixes minimal. This is a super simple tutorial; don't refactor or add anything that isn't needed to make the branch work.
- If you can't work out how to resolve a conflict without guessing at what the user wants, stop and ask.
