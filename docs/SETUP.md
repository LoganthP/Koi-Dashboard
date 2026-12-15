# Setup and deployment

## 1. Create repository

Create a **public** GitHub repository (suggestion: `github-koi-dashboard`) and upload this starter kit to its `main` branch. A separate project repository is recommended; you can keep your existing GitHub profile repository untouched.

## 2. Personalize

Edit `config.js`:

```js
window.KOI_CONFIG = {
  username: 'YOUR_GITHUB_USERNAME',
  displayName: 'Your Name',
  linkedin: 'https://www.linkedin.com/in/YOUR_HANDLE/' // or ''
};
```

Public activity depends on the chosen username, but the workflow generates the fish for the **repository owner**. Use the same username for both unless customizing the action's `login` input.

## 3. Generate koi

Open **Actions → Generate koi → Run workflow**. The original Git Koi action generates the Asagi GIF at `koi/koi.gif`. The next step uses `scripts/prepare-dashboard-koi.py` to create a centered `koi/koi-dashboard.gif` for autonomous aquarium movement and a sanitized `koi/koi-data.json` containing the exact language shares, GitHub language colours, and total contribution count from the same snapshot; all three assets are committed. If pushing fails, check repository Actions permissions and any branch protection rules.

The `schedule` requests a daily regeneration at **00:20 UTC**; GitHub may delay or skip it. The workflow runs by default from the default branch. Scheduled workflows can be disabled after long repository inactivity.

## 4. Deploy

Open **Settings → Pages**, then select **Source: GitHub Actions**. The included `Deploy GitHub Pages` workflow publishes the repository root. The URL for project `github-koi-dashboard` will be:

`https://YOUR_GITHUB_USERNAME.github.io/github-koi-dashboard/`

Do **not** select 'Deploy from a branch' when using the included Pages workflow; choose one deployment method.

## 5. Embed in a profile README

Use this in your profile README (replace both placeholders):

```html
<p align="center">
  <a href="https://YOUR_GITHUB_USERNAME.github.io/github-koi-dashboard/">
    <img src="https://raw.githubusercontent.com/YOUR_GITHUB_USERNAME/github-koi-dashboard/main/koi/koi.gif" width="256" alt="Animated GitHub Koi" />
  </a>
</p>
<p align="center"><a href="https://YOUR_GITHUB_USERNAME.github.io/github-koi-dashboard/">Explore the interactive Koi dashboard</a></p>
```

GitHub READMEs cannot run JavaScript. The drag controls and charts work on GitHub Pages, not inside the profile README.

## 6. Troubleshooting

- **Fish missing:** the Generate koi workflow has not generated `koi/koi.gif` and `koi/koi-dashboard.gif`, or the branch did not receive the generated commit. Run the workflow manually once.
- **Pages 404:** Pages source must be GitHub Actions and the deployment workflow must succeed. Verify repository name and case-sensitive URL path.
- **Events empty:** public Events API is limited to recent public history and may be rate-limited; use the refresh button or inspect browser Developer Tools → Network. Missing events are not equivalent to zero GitHub contributions.
- **Calendar unavailable:** third-party contribution service may be down or cached; the aquarium still works.
- **Different GitHub account:** the koi workflow defaults to the repository owner. Keep the repository owner and `config.js` username aligned, or update the workflow `login` value.
- **Forks:** GitHub Actions may be disabled initially on a fork; manually enable in Actions settings.

## Fish colours and contribution-driven growth

The upstream Git Koi generator uses GitHub language colours to choose its fish pigments, contribution totals to grow the body, streaks to add markings, and recent activity to choose its swim behavior. The dashboard shows the five Asagi pigment groups (Beni/red, Sumi/ink, Ki/yellow, Orenji/orange, and Ai/silver on Asagi) in an equally spaced legend. Hover over the fish to reveal the compact key. The legend reads the sanitized data file created from the exact upstream snapshot, so its GitHub language colours and repository shares match the fish generator. Percentages are repository shares, not exact fish-pixel percentages. Before the first workflow run, the dashboard uses a public owned-repository fallback.

The live contribution calendar also has a separate five-level green intensity key. Lifetime contributions drive a visible growth meter and responsive display size using the upstream Git Koi growth curve. The size slider changes viewing zoom only. The contribution pack shows rolling 365-day, 30-day and 7-day totals, current streak, best day, and the seven most recent active days.

If the contribution provider is unavailable, the fish still uses its upstream snapshot for growth and the summary reports that live rolling contribution data could not be loaded. The upstream nightly workflow regenerates `koi/koi.gif` with the current language and contribution snapshot, then rebuilds `koi/koi-dashboard.gif` and `koi/koi-data.json`.
