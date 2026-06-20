# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Purpose

`renapiman/renapiman` is a **GitHub profile README repository**. Because the repository name matches the GitHub username, GitHub automatically renders its `README.md` on the profile page at `github.com/renapiman`.

The primary deliverable is `README.md` — there is no build system, package manager, or test suite unless one is added explicitly.

## Key Conventions

- `README.md` at the repository root is the profile page content. Changes to it are immediately visible on the GitHub profile once pushed to the default branch.
- GitHub renders the README with standard GitHub Flavored Markdown (GFM), including support for HTML tags, relative image paths, and badge URLs (e.g. shields.io).
- Any images or assets referenced in the README should be committed to this repository (or hosted externally) so they remain stable.

## Workflow

Since this is a content repository with no build step:

```bash
# Stage and commit changes
git add README.md
git commit -m "update profile README"
git push origin main
```

If dynamic content is added (e.g. GitHub Actions that auto-update stats or activity), workflows live in `.github/workflows/` and run on the GitHub Actions runner — no local execution needed.
