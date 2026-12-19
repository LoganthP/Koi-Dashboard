<div align="center">

<img src="assets/banner.svg" width="100%" alt="GitHub Koi Dashboard: an interactive GitHub portfolio aquarium" />

<a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.demolab.com?font=Inter&weight=600&size=20&duration=3200&pause=900&color=36C5E8&center=true&vCenter=true&multiline=false&width=720&lines=Your+GitHub+activity%2C+brought+to+life+as+a+koi+%F0%9F%90%9F;Languages+become+scales.+Contributions+become+growth.;Static+GitHub+Pages+%C2%B7+no+server+%C2%B7+no+API+keys" alt="Typing SVG" /></a>


<h3 align="center">🐟 My GitHub Koi</h3>

<p align="center">
  <a href="https://loganthp.github.io/Koi-Dashboard/">
    <img
      src="https://raw.githubusercontent.com/LoganthP/Koi-Dashboard/main/koi/koi.gif"
      width="320"
      alt="Loganth's Animated GitHub Koi"
    />
  </a>
</p>

<p><sub>🐟 Watch my GitHub activity come to life!</sub></p>
<p><a href="https://loganthp.github.io/Koi-Dashboard/">🌊 Open Interactive Koi Aquarium</a></p>

<br/>

[![Live Demo](https://img.shields.io/badge/🌊_Live_Aquarium-Open_Dashboard-36C5E8?style=for-the-badge)](https://loganthp.github.io/Koi-Dashboard/)
[![Setup Guide](https://img.shields.io/badge/📘_Setup-Guide-FF8A4C?style=for-the-badge)](docs/SETUP.md)
[![Git Koi](https://img.shields.io/badge/🐟_Upstream-Git_Koi-0B3A53?style=for-the-badge)](https://github.com/yalongwastaken/git-koi)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/Vanilla_JS-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-GIF_processing-3572A5?style=flat-square)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?style=flat-square&logo=githubpages&logoColor=white)
![GitHub API](https://img.shields.io/badge/GitHub_REST_API-181717?style=flat-square&logo=github&logoColor=white)
![No Build](https://img.shields.io/badge/npm_install-not_needed-2EA44F?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

</div>

<img src="assets/divider.svg" width="100%" alt="" />

## 📑 Table of Contents

1. [About](#-about)
2. [Features](#-features)
3. [How It Works](#-how-it-works)
4. [Architecture](#-architecture)
5. [Tech Stack](#-tech-stack)
6. [Quick Start: Run Locally](#-quick-start-run-locally)
7. [Deploy Your Own Aquarium](#-deploy-your-own-aquarium)
8. [Configuration](#-configuration)
9. [Using the Aquarium](#-using-the-aquarium)
10. [Embed in Your Profile README](#-embed-in-your-profile-readme)
11. [Repository Layout](#-repository-layout)
12. [Data Sources & Limitations](#-data-sources--limitations)
13. [Troubleshooting](#-troubleshooting)
14. [Contributing](#-contributing)
15. [Credits & License](#-credits--license)

<img src="assets/divider.svg" width="100%" alt="" />

## 🐟 About

**GitHub Koi Dashboard** is a customizable, static GitHub Pages app. It pairs the original animated **Asagi** koi from Anthony Yalong's [Git Koi](https://github.com/yalongwastaken/git-koi) project with your public GitHub activity.

You can drag the fish, turn on cursor following, let it swim freely in random directions, watch for the occasional jump and splash, and explore your contribution history. The aquarium uses a fixed Neon palette, and contribution totals control the fish's display size.

> [!NOTE]
> The original upstream Asagi animation is the aquarium fish. Its artwork, silhouette, proportions, fins, tail, face and frame-by-frame movement are preserved. The workflow only recolors existing body-scale pixels with GitHub Linguist colours; lifetime contributions control the displayed size of that same fish. No replacement fish is drawn.

<img src="assets/divider.svg" width="100%" alt="" />

## ✨ Features

<table>
<tr>
<td width="50%" valign="top">

### 🌊 Aquarium
- 🐟 The original animated Asagi koi remains the only fish in the aquarium
- 🎨 Only its existing body-scale pixels are recolored using every detected GitHub language colour
- 🫧 Drag-and-drop and **cursor-follow** controls
- 🐠 Autonomous swimming with random turns and occasional jump/splash moments
- 📏 The original fish grows uniformly on screen with lifetime contributions; its anatomy and proportions never change
- 🌊 Fixed **Neon** aquarium palette; the theme and manual size controls are removed
- 📱 Mobile-friendly layout

</td>
<td width="50%" valign="top">

### 📊 Insights
- 📈 Contribution pulse: lifetime, 365-day, 30-day and 7-day totals
- 🔥 Current streak, best day and latest active days
- 🟩 Full-year contribution calendar with scrollable history
- 🧩 Lifetime commits, issues, pull requests, reviews, repository creations and unclassified calendar totals
- 💻 Every detected language across all public owned repositories, weighted by code bytes
- 🧩 A compact language mosaic previews the leading languages; the full koi-colour key remains available
- 🕒 Event weekday and time-of-day distributions

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🎨 Language scales
- Every detected language receives its own GitHub Linguist colour
- Scale proportions are weighted by measured source-code bytes
- Hover legend directly on the fish
- Languages without an official colour receive a stable, distinct fallback

</td>
<td width="50%" valign="top">

### ⚙️ Automation & safety
- 🔄 Daily koi regeneration via GitHub Actions
- 🚀 Automatic Pages redeploy after each new koi
- 🌐 No server, no database, no embedded API key
- 🔒 Only a sanitized `evolution.json` summary is published; no repository names, IDs or tokens are exposed

</td>
</tr>
</table>

<img src="assets/divider.svg" width="100%" alt="" />

## 🔄 How It Works

<div align="center">
<img src="assets/pipeline.svg" width="100%" alt="Pipeline: commit, generate koi, prepare GIF, deploy Pages, aquarium live" />
</div>

```mermaid
sequenceDiagram
    autonumber
    participant Dev as 🧑‍💻 You
    participant GH as GitHub
    participant KA as ⚙️ Generate koi (koi.yml)
    participant PY as 🐍 generate_evolution.py
    participant PC as 🎨 prepare-dashboard-koi.py
    participant PA as 🚀 Deploy GitHub Pages (pages.yml)
    participant Site as 🌊 Aquarium (index.html)

    Dev->>GH: Push commits / open PRs (public activity)
    Note over KA: Daily at 00:20 UTC (5:50 AM IST)<br/>or manual "Run workflow"
    KA->>GH: yalongwastaken/git-koi@v1 (body: asagi)
    GH-->>KA: koi/koi.gif + upstream snapshot
    KA->>PY: Query all public owned repositories and contribution history
    PY-->>KA: koi/evolution.json
    KA->>PC: Recolor existing scale pixels in original koi/koi.gif
    PC-->>KA: koi/koi-dashboard.gif; same original frames and silhouette
    KA->>GH: Commit generated koi assets to main
    GH->>PA: workflow_run (on success)
    PA->>Site: Upload repo root & deploy
    Site->>GH: Browser fetches public events & repos
    Site-->>Dev: Swimming koi + live stats
```

### 🎨 How your data shapes the koi

```mermaid
flowchart LR
    subgraph Data["📥 Your public GitHub data"]
        L[Repository languages]
        C[Contribution totals]
        S[Recent contribution activity]
        R[Recent activity]
    end
    subgraph Koi["🐟 Original Asagi koi"]
        P[🎨 Existing body scales receive language colours]
        G[📏 Uniform display-size growth]
    end
    L --> P
    C --> G

    style Data fill:#0d2c40,stroke:#36c5e8,color:#e8f8ff
    style Koi fill:#3a2418,stroke:#ff8a4c,color:#fff3ea
```

<img src="assets/divider.svg" width="100%" alt="" />

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph Actions["⚙️ GitHub Actions"]
        K1[koi.yml<br/>Generate koi]
        K2[generate_evolution.py<br/>GraphQL data only]
        K3[prepare-dashboard-koi.py<br/>Pillow scale recoloring]
        P1[pages.yml<br/>Deploy GitHub Pages]
        K1 --> K2 --> K3 --> P1
    end

    subgraph Repo["📦 Repository (main)"]
        A1[koi/koi.gif<br/>original, for READMEs]
        A2[koi/koi-dashboard.gif<br/>original Asagi frames + recolored scales]
        A3[koi/evolution.json<br/>sanitized language and contribution data]
        CFG[config.js]
        IDX[index.html]
    end

    subgraph Browser["🌐 Visitor's browser"]
        UI[Aquarium UI<br/>drag · follow · themes · zoom]
        ST[Stats & charts<br/>calendar · events · languages]
    end

    subgraph APIs["☁️ Public data sources"]
        E1[GitHub REST API<br/>recent public events]
        E2[GitHub GraphQL API<br/>contribution categories + calendar]
        E3[GitHub GraphQL API<br/>all owned public repo language bytes]
    end

    K1 --> A1
    K2 --> A3
    K3 --> A2
    P1 -->|static deploy| Browser
    A2 --> UI
    A3 --> UI
    CFG --> UI & ST
    IDX --> UI & ST
    E1 --> ST
    E2 --> K2 & ST
    E3 --> K2 & ST

    style Actions fill:#0d2c40,stroke:#36c5e8,color:#e8f8ff
    style Repo fill:#13293d,stroke:#7fe7ff,color:#e8f8ff
    style Browser fill:#3a2418,stroke:#ff8a4c,color:#fff3ea
    style APIs fill:#1d2b1f,stroke:#3aa56c,color:#eaffef
```

### 🐠 Aquarium behaviour

```mermaid
stateDiagram-v2
    [*] --> Swimming
    Swimming --> Swimming: random direction change
    Swimming --> Jumping: occasional splash
    Jumping --> Swimming
    Swimming --> Dragged: pointer down on koi
    Dragged --> Swimming: release
    Swimming --> Following: "Enable cursor follow"
    Following --> Swimming: toggle off
    Swimming --> Centered: "Center koi"
    Centered --> Swimming
```

<img src="assets/divider.svg" width="100%" alt="" />

## 🧰 Tech Stack

| Layer | Technology | Purpose |
| --- | --- | --- |
| 🖥️ Frontend | ![HTML5](https://img.shields.io/badge/-HTML5-E34F26?logo=html5&logoColor=white) ![CSS3](https://img.shields.io/badge/-CSS3-1572B6?logo=css3&logoColor=white) ![JS](https://img.shields.io/badge/-JavaScript-F7DF1E?logo=javascript&logoColor=black) | Single-page aquarium, charts and calendar in plain HTML/CSS/JS (no framework, no bundler) |
| ⚙️ Configuration | `config.js` | Public profile values: username, display name, LinkedIn |
| 🐟 Profile koi | [Git Koi Action](https://github.com/yalongwastaken/git-koi) | Preserves the original Asagi GIF for profile READMEs |
| 🎨 Scale recoloring | Python + Pillow | Recolors only existing body-scale pixels in the original Asagi GIF; no fish is redrawn |
| 🔄 Automation | ![Actions](https://img.shields.io/badge/-GitHub_Actions-2088FF?logo=githubactions&logoColor=white) | Daily koi regeneration (`koi.yml`) and Pages deploys (`pages.yml`) |
| 🚀 Hosting | ![Pages](https://img.shields.io/badge/-GitHub_Pages-222222?logo=githubpages&logoColor=white) | Static hosting, no server or database |
| 📡 Data | GitHub GraphQL + GitHub REST API | Contribution categories, calendar history, public repository language bytes and recent events |
| 🧪 Testing | `unittest` | Offline checks for language coverage, scale tinting, unchanged silhouette and original pixel scale |

<img src="assets/divider.svg" width="100%" alt="" />

## ⚡ Quick Start: Run Locally

> [!TIP]
> There is **no `npm install`** and no build step. Any static file server works.

### Prerequisites

| Tool | Version | Needed for |
| --- | --- | --- |
| Git | any | Cloning the repository |
| Python | 3.8+ | Local static server and asset scripts |
| A modern browser | Chrome, Edge, Firefox or Safari | Viewing the aquarium |

### 1️⃣ Clone the repository

```bash
git clone https://github.com/LoganthP/Koi-Dashboard.git
cd Koi-Dashboard
```

### 2️⃣ Start a local server

```bash
# Python 3 (Windows, macOS, Linux)
python -m http.server 8000

# macOS/Linux, if "python" points to Python 2
python3 -m http.server 8000
```

<details>
<summary>Prefer Node.js? (optional)</summary>

```bash
npx serve .
# or
npx http-server -p 8000
```

</details>

### 3️⃣ Open the aquarium

```text
http://localhost:8000/
```

> [!IMPORTANT]
> Open the page through the server, not by double-clicking `index.html`. Browsers block `fetch()` for `file://` pages, so the koi data and stats would not load.

The aquarium uses `koi/koi-dashboard.gif` and reads `koi/evolution.json`. Run **Actions → Generate koi** to recolor the original `koi/koi.gif` without changing its structure. The original `koi/koi.gif` remains unchanged for your profile README.

### 4️⃣ (Optional) Inspect the GIF prep script

### 4️⃣ (Optional) Run the renderer tests

```bash
pip install Pillow
python -m unittest discover -s scripts -p 'test_*.py'
```

> [!TIP]
> `python scripts/generate_evolution.py --fixture` writes only `koi/evolution-fixture.json`; it does not generate or replace any fish artwork.

<img src="assets/divider.svg" width="100%" alt="" />

## 🚀 Deploy Your Own Aquarium

```mermaid
flowchart LR
    A[1. Fork or create<br/>public repo] --> B[2. Edit config.js]
    B --> C[3. Allow Actions<br/>read & write]
    C --> D[4. Run Generate koi]
    D --> E[5. Pages source:<br/>GitHub Actions]
    E --> F[6. Visit your<br/>github.io URL 🎉]
    style F fill:#3a2418,stroke:#ff8a4c,color:#fff3ea
```

1. **Create the repository.** Use a **public** repository; the recommended name is `Koi-Dashboard`. Forking works too.
2. **Personalize.** Update [`config.js`](config.js) with your GitHub username (see [Configuration](#-configuration)), and edit any headings in `index.html` if you like.
3. **Allow workflows.** Go to **Settings → Actions → General**. Allow actions to run and, under **Workflow permissions**, choose **Read and write permissions** so the koi workflow can commit its GIFs.
4. **Generate the koi.** Open **Actions → Generate koi → Run workflow**. This refreshes the original profile GIF, the exact-language-color dashboard GIF and the matching sanitized `koi/evolution.json`. The workflow tests the renderer before generating production assets.
5. **Enable Pages.** In **Settings → Pages → Build and deployment**, choose **Source: GitHub Actions**. Don't use "Deploy from a branch" as well.
6. **Visit your site** once **Deploy GitHub Pages** succeeds:

```text
https://YOUR_USERNAME.github.io/YOUR_REPOSITORY/
```

<details>
<summary>⚡ Prefer the GitHub CLI?</summary>

```bash
# Fork and clone
gh repo fork LoganthP/Koi-Dashboard --clone
cd Koi-Dashboard

# Edit config.js, then push
git add config.js
git commit -m "chore: personalize koi dashboard"
git push

# Trigger the workflows
gh workflow run "Generate koi"
gh run watch
gh workflow run "Deploy GitHub Pages"
```

Enabling Pages (step 5) still has to be done once in **Settings → Pages**.

</details>

### ⏰ Workflow schedule

| Workflow | File | Runs when |
| --- | --- | --- |
| 🐟 Generate koi | `.github/workflows/koi.yml` | Daily at **00:20 UTC** (5:50 AM IST), manual run, or when the workflow or prep script changes |
| 🚀 Deploy GitHub Pages | `.github/workflows/pages.yml` | Push to `main`, manual run, or after **Generate koi** completes successfully |

> [!NOTE]
> GitHub may delay scheduled runs, and it pauses schedules in repositories with no activity for a long time. Run the workflow manually whenever you want a fresh koi.

**Existing repository?** Copy the files into it and commit, rather than creating a new repository, to keep your issues, pull requests and history.

<img src="assets/divider.svg" width="100%" alt="" />

## 🛠️ Configuration

All public settings live in [`config.js`](config.js):

```js
// Edit this file to customize the public dashboard. Never add API tokens here.
window.KOI_CONFIG = {
  username: 'YOUR_GITHUB_USERNAME',
  displayName: 'Your Name',
  linkedin: 'https://www.linkedin.com/in/YOUR_HANDLE/' // or ''
};
```

| Key | Example | Used for |
| --- | --- | --- |
| `username` | `LoganthP` | Events, repositories, languages and contribution calendar |
| `displayName` | `Loganth` | Page title and headings |
| `linkedin` | profile URL or `''` | LinkedIn link in the dashboard |

> [!CAUTION]
> The koi workflow recolors only existing scale pixels in the original Asagi fish for the **repository owner**. Keep `username` the same as the repo owner, or change the `login:` input in `.github/workflows/koi.yml`. Never put tokens in `config.js`; it is served publicly.

<img src="assets/divider.svg" width="100%" alt="" />

## 🎮 Using the Aquarium

| Control | What it does |
| --- | --- |
| 🖱️ Drag the koi | Pick it up and move it anywhere in the tank |
| 🎯 **Enable cursor follow** | The koi chases your pointer |
| 🎯 **Center koi** | Brings the koi back to the middle |
| 🔄 **Refresh activity** | Fetches the latest public events and repositories again |
| 🎨 Theme selector | Classic · Arctic · Neon · Sunset |
| 📏 Zoom slider | Scale the koi from 65% to 135% |
| 🖱️ Hover the koi | Shows every detected language, its exact colour and byte share |

<img src="assets/divider.svg" width="100%" alt="" />

## 🪪 Embed in Your Profile README

```html
<p align="center">
  <a href="https://YOUR_USERNAME.github.io/Koi-Dashboard/">
    <img src="https://raw.githubusercontent.com/YOUR_USERNAME/Koi-Dashboard/main/koi/koi.gif" width="256" alt="My GitHub Koi" />
  </a>
</p>
<p align="center"><a href="https://YOUR_USERNAME.github.io/Koi-Dashboard/">🌊 Explore my interactive Koi aquarium</a></p>
```

> [!NOTE]
> GitHub READMEs can't run JavaScript. Dragging, autonomous swimming and the statistics work on GitHub Pages; the README shows the animated GIF.

<img src="assets/divider.svg" width="100%" alt="" />

## 📁 Repository Layout

```text
Koi-Dashboard/
├── .github/workflows/
│   ├── koi.yml                     # Generate the original koi GIF daily
│   └── pages.yml                   # Publish the static site on GitHub Pages
├── assets/                         # README banner, divider and pipeline SVGs
├── docs/
│   ├── SETUP.md                    # Deployment and customization guide
│   └── ACCESSIBILITY.md            # Accessibility notes
├── koi/
│   ├── koi.gif                     # Original Git Koi animation (profile READMEs)
│   ├── koi-dashboard.gif           # Original Asagi animation with recolored body scales
│   └── evolution.json              # Sanitized language bytes + contribution categories
├── scripts/
│   ├── generate_evolution.py       # Collects complete GitHub language/contribution data
│   ├── prepare-dashboard-koi.py    # Recolors only existing scales in the original GIF
│   └── test_evolution.py           # Data, scale-color and silhouette-preservation tests
├── config.js                       # Public profile configuration
├── index.html                      # Aquarium, contribution data and charts
├── EVOLUTION-UPGRADE.md            # Data coverage and renderer architecture
├── CONTRIBUTING.md
├── SECURITY.md
├── THIRD_PARTY.md
├── LICENSE
└── README.md
```

<img src="assets/divider.svg" width="100%" alt="" />

## 📡 Data Sources & Limitations

| Area | Source | Important note |
| --- | --- | --- |
| 🐟 Profile koi | [Git Koi Action](https://github.com/yalongwastaken/git-koi) | Original Asagi GIF retained separately for the profile README |
| 🟩 Contributions | [Public contributions API](https://github.com/jogruber/github-contributions-api) | Third-party service; may be delayed, cached or unavailable |
| 📈 Events & insights | [GitHub Events REST API](https://docs.github.com/en/rest/activity/events) | Public events only, up to the latest 100; not complete contribution totals |
| 🎨 Language scales | GitHub GraphQL language metadata | Every detected language keeps its own Linguist colour; scale shares are weighted by code bytes |
| 💻 Languages | GitHub GraphQL repository language connections | All public repositories owned by the account, including forks and archived repositories; private repository code is excluded |

The contribution summary and category breakdown come from the workflow's GitHub GraphQL snapshot. The calendar's day-by-day visualization still uses the public jogruber feed and may be delayed or unavailable. Recent event metrics are separate because the Events API is not a complete contribution ledger. The time-of-day and weekday charts show **event times, not actual coding hours**. No GitHub token is embedded in the browser; the workflow uses its built-in token server-side.

<img src="assets/divider.svg" width="100%" alt="" />

## 🩺 Troubleshooting

<details>
<summary><b>🐟 The fish is missing</b></summary>

The **Generate koi** workflow hasn't produced `koi/koi.gif`, `koi/koi-dashboard.gif` and `koi/evolution.json` yet, or its commit didn't reach `main`. Run it manually once and check the scale-recoloring step. If the push fails, check **Settings → Actions → General → Workflow permissions** and any branch protection rules.

</details>

<details>
<summary><b>🌐 GitHub Pages shows 404</b></summary>

1. Open **Settings → Pages** and set **Source: GitHub Actions**.
2. Under **Settings → Actions → General**, allow workflows to run.
3. Open **Actions → Deploy GitHub Pages → Run workflow**.
4. Check the URL: the repository name in the path is case-sensitive.

An HTML/ZIP update can't override repository-level Pages settings; Pages must be enabled in the repository.

</details>

<details>
<summary><b>📈 Events or stats are empty</b></summary>

The public Events API only covers recent public history and may be rate-limited. Use **Refresh activity**, or check browser DevTools → Network. Missing events don't mean zero contributions.

</details>

<details>
<summary><b>🟩 Contribution calendar unavailable</b></summary>

The third-party contributions service may be down or cached. The aquarium keeps working; try again later.

</details>

<details>
<summary><b>🖥️ Blank stats when running locally</b></summary>

You probably opened `index.html` directly. Start a server with `python -m http.server 8000` and use `http://localhost:8000/`.

</details>

<details>
<summary><b>🍴 Fork shows someone else's koi, or Actions don't run</b></summary>

Actions are disabled on new forks until you enable them in the **Actions** tab. Then run **Generate koi** so the fish is drawn for your account, and update `config.js`.

</details>

<details>
<summary><b>🐢 The koi didn't change after today's commits</b></summary>

Growth follows a gradual curve, so one day may change the fish by less than a pixel. GitHub also caches images; hard-refresh the page or wait for the cache to expire.

</details>

More help: [docs/SETUP.md](docs/SETUP.md)

<img src="assets/divider.svg" width="100%" alt="" />

## 🤝 Contributing

Issues and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) first, and keep the dashboard accessible, lightweight and safe for a public static site.

```bash
git checkout -b feature/my-improvement
python -m http.server 8000   # test locally
git commit -m "feat: describe your change"
git push origin feature/my-improvement
```

<img src="assets/divider.svg" width="100%" alt="" />

## 🙏 Credits & License

- Created by **[Loganth](https://github.com/LoganthP)**.
- Special thanks to **[Anthony Yalong](https://github.com/yalongwastaken)** for [Git Koi](https://github.com/yalongwastaken/git-koi), which generates the original koi.
- See [THIRD_PARTY.md](THIRD_PARTY.md) for dependencies and attribution.

The dashboard code is available under the [MIT License](LICENSE). Upstream components keep their own licence terms.

<div align="center">

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-LoganthP-181717?style=for-the-badge&logo=github)](https://github.com/LoganthP)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Loganth_P-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/loganth-p-158667280/)

<sub>If the koi made you smile, give the repo a ⭐ so it keeps growing 🐟</sub>

</div>
