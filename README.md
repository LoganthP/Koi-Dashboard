<div align="center">

<img src="assets/banner.svg" width="100%" alt="GitHub Koi Dashboard: a data-driven GitHub portfolio aquarium" />

<a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.demolab.com?font=Inter&weight=600&size=20&duration=3200&pause=900&color=36C5E8&center=true&vCenter=true&multiline=false&width=760&lines=Your+GitHub+activity.+Your+languages.+Your+evolving+koi.+%F0%9F%90%9F;Languages+become+scales.+Contributions+become+growth.;Refreshed+daily+by+GitHub+Actions+%C2%B7+no+server+%C2%B7+no+API+keys" alt="Typing SVG" /></a>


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

[![Live Demo](https://img.shields.io/badge/🌊_Explore-Live_Aquarium-36C5E8?style=for-the-badge)](https://loganthp.github.io/Koi-Dashboard/)
[![Repository](https://img.shields.io/badge/📦_View-Repository-181717?style=for-the-badge)](https://github.com/LoganthP/Koi-Dashboard)
[![Setup Guide](https://img.shields.io/badge/📘_Setup-Guide-FF8A4C?style=for-the-badge)](docs/SETUP.md)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/Vanilla_JS-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-scale_recolouring-3572A5?style=flat-square)
![GraphQL](https://img.shields.io/badge/GitHub_GraphQL_API-E10098?style=flat-square&logo=graphql&logoColor=white)
![GitHub REST API](https://img.shields.io/badge/GitHub_REST_API-181717?style=flat-square&logo=github&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?style=flat-square&logo=githubpages&logoColor=white)
![No Build](https://img.shields.io/badge/npm_install-not_needed-2EA44F?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

![Last commit](https://img.shields.io/github/last-commit/LoganthP/Koi-Dashboard?style=flat-square&color=36C5E8)
![Koi workflow](https://img.shields.io/github/actions/workflow/status/LoganthP/Koi-Dashboard/koi.yml?style=flat-square&label=generate%20koi)
![Pages workflow](https://img.shields.io/github/actions/workflow/status/LoganthP/Koi-Dashboard/pages.yml?style=flat-square&label=pages%20deploy)

</div>

<img src="assets/divider.svg" width="100%" alt="" />

## 📑 Table of Contents

1. [About](#-about)
2. [What Makes It Different](#-what-makes-it-different)
3. [Features](#-features)
4. [How It Works](#-how-it-works)
5. [Architecture](#-architecture)
6. [Tech Stack](#-tech-stack)
7. [Quick Start: Run Locally](#-quick-start-run-locally)
8. [Deploy Your Own Aquarium](#-deploy-your-own-aquarium)
9. [Configuration](#-configuration)
10. [Using the Aquarium](#-using-the-aquarium)
11. [Embed in Your Profile README](#-embed-in-your-profile-readme)
12. [Repository Layout](#-repository-layout)
13. [Data Accuracy & Privacy](#-data-accuracy--privacy)
14. [Troubleshooting](#-troubleshooting)
15. [Contributing](#-contributing)
16. [Credits & License](#-credits--license)

<img src="assets/divider.svg" width="100%" alt="" />

## 🐟 About

**GitHub Koi Dashboard** is an interactive, data-driven GitHub portfolio aquarium. It turns your GitHub activity, programming languages and contribution history into a living, animated koi.

It is a customizable static web app. It combines the original **Asagi** koi from Anthony Yalong's [Git Koi](https://github.com/yalongwastaken/git-koi) with real repository statistics, language distributions, contribution metrics and activity insights.

Unlike an ordinary contribution dashboard, here **the koi itself evolves with your activity**:

- Its body scales take on the GitHub Linguist colours of the languages you write.
- Its size grows with your lifetime contribution count.

A daily GitHub Actions pipeline keeps the aquarium in sync with your public profile.

> [!NOTE]
> The original Asagi artwork is preserved. Its silhouette, proportions, fins, tail, face and frame-by-frame movement are untouched. The workflow only recolours pixels that are already body scales, and growth changes the fish's displayed size. No replacement fish is drawn.

<img src="assets/divider.svg" width="100%" alt="" />

## 💎 What Makes It Different

<div align="center">
<img src="assets/highlights.svg" width="100%" alt="Original Asagi koi, dynamic growth, language pigmentation, daily automation" />
</div>

| | Innovation | What it means |
| --- | --- | --- |
| 📏 | **Contribution-driven growth** | The koi's displayed size follows your lifetime contributions on a logarithmic curve, through five growth stages |
| 🎨 | **Language-coloured scales** | Every language in your public repositories gets its own Linguist colour on the koi's scales, weighted by source-code bytes |
| 🔄 | **Automated daily evolution** | GitHub Actions tests, regenerates and redeploys the koi and its data every day |

### 🐠 Two koi, two jobs

| File | What it is | Where it's used |
| --- | --- | --- |
| `koi/koi.gif` | The original, unmodified Asagi animation from Git Koi | Profile READMEs and the top of this page |
| `koi/koi-dashboard.gif` | The same frames, centered, with body scales recoloured by language | The interactive aquarium |

<img src="assets/divider.svg" width="100%" alt="" />

## ✨ Features

<table>
<tr>
<td width="50%" valign="top">

### 🐟 A. Original Asagi koi aquarium
- Original Git Koi artwork and animation preserved
- Only existing body-scale pixels are recoloured
- Autonomous swimming with random direction changes
- Natural tail movement, occasional jumps and splashes
- Drag-and-drop and optional **cursor-follow** mode
- Fixed **Neon** aquarium palette
- Responsive, mobile-friendly layout

</td>
<td width="50%" valign="top">

### 📈 B. Contribution-based growth
- Lifetime, 365-day, 30-day and 7-day contribution totals
- Current fish size, growth percentage and progress meter
- Current streak, best day and latest contribution days
- Five growth stages:

| Stage | Lifetime contributions |
| --- | --- |
| 🥚 Young fry | under 50 |
| 🐟 Growing koi | 50 – 249 |
| 💪 Strong koi | 250 – 999 |
| 🎏 Mature koi | 1,000 – 2,499 |
| 👑 Legend koi | 2,500 + |

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🎨 C. Language-based scale pigmentation
- Covers every public repository you own, including forks and archived ones
- Official GitHub Linguist colour for each language
- Scale coverage proportional to source-code bytes
- Repository count, percentage and total bytes per language
- Stable fallback colours for languages without an official one
- **Linked highlighting:** hover a spectrum segment or language card to highlight the matching card, segment and fish colour
- Hover the koi for its complete colour key

</td>
<td width="50%" valign="top">

### 🟩 D. Contribution calendar
- GitHub-style heatmap with intensity levels
- Daily counts with scrollable history across previous years
- Year-wise contribution summaries

### 📊 E. Contribution-type analytics
| Type | Shown as |
| --- | --- |
| Commits · Issues · Pull requests | Lifetime count |
| PR reviews · Repositories created | Lifetime count |
| Other contributions | Unclassified total |
| Restricted contributions | Aggregate, when available |

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🧬 F. Activity & Code DNA
One full-width view combining:
- Public event-type distribution (push, PR, repo creation, release)
- Contribution pulse
- Language fingerprint and source-byte distribution
- Repository language statistics

</td>
<td width="50%" valign="top">

### 🕒 G. Productivity insights
- Activity by weekday
- Activity by time of day
- Public event timeline

> Based on public events, **not** actual coding hours.

### ⚙️ H. Automated daily updates
- Scheduled at **00:20 UTC · 05:50 IST**, or run manually
- Tests run before any asset is generated
- Pages redeploys after each successful run

</td>
</tr>
</table>

<img src="assets/divider.svg" width="100%" alt="" />

## 🔄 How It Works

<div align="center">
<img src="assets/pipeline.svg" width="100%" alt="Daily pipeline: test, original koi, collect data, recolour scales, commit assets, deploy Pages" />
</div>

```mermaid
sequenceDiagram
    autonumber
    participant Dev as 🧑‍💻 You
    participant GH as GitHub
    participant T as 🧪 test job
    participant KA as ⚙️ koi job (koi.yml)
    participant PY as 🐍 generate_evolution.py
    participant PC as 🎨 prepare-dashboard-koi.py
    participant PA as 🚀 pages.yml
    participant Site as 🌊 Aquarium

    Dev->>GH: Commits, PRs, issues, reviews
    Note over T,KA: Daily 00:20 UTC (05:50 IST) or manual run
    T->>T: unittest + node --check on dashboard JS
    T-->>KA: Tests passed
    KA->>GH: yalongwastaken/git-koi@v1 (body: asagi)
    GH-->>KA: koi/koi.gif (original)
    KA->>PY: Run with the built-in GITHUB_TOKEN
    PY->>GH: GraphQL: contribution calendar + categories, repo language bytes
    PY-->>KA: koi/evolution.json (aggregates only)
    KA->>PC: --stats koi/evolution.json
    PC-->>KA: koi/koi-dashboard.gif (same frames, recoloured scales)
    KA->>GH: Commit GIFs + evolution.json to main
    GH->>PA: workflow_run (on success)
    PA->>Site: Deploy the static site
    Site-->>Dev: Evolved koi + live stats
```

### 🎨 How your data shapes the koi

```mermaid
flowchart LR
    subgraph Data["📥 Your public GitHub data"]
        L[Language bytes<br/>all owned public repos]
        C[Lifetime contributions]
    end
    subgraph Koi["🐟 Original Asagi koi"]
        P[🎨 Existing scales take<br/>Linguist colours by byte share]
        G[📏 Display size 160 → 400 px<br/>on a log curve]
        S[🏷️ Growth stage<br/>Fry → Legend]
    end
    L --> P
    C --> G
    C --> S

    style Data fill:#0d2c40,stroke:#36c5e8,color:#e8f8ff
    style Koi fill:#3a2418,stroke:#ff8a4c,color:#fff3ea
```

<img src="assets/divider.svg" width="100%" alt="" />

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph Actions["⚙️ GitHub Actions"]
        T1[test job<br/>unittest · JS syntax]
        K1["git-koi v1<br/>original Asagi"]
        K2[generate_evolution.py<br/>GraphQL data]
        K3[prepare-dashboard-koi.py<br/>Pillow scale recolouring]
        P1[pages.yml<br/>Deploy GitHub Pages]
        T1 --> K1 --> K2 --> K3 --> P1
    end

    subgraph Repo["📦 Repository (main)"]
        A1[koi/koi.gif<br/>original, for READMEs]
        A2[koi/koi-dashboard.gif<br/>recoloured scales]
        A3[koi/evolution.json<br/>sanitized aggregates]
        CFG[config.js]
        IDX[index.html]
    end

    subgraph Browser["🌐 Visitor's browser"]
        UI[Aquarium<br/>swim · drag · follow · growth]
        ST[Insights<br/>calendar · types · Code DNA · time]
    end

    subgraph APIs["☁️ Data sources"]
        E1[GitHub GraphQL API<br/>workflow only]
        E2[GitHub REST API<br/>recent public events]
        E3[Contributions feed<br/>daily calendar cells]
    end

    E1 --> K2
    K1 --> A1
    K2 --> A3
    K3 --> A2
    P1 -->|static deploy| Browser
    A2 --> UI
    A3 --> UI & ST
    CFG --> UI & ST
    IDX --> UI & ST
    E2 --> ST
    E3 --> ST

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
| 🖥️ Structure | ![HTML5](https://img.shields.io/badge/-HTML5-E34F26?logo=html5&logoColor=white) | Single-page dashboard |
| 🎨 Styling | ![CSS3](https://img.shields.io/badge/-CSS3-1572B6?logo=css3&logoColor=white) | Neon aquarium and responsive layout |
| ⚡ Interaction | ![JS](https://img.shields.io/badge/-JavaScript-F7DF1E?logo=javascript&logoColor=black) | Swimming, drag/follow, charts, calendar, linked highlighting (no framework, no bundler) |
| 🐍 Data processing | ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white) | Collects GitHub data and writes `evolution.json` |
| 🖼️ Image processing | ![Pillow](https://img.shields.io/badge/-Pillow-3572A5) | Centers GIF frames and recolours existing body scales |
| 🐟 Original koi | [Git Koi Action](https://github.com/yalongwastaken/git-koi) | Generates the Asagi animation |
| 📡 Contribution & language data | ![GraphQL](https://img.shields.io/badge/-GitHub_GraphQL-E10098?logo=graphql&logoColor=white) | Contribution categories, calendar totals, repository language bytes |
| 📈 Event data | ![REST](https://img.shields.io/badge/-GitHub_REST-181717?logo=github&logoColor=white) | Recent public events for insights |
| 🔄 Automation | ![Actions](https://img.shields.io/badge/-GitHub_Actions-2088FF?logo=githubactions&logoColor=white) | Tests, daily generation and deploys |
| 🚀 Hosting | ![Pages](https://img.shields.io/badge/-GitHub_Pages-222222?logo=githubpages&logoColor=white) | Static hosting |
| 🧪 Testing | `unittest` | Data coverage, colour fallbacks, scale allocation and silhouette preservation |

> No Node.js installation, backend server or database is needed to run the site.

<img src="assets/divider.svg" width="100%" alt="" />

## ⚡ Quick Start: Run Locally

> [!TIP]
> There is **no `npm install`** and no build step. Any static file server works.

### Prerequisites

| Tool | Version | Needed for |
| --- | --- | --- |
| Git | any | Cloning the repository |
| Python | 3.8+ | Local server, tests and scripts |
| Pillow | latest | Only for running tests or the image scripts |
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
> Open the page through the server, not by double-clicking `index.html`. Browsers block `fetch()` for `file://` pages, so `koi/evolution.json` and the stats would not load.

The aquarium shows `koi/koi-dashboard.gif` and reads `koi/evolution.json`, both committed by the workflow, so a fresh clone already has live data.

### 4️⃣ (Optional) Run the tests

These are the same checks the workflow runs before generating anything:

```bash
pip install Pillow
python -m unittest discover -s scripts -p 'test_*.py'
```

### 5️⃣ (Optional) Try the scripts offline

```bash
# Writes sample data to koi/evolution-fixture.json only (no network, no fish artwork changed)
python scripts/generate_evolution.py --fixture

# See the recolouring options (--source, --target, --stats)
python scripts/prepare-dashboard-koi.py --help
```

> [!WARNING]
> Delete `koi/evolution-fixture.json` before committing so sample data never reaches your live koi. Generating real data needs a token (`GH_TOKEN`), which only the workflow should use.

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
3. **Allow workflows.** Go to **Settings → Actions → General**. Allow actions to run and, under **Workflow permissions**, choose **Read and write permissions** so the koi workflow can commit its assets.
4. **Generate the koi.** Open **Actions → Generate koi → Run workflow**. It tests the code, then refreshes `koi/koi.gif`, `koi/koi-dashboard.gif` and `koi/evolution.json`.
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

# Generate your koi and watch the run
gh workflow run "Generate koi"
gh run watch
```

Pages deploys automatically after the koi run succeeds. Enabling Pages (step 5) still has to be done once in **Settings → Pages**.

</details>

### ⏰ Workflow triggers

| Workflow | File | Runs when |
| --- | --- | --- |
| 🐟 Generate koi | `.github/workflows/koi.yml` | Daily at **00:20 UTC** (05:50 IST), manual run, or a push that changes the workflow, scripts or `index.html` |
| 🧪 Tests only | `.github/workflows/koi.yml` | Pull requests touching the same files (no assets are generated) |
| 🚀 Deploy GitHub Pages | `.github/workflows/pages.yml` | Push to `main`, manual run, or after **Generate koi** succeeds |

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
| `username` | `LoganthP` | Public events and the contribution calendar in the browser |
| `displayName` | `Loganth` | Page title and headings |
| `linkedin` | profile URL or `''` | LinkedIn link in the dashboard |

> [!CAUTION]
> The workflow builds the koi and `evolution.json` for the **repository owner** (`KOI_USERNAME` and the `login:` input in `koi.yml`). Keep `username` the same as the repository owner so the fish and the stats describe the same account. Never put tokens in `config.js`; it is served publicly.

<img src="assets/divider.svg" width="100%" alt="" />

## 🎮 Using the Aquarium

| Control | What it does |
| --- | --- |
| 🖱️ Drag the koi | Pick it up and move it anywhere in the tank |
| 🎯 **Enable cursor follow** | The koi chases your pointer |
| 🎯 **Center koi** | Brings the koi back to the middle |
| 🔄 **Refresh activity** | Fetches the latest public events again |
| 🖱️ Hover the koi | Shows every language, its colour and byte share |
| 🌈 Hover the spectrum or a language card | Highlights that language across the spectrum, the cards and the fish |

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

> [!TIP]
> Use `koi/koi-dashboard.gif` in place of `koi/koi.gif` if you want the language-coloured fish in your README instead of the original.

GitHub READMEs can't run JavaScript, so dragging, swimming and the statistics work on GitHub Pages only.

<img src="assets/divider.svg" width="100%" alt="" />

## 📁 Repository Layout

```text
Koi-Dashboard/
├── .github/workflows/
│   ├── koi.yml                     # Test, generate koi + data daily, commit assets
│   └── pages.yml                   # Publish the static site on GitHub Pages
├── assets/                         # README banner, highlights, divider and pipeline SVGs
├── docs/
│   ├── SETUP.md                    # Deployment and customization guide
│   └── ACCESSIBILITY.md            # Accessibility notes
├── koi/
│   ├── koi.gif                     # Original Asagi animation (profile READMEs)
│   ├── koi-dashboard.gif           # Same frames, recoloured scales (aquarium)
│   └── evolution.json              # Sanitized language + contribution aggregates
├── scripts/
│   ├── generate_evolution.py       # Collects GitHub data via GraphQL
│   ├── prepare-dashboard-koi.py    # Recolours only existing scales in the original GIF
│   └── test_evolution.py           # Data, colour and silhouette-preservation tests
├── config.js                       # Public profile configuration
├── index.html                      # Aquarium, insights and charts
├── EVOLUTION-UPGRADE.md            # Data coverage and renderer architecture
├── CONTRIBUTING.md
├── SECURITY.md
├── THIRD_PARTY.md
├── LICENSE
└── README.md
```

<img src="assets/divider.svg" width="100%" alt="" />

## 🔐 Data Accuracy & Privacy

| Area | Source | What to know |
| --- | --- | --- |
| 🐟 Original koi | [Git Koi Action](https://github.com/yalongwastaken/git-koi) | Unmodified Asagi animation, kept for profile READMEs |
| 🎨 Language scales | [GitHub GraphQL API](https://docs.github.com/en/graphql) | All public repositories you own, including forks and archived ones; private code is excluded |
| 📏 Growth & contribution types | GitHub GraphQL API | Lifetime totals and categories from the workflow's daily snapshot |
| 🟩 Calendar cells | [Public contributions feed](https://github.com/jogruber/github-contributions-api) | Day-by-day heatmap; third-party, may be delayed or unavailable |
| 📈 Events & insights | [GitHub Events REST API](https://docs.github.com/en/rest/activity/events) | Recent public events only; not a complete contribution record |

1. **Language shares are source-code byte distributions.** They don't claim that a particular commit or contribution was written in that language.
2. **Calendar and events are separate sources.** The calendar counts contributions; the events feed only covers recent public activity, so the two can differ.
3. **Time-of-day and weekday charts show event times,** not actual coding hours.
4. **No token reaches the browser.** The workflow uses its built-in `GITHUB_TOKEN` server-side only.
5. **The published snapshot holds aggregates only:** totals, language names, colours and shares. It has no repository names, IDs or tokens.
6. **Restricted (private) contributions** appear only as a single aggregate count, when GitHub reports one.

<img src="assets/divider.svg" width="100%" alt="" />

## 🩺 Troubleshooting

<details>
<summary><b>🐟 The fish or language colours are missing</b></summary>

The **Generate koi** workflow hasn't committed `koi/koi-dashboard.gif` and `koi/evolution.json` yet. Run it manually and check that the test job, the data step and the recolouring step all passed. If the push fails, check **Settings → Actions → General → Workflow permissions** and any branch protection rules.

</details>

<details>
<summary><b>🧪 The workflow stops at the test job</b></summary>

Run `python -m unittest discover -s scripts -p 'test_*.py'` locally to see the failing test. The job also checks the dashboard's inline JavaScript with `node --check`, so a syntax error in `index.html` will stop it.

</details>

<details>
<summary><b>🌐 GitHub Pages shows 404</b></summary>

1. Open **Settings → Pages** and set **Source: GitHub Actions**.
2. Under **Settings → Actions → General**, allow workflows to run.
3. Open **Actions → Deploy GitHub Pages → Run workflow**.
4. Check the URL: the repository name in the path is case-sensitive.

</details>

<details>
<summary><b>📈 Events or insights are empty</b></summary>

The public Events API only covers recent public history and may be rate-limited. Use **Refresh activity**, or check browser DevTools → Network. Missing events don't mean zero contributions.

</details>

<details>
<summary><b>🟩 Contribution calendar unavailable</b></summary>

The third-party contributions feed may be down or cached. The koi, growth and language data still work because they come from `evolution.json`.

</details>

<details>
<summary><b>🖥️ Blank stats when running locally</b></summary>

You probably opened `index.html` directly. Start a server with `python -m http.server 8000` and use `http://localhost:8000/`.

</details>

<details>
<summary><b>🍴 Fork shows someone else's koi, or Actions don't run</b></summary>

Actions are disabled on new forks until you enable them in the **Actions** tab. Then run **Generate koi** so the fish and data are built for your account, and update `config.js`.

</details>

<details>
<summary><b>🐢 The koi didn't change after today's commits</b></summary>

Growth follows a logarithmic curve, so a single day may change the fish by less than a pixel. GitHub also caches images; hard-refresh the page or wait for the cache to expire.

</details>

More help: [docs/SETUP.md](docs/SETUP.md)

<img src="assets/divider.svg" width="100%" alt="" />

## 🤝 Contributing

Issues and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) first, and keep the dashboard accessible, lightweight and safe for a public static site.

```bash
git checkout -b feature/my-improvement
python -m unittest discover -s scripts -p 'test_*.py'   # run the tests
python -m http.server 8000                              # check it locally
git commit -m "feat: describe your change"
git push origin feature/my-improvement
```

Pull requests that touch the scripts, workflow or `index.html` run the test job automatically.

<img src="assets/divider.svg" width="100%" alt="" />

## 🙏 Credits & License

- Created by **[Loganth](https://github.com/LoganthP)**.
- Special thanks to **[Anthony Yalong](https://github.com/yalongwastaken)** for [Git Koi](https://github.com/yalongwastaken/git-koi), which generates the original Asagi koi.
- See [THIRD_PARTY.md](THIRD_PARTY.md) for dependencies and attribution.

The dashboard code is available under the [MIT License](LICENSE). Upstream components keep their own licence terms.

<div align="center">

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-LoganthP-181717?style=for-the-badge&logo=github)](https://github.com/LoganthP)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Loganth_P-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/loganth-p-158667280/)

<sub>If the koi made you smile, give the repo a ⭐ so it keeps growing 🐟</sub>

</div>
