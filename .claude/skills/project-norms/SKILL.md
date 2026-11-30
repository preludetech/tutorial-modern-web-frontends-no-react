---
name: project-norms
description: High level norms for this tutorial project (where the docs live, how the numbered branches relate). Use before editing the Quarto docs in docs/, committing, or switching between main and the numbered tutorial branches (1-*, 2-*, ...).
---

# Project norms

## The full tutorial docs live on `main`

- The Quarto docs in `docs/` are the whole tutorial, and they are always committed on `main`.
- The numbered branches (`1-*`, `2-*`, ...) hold the code for each tutorial step. Don't write or edit docs on them.
- If you're on a numbered branch and need to change the docs, switch to `main`, commit the docs change there, then use the `chain-rebase` command so the numbered branches pick it up.
