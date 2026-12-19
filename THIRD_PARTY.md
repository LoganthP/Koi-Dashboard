# Third-party acknowledgments

This repository provides the **interactive dashboard**. It does **not** include the original `git-koi` Rust generator source.

- **Git Koi** by Anthony Yalong (`yalongwastaken/git-koi`) — MIT license; used through its GitHub Action to generate `koi/koi.gif`. https://github.com/yalongwastaken/git-koi
- **GitHub public REST API** — supplies publicly visible event and repository metadata. https://docs.github.com/en/rest
- **GitHub contributions API** (`jogruber/github-contributions-api`) — third-party public contribution-history service; availability and data freshness are not guaranteed. https://github.com/jogruber/github-contributions-api

The dashboard's MIT license applies to the dashboard code in this repository, not as a claim of authorship over the upstream fish generator, API, or third-party services. Review and preserve any license notices if you later vendor third-party source or distribute additional upstream assets.


### Original koi animation and evolution data

The upstream `yalongwastaken/git-koi` Action generates the original Asagi animation at `koi/koi.gif`. The dashboard uses `scripts/prepare-dashboard-koi.py` to recolor existing scale pixels and create `koi/koi-dashboard.gif`; `scripts/generate_evolution.py` writes the sanitized `koi/evolution.json` data snapshot. The upstream GIF remains unchanged for profile README use.
