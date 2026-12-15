# Koi Evolution — data-driven growth and language scales

This upgrade replaces the **generated fish asset** with a custom, transparent animated pixel koi. It keeps the existing activity dashboard, drag interaction, themes, historic contribution calendar, and site configuration.

## Install in your existing repository

1. Create a branch from the latest `main` in `LoganthP/Koi-Dashboard`.
2. Copy the changed files (`index.html`, `.github/workflows/koi.yml`, `.github/workflows/pages.yml`, and `scripts/`) **into** the existing clone, preserving paths. Do not replace `.git` or delete any existing `koi/koi.gif` before the workflow runs.
3. Review and commit the changes, open a pull request and merge after checking the diff.
4. Check **Settings → Pages**: publish with **GitHub Actions**. The workflow deliberately does not attempt to auto-enable the Pages site.
5. Run **Actions → Generate evolving koi → Run workflow** once. Its built-in `GITHUB_TOKEN` reads GitHub's public data; it writes `koi/koi.gif` and `koi/evolution.json` and commits both to `main`.
6. The Pages workflow deploys after successful koi generation via `workflow_run`. You may also run **Deploy GitHub Pages** manually.
7. Hard-refresh `https://loganthp.github.io/Koi-Dashboard/`, inspect **Growth** and the **Language scales** legend, and verify that `koi/evolution.json` exists in your repository.

**Do not create a new repository** or copy the ZIP's root folder as a nested folder. GitHub Actions workflow files must remain in `.github/workflows/` at the repository root.

## How data maps to the fish

- **Growth:** public GitHub contribution calendar counts summed since account creation; smooth logarithmic progression (growth score 0 to 1) creates a visibly larger **body silhouette** and thicker fins. The aquarium applies an additional automatic display-size factor. This measure is cumulative, not a rolling 365-day tally.
- **Scale colors:** GitHub's language byte counts from **public, owned, non-fork, non-archived repositories**, aggregated by language. Colored scales on the fish are allocated by measured byte share. This is not per-commit language attribution; GitHub's contributions calendar does not expose language-by-commit totals.
- **Gold dorsal spots:** up to 12 marks represent the *number* of public contributions in the last seven calendar days; these can decrease as the seven-day window advances.
- **Swimming:** a short original looping animation independent of coding-hour activity.
- **Evolution file:** `koi/evolution.json` exposes the exact counts and fractions used to generate the fish, with a generation timestamp; the UI reads this file and displays a truthful legend.

The daily scheduled workflow runs at `00:20 UTC` (5:50 AM IST), subject to GitHub scheduling delays. GitHub caches image content, so visible changes may lag. Manually run the action to update on demand.

## Important differences from the previous implementation

The previous `yalongwastaken/git-koi@v1` action created a fish using its own growth and coloring rules. This version replaces its output with an **independent Python/Pillow renderer** so the exact numbers, growth stages, and scale composition can be shown next to the fish. The Git Koi project remains credited as the inspiration/upstream dependency of the original dashboard. Do not imply this custom fish is the upstream generator's output.

The existing `config.js` stays unchanged. The workflow uses the repository owner as the GitHub username; for a fork to represent a different account, set `KOI_USERNAME` in the workflow as appropriate.

## Safety and testing

- No user-supplied token in HTML or checked-in configuration. The workflow uses `secrets.GITHUB_TOKEN` only server-side.
- Never claim private GitHub activity or per-commit language attribution.
- Do not commit fixture-generated koi data. Use `python scripts/generate_evolution.py --fixture` only for offline local design checks, then remove the generated files before committing.
- Local tests: `pip install Pillow` and `python -m unittest discover -s scripts -p 'test_*.py'`.
- A full production GraphQL read and GitHub Pages deployment must be verified in GitHub Actions after merging; they cannot be authenticated in an offline test environment.

## Troubleshooting

- **Generator fails with 403:** inspect Action permissions, rate limits and organization restrictions. Workflow needs `contents: write` to push GIF and JSON.
- **Fish image missing:** run the generator once and confirm `koi/koi.gif` exists on `main`.
- **No evolution legend:** confirm `koi/evolution.json` exists and Pages deployed latest `main`.
- **Pages 404:** enable Pages manually, select **GitHub Actions**, and rerun deployment.
- **No visual growth after one contribution:** lifetime growth is a gradual curve, and the compressed silhouette may change by less than a pixel on any individual day. The numeric growth count and recent-activity spots update and make the change observable. A 7-day falloff can reduce spots independently of lifetime growth.
