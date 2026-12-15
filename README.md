<div align="center">

# 🐟 GitHub Koi Dashboard

**An open-source interactive GitHub portfolio aquarium**

Animated koi · contribution history · recent public events · repository languages · productivity insights

[Live demo](https://loganthp.github.io/LoganthP/koi/) · [Setup guide](docs/SETUP.md) · [Upstream fish generator](https://github.com/yalongwastaken/git-koi)

</div>

## About

GitHub Koi Dashboard is a customizable, static GitHub Pages app that brings a generated pixel-art koi together with public GitHub activity. Move the fish by dragging it, enable cursor following, change aquarium themes or fish size, and explore your contributions.

The **aquarium/dashboard** is an independent frontend built by Loganth. The fish was originally generated with Anthony Yalong's MIT-licensed [Git Koi](https://github.com/yalongwastaken/git-koi). This evolution upgrade uses its **own Pillow renderer**, with lifetime public-contribution growth, public-language-byte scales and recent-activity marks. We acknowledge the original Git Koi inspiration without claiming to be its original author.

## Features

- 🐟 Animated fish with drag-and-drop and cursor-follow mode
- 🎨 Aquarium themes and fish-size controls
- 🟩 Full-year contribution graph with vertically scrollable history and GitHub-like green intensity
- 📈 Recent public event totals, event breakdown and activity timeline
- 💻 Repository primary-language breakdown
- 🕒 Event time-of-day and weekday distributions (not actual coding hours)
- 🧰 Editable technology stack grid
- 🔄 Daily data-driven GIF regeneration through GitHub Actions
- 🌐 Static GitHub Pages deployment without server, database, or API keys
- 📱 Mobile-friendly layout

## Quick start

1. Create a **public** repository (recommended name: `Koi-Dashboard`) using the files in this project.
2. Update the public values in [`config.js`](config.js) for your GitHub account.
3. Edit the curated tech-stack cards in `index.html` as needed.
4. Open **Actions → Generate koi → Run workflow** to create `koi/koi.gif`.
5. In **Settings → Pages**, choose **GitHub Actions** as the publishing source.
6. Open `https://YOUR_USERNAME.github.io/Koi-Dashboard/` once deployment succeeds.

See the [evolution upgrade and testing guide](EVOLUTION-UPGRADE.md) and [complete setup guide](docs/SETUP.md).

## Repository layout

```text
.
├── .github/workflows/
│   ├── koi.yml               # Generate koi.gif daily
│   └── pages.yml             # Publish static site on GitHub Pages
├── docs/SETUP.md             # Detailed deployment and customization
├── koi/                      # Generated koi.gif lands here
├── config.js                 # Public profile configuration
├── index.html                # Interactive aquarium, styling and charts
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── THIRD_PARTY.md
└── LICENSE
```

## Local development

No npm installation is necessary. Run a static web server:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000/`. The fish appears after the generator has run and created `koi/koi.gif`.

## Embed in GitHub profile README

```html
<p align="center">
  <a href="https://YOUR_USERNAME.github.io/Koi-Dashboard/">
    <img src="https://raw.githubusercontent.com/YOUR_USERNAME/Koi-Dashboard/main/koi/koi.gif" width="256" alt="My GitHub Koi" />
  </a>
</p>
```

Interactive dragging is available on GitHub Pages, not directly inside the GitHub README.

## Data sources and limitations

| Area | Source | Important note |
| --- | --- | --- |
| Evolving koi | `scripts/generate_evolution.py` + GitHub GraphQL + Pillow | Daily regenerated growth and language-colored scales; GIF may be cached |
| Contributions | [Public contributions API](https://github.com/jogruber/github-contributions-api) | Third-party service; may be delayed or unavailable |
| Events & insights | [GitHub Events REST API](https://docs.github.com/en/rest/activity/events) | Public events only, up to 100 latest fetched by the UI; not complete contribution totals |
| Languages | [GitHub repositories REST API](https://docs.github.com/en/rest/repos/repos) | Count of non-fork repositories by primary language, not code volume |

All browser requests use public data and no GitHub access token is embedded. Browser/API rate limits apply.

## Contributing

Issues and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Keep the dashboard accessible, lightweight and safe for a public static site.

## Credits

Created by [Loganth](https://github.com/LoganthP). Special thanks to [Anthony Yalong](https://github.com/yalongwastaken) for [Git Koi](https://github.com/yalongwastaken/git-koi). See [THIRD_PARTY.md](THIRD_PARTY.md) for dependencies and attribution.

## License

The dashboard code in this repository is available under the [MIT License](LICENSE). Upstream components retain their own license terms.


## Fixing GitHub Pages deployment (404 / Not Found)

The dashboard deploys with GitHub Actions, but GitHub Pages **must be enabled** for the repository.

1. Open **Settings → Pages** in your repository.
2. Under **Build and deployment**, choose **Source: GitHub Actions**.
3. Under **Settings → Actions → General**, allow workflows to run (if disabled).
4. Open **Actions → Deploy GitHub Pages → Run workflow**.
5. Once successful, visit `https://YOUR-USERNAME.github.io/YOUR-REPO/`.

The Pages workflow uses `configure-pages` without automatic enablement. GitHub Pages must be enabled manually. If your repository or account policy does not allow this, the manual Settings → Pages selection is still required. An HTML/ZIP update alone cannot override repository-level permissions.

**Existing repo:** To keep issues, pull requests, and history, copy these files into your existing repository and commit them rather than creating another repo.


## Data-driven Koi Evolution upgrade

This version includes an optional new renderer which is deployed through the **Generate evolving koi** GitHub Action. It grows the fish silhouette from cumulative public contributions, colors scales using public repository language bytes and adds recent-activity dorsal markings. See [EVOLUTION-UPGRADE.md](EVOLUTION-UPGRADE.md) for exact data definitions, setup and limitations.
