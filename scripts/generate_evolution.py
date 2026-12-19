#!/usr/bin/env python3
"""Build a data-driven dashboard koi from GitHub's public GraphQL data.

The upstream Git Koi Action still owns koi/koi.gif for the profile README.
This renderer writes only koi/koi-dashboard.gif and koi/evolution.json.
Every language returned by GitHub is retained and weighted by source bytes.
"""
import colorsys
import datetime as dt
import hashlib
import json
import math
import os
import pathlib
import urllib.request
from collections import Counter

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "koi"
DASHBOARD_GIF = OUT / "koi-dashboard.gif"
EVOLUTION_JSON = OUT / "evolution.json"
FIXTURE_GIF = OUT / "koi-fixture.gif"
FIXTURE_JSON = OUT / "evolution-fixture.json"
USER = os.getenv("KOI_USERNAME", os.getenv("GITHUB_REPOSITORY_OWNER", "LoganthP"))
TOKEN = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
ENDPOINT = "https://api.github.com/graphql"

# GitHub GraphQL supplies the official Linguist colour for most languages.
# These are fallbacks only when GitHub does not publish a colour.
LANG_COLORS = {
    "TypeScript": "#3178c6", "JavaScript": "#f1e05a", "Python": "#3572A5",
    "HTML": "#e34c26", "CSS": "#563d7c", "Rust": "#dea584", "Go": "#00ADD8",
    "Java": "#b07219", "C++": "#f34b7d", "C": "#555555", "C#": "#178600",
    "Ruby": "#701516", "PHP": "#4F5D95", "Kotlin": "#A97BFF",
    "Dart": "#00B4AB", "Swift": "#F05138", "Shell": "#89e051",
    "Jupyter Notebook": "#DA5B0B", "Vue": "#41b883", "SCSS": "#c6538c",
}

CONTRIBUTION_FIELDS = {
    "commits": "totalCommitContributions",
    "issues": "totalIssueContributions",
    "pullRequests": "totalPullRequestContributions",
    "pullRequestReviews": "totalPullRequestReviewContributions",
    "repositories": "totalRepositoryContributions",
}

QUERY = """query ($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    createdAt
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
      totalIssueContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      totalRepositoryContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}"""

# No fork or archived filter: every public repository owned by the account is
# included. Repository and language connections are both fully paginated.
REPOS = """query ($login: String!, $after: String) {
  user(login: $login) {
    repositories(first: 100, after: $after, privacy: PUBLIC, ownerAffiliations: [OWNER]) {
      pageInfo { hasNextPage endCursor }
      nodes {
        isArchived
        isFork
        languages(first: 100, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}"""


def gql(query, variables):
    if not TOKEN:
        raise RuntimeError("GH_TOKEN is required; no fabricated koi data will be generated")
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    request = urllib.request.Request(
        ENDPOINT,
        payload,
        headers={
            "Authorization": "Bearer " + TOKEN,
            "Accept": "application/vnd.github+json",
            "User-Agent": "koi-evolution-dashboard",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=45) as response:
        data = json.load(response)
    if data.get("errors"):
        raise RuntimeError("GitHub GraphQL: " + str(data["errors"])[:800])
    if not data.get("data"):
        raise RuntimeError("GitHub GraphQL returned no data")
    return data["data"]


def generated_language_color(name):
    """Stable, readable fallback for languages without a published Linguist colour."""
    digest = hashlib.sha256(name.encode("utf-8")).digest()
    hue = int.from_bytes(digest[:2], "big") % 360
    saturation = 0.66
    lightness = 0.56
    red, green, blue = colorsys.hls_to_rgb(hue / 360.0, lightness, saturation)
    return "#{:02x}{:02x}{:02x}".format(round(red * 255), round(green * 255), round(blue * 255))


def valid_color(value):
    if not isinstance(value, str):
        return False
    value = value[1:] if value.startswith("#") else value
    return len(value) == 6 and all(character in "0123456789abcdefABCDEF" for character in value)


def resolve_language_color(name, official_color):
    if valid_color(official_color):
        return official_color.upper(), "GitHub Linguist"
    fallback = LANG_COLORS.get(name)
    if valid_color(fallback):
        return fallback.upper(), "bundled fallback"
    return generated_language_color(name).upper(), "stable generated fallback"


def collect_contribution_history(now):
    first_year = now.year
    year_start = dt.datetime(first_year, 1, 1, tzinfo=dt.timezone.utc)
    first_response = gql(
        QUERY,
        {"login": USER, "from": year_start.isoformat(), "to": now.isoformat()},
    )
    first_user = first_response.get("user")
    if not first_user:
        raise RuntimeError("GitHub user not found: " + USER)

    created_at = dt.datetime.fromisoformat(first_user["createdAt"].replace("Z", "+00:00"))
    account_year = max(created_at.year, 2008)
    daily_counts = {}
    category_totals = {name: 0 for name in CONTRIBUTION_FIELDS}
    restricted_total = 0

    for year in range(account_year, now.year + 1):
        if year == now.year:
            user = first_user
        else:
            start = dt.datetime(year, 1, 1, tzinfo=dt.timezone.utc)
            end = dt.datetime(year + 1, 1, 1, tzinfo=dt.timezone.utc) - dt.timedelta(seconds=1)
            response = gql(
                QUERY,
                {"login": USER, "from": start.isoformat(), "to": end.isoformat()},
            )
            user = response.get("user")
            if not user:
                raise RuntimeError("GitHub user disappeared while collecting " + str(year))

        collection = user["contributionsCollection"]
        for category, field in CONTRIBUTION_FIELDS.items():
            category_totals[category] += int(collection.get(field, 0) or 0)
        restricted_total += int(collection.get("restrictedContributionsCount", 0) or 0)

        calendar = collection["contributionCalendar"]
        for week in calendar["weeks"]:
            for day in week["contributionDays"]:
                date = day["date"]
                if date[:4] == str(year):
                    count = int(day["contributionCount"])
                    if date in daily_counts and daily_counts[date] != count:
                        raise RuntimeError("Conflicting GitHub contribution count for " + date)
                    daily_counts[date] = count

    if not daily_counts:
        raise RuntimeError("GitHub returned no contribution calendar days")

    total = sum(daily_counts.values())
    category_totals["other"] = max(0, total - sum(category_totals.values()) - restricted_total)
    today = now.date()
    cutoff_365 = (today - dt.timedelta(days=364)).isoformat()
    cutoff_30 = (today - dt.timedelta(days=29)).isoformat()
    cutoff_7 = (today - dt.timedelta(days=6)).isoformat()
    last365 = sum(value for date, value in daily_counts.items() if date >= cutoff_365)
    last30 = sum(value for date, value in daily_counts.items() if date >= cutoff_30)
    last7 = sum(value for date, value in daily_counts.items() if date >= cutoff_7)

    return {
        "lifetimeContributions": total,
        "last365Contributions": last365,
        "last30Contributions": last30,
        "last7Contributions": last7,
        "contributionTypes": category_totals,
        "restrictedContributions": restricted_total,
        "observedOn": max(daily_counts),
        "dateRange": [min(daily_counts), max(daily_counts)],
    }


def collect_repository_languages():
    language_bytes = Counter()
    language_repositories = Counter()
    language_colors = {}
    repository_count = 0
    fork_count = 0
    archived_count = 0
    after = None

    while True:
        response = gql(REPOS, {"login": USER, "after": after})
        user = response.get("user")
        if not user:
            raise RuntimeError("GitHub user not found while collecting repositories")
        connection = user["repositories"]
        repositories = connection["nodes"]
        repository_count += len(repositories)

        for repository in repositories:
            if repository.get("isFork"):
                fork_count += 1
            if repository.get("isArchived"):
                archived_count += 1

            languages_seen = set()
            for edge in repository["languages"]["edges"]:
                language_node = edge["node"]
                name = language_node["name"]
                size = int(edge["size"] or 0)
                if size <= 0:
                    continue
                language_bytes[name] += size
                languages_seen.add(name)
                color = language_node.get("color")
                if valid_color(color):
                    previous = language_colors.get(name)
                    if previous and previous.upper() != color.upper():
                        raise RuntimeError("GitHub returned conflicting colors for " + name)
                    language_colors[name] = color

            for name in languages_seen:
                language_repositories[name] += 1

        page_info = connection["pageInfo"]
        if not page_info["hasNextPage"]:
            break
        next_cursor = page_info.get("endCursor")
        if not next_cursor or next_cursor == after:
            raise RuntimeError("GitHub repository pagination returned an invalid cursor")
        after = next_cursor

    total_bytes = sum(language_bytes.values())
    languages = []
    if total_bytes:
        for name, byte_count in sorted(language_bytes.items(), key=lambda item: (-item[1], item[0].lower())):
            color, color_source = resolve_language_color(name, language_colors.get(name))
            languages.append({
                "name": name,
                "bytes": int(byte_count),
                "fraction": byte_count / total_bytes,
                "repositories": int(language_repositories[name]),
                "color": color,
                "colorSource": color_source,
            })

    return {
        "publicOwnedRepositories": repository_count,
        "forkedRepositories": fork_count,
        "archivedRepositories": archived_count,
        "totalLanguageBytes": total_bytes,
        "languages": languages,
    }


def get_github_stats():
    now = dt.datetime.now(dt.timezone.utc)
    contribution_data = collect_contribution_history(now)
    language_data = collect_repository_languages()
    total = contribution_data["lifetimeContributions"]
    growth = min(1.0, math.log1p(total) / math.log1p(2500)) if total else 0.0
    if total < 50:
        stage = "Young fry"
    elif total < 250:
        stage = "Growing koi"
    elif total < 1000:
        stage = "Strong koi"
    elif total < 2500:
        stage = "Mature koi"
    else:
        stage = "Legend koi"

    return {
        "schemaVersion": 2,
        "username": USER,
        "generatedAt": now.isoformat(),
        "source": "GitHub GraphQL public contribution calendar and public owned-repository language byte counts",
        **contribution_data,
        **language_data,
        "growth": round(growth, 6),
        "stage": stage,
        "trackedLanguages": len(language_data["languages"]),
        "definition": (
            "Every public repository owned by the account is included, including forks and archived repositories. "
            "Language shares use GitHub Linguist byte counts and are repository composition, not per-commit attribution. "
            "Contribution totals use GitHub's lifetime contribution calendar and its commit, issue, pull request, "
            "review and repository-creation categories. Private repository language data is not included."
        ),
    }


def rgb(hex_color):
    value = hex_color.lstrip("#")
    return tuple(int(value[index:index + 2], 16) for index in (0, 2, 4))


def shade(color, amount):
    return tuple(max(0, min(255, round(channel * amount))) for channel in color)


def scale_language_assignments(languages, scale_count):
    """Allocate every language at least one scale when the fish has enough pixels."""
    if not languages or scale_count <= 0:
        return []
    weights = [max(0.0, float(language.get("fraction", 0))) for language in languages]
    total = sum(weights)
    if total <= 0:
        weights = [1.0 / len(languages)] * len(languages)
    else:
        weights = [weight / total for weight in weights]

    original_indices = list(range(len(languages)))
    if scale_count < len(languages):
        selected = sorted(range(len(languages)), key=lambda index: (-weights[index], index))[:scale_count]
        weights = [weights[index] for index in selected]
        original_indices = selected

    # Reserve one scale per language, then apportion the remaining scales by
    # largest remainder. This prevents small-but-real languages disappearing.
    remaining = scale_count - len(languages)
    ideals = [weight * remaining for weight in weights]
    extras = [int(math.floor(value)) for value in ideals]
    left = remaining - sum(extras)
    order = sorted(range(len(extras)), key=lambda index: (-(ideals[index] - extras[index]), index))
    for index in order[:left]:
        extras[index] += 1
    quotas = [1 + value for value in extras]

    # Smooth weighted round-robin interleaves colors across the body rather than
    # drawing large contiguous stripes for each language.
    current = [0] * len(quotas)
    assignments = []
    for _ in range(scale_count):
        for index, quota in enumerate(quotas):
            current[index] += quota
        winner = max(range(len(current)), key=lambda index: (current[index], -index))
        assignments.append(original_indices[winner])
        current[winner] -= scale_count
    return assignments


def render(stats, phase):
    """Draw a transparent, animated koi whose scales use every language color."""
    image = Image.new("RGBA", (280, 190), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image, "RGBA")
    growth = max(0.0, min(1.0, float(stats.get("growth", 0))))
    length = int(94 + 120 * growth)
    thickness = int(21 + 18 * growth)
    center_x = 140 + int(math.sin(phase * 2 * math.pi) * 2)
    center_y = 94 + int(math.sin(phase * 2 * math.pi) * 1.5)
    tail_wave = int(math.sin(phase * 2 * math.pi) * 8)
    x1 = center_x - length // 2
    x2 = center_x + length // 2

    fin_outline = (66, 54, 65, 245)
    fin_color = (226, 112, 91, 238)
    # Tail and paired fins are behind the body.
    draw.polygon(
        [(x1 + 9, center_y), (x1 - 29, center_y - 25 + tail_wave),
         (x1 - 21, center_y + tail_wave), (x1 - 29, center_y + 25 + tail_wave)],
        fill=fin_color, outline=fin_outline,
    )
    draw.polygon(
        [(center_x - 24, center_y - thickness // 2 + 5),
         (center_x - 48, center_y - thickness - 17),
         (center_x + 1, center_y - thickness // 2 + 1)],
        fill=(211, 121, 102, 228), outline=fin_outline,
    )
    draw.polygon(
        [(center_x - 22, center_y + thickness // 2 - 4),
         (center_x - 45, center_y + thickness + 17),
         (center_x + 4, center_y + thickness // 2 - 1)],
        fill=(211, 121, 102, 228), outline=fin_outline,
    )

    # A curved, tapered Asagi-inspired silhouette.
    upper = []
    lower = []
    for step in range(25):
        t = step / 24
        x = x1 + 7 + t * (length - 14)
        taper = 0.18 + 0.82 * math.sin(math.pi * t) ** 0.72
        radius = thickness * taper
        upper.append((round(x), round(center_y - radius)))
        lower.append((round(x), round(center_y + radius)))
    body = upper + list(reversed(lower))
    draw.polygon(body, fill=(178, 198, 207, 255), outline=(31, 56, 73, 255), width=2)

    # Place individual language-colored scales inside the body.
    languages = stats.get("languages") or []
    scale_positions = []
    for x in range(x1 + 16, x2 - 12, 5):
        t = (x - (x1 + 16)) / max(1, length - 28)
        taper = max(0.16, math.sin(math.pi * t) ** 0.62)
        radius = max(3, int((thickness - 5) * taper))
        for y in range(center_y - radius, center_y + radius, 5):
            scale_positions.append((x, y))

    assignments = scale_language_assignments(languages, len(scale_positions))
    for (x, y), language_index in zip(scale_positions, assignments):
        language = languages[language_index]
        base = rgb(language.get("color", "#9da6b8"))
        dark = shade(base, 0.72)
        light = tuple(min(255, round(channel + (255 - channel) * 0.26)) for channel in base)
        draw.rectangle((x, y, x + 3, y + 3), fill=(*base, 250), outline=(*dark, 255))
        draw.point((x, y), fill=(*light, 255))

    # A restrained dorsal sheen keeps the Asagi identity visible between scales.
    draw.line(
        [(x1 + 20, center_y - thickness + 7),
         (center_x, center_y - thickness + 3),
         (x2 - 17, center_y - thickness + 9)],
        fill=(238, 246, 242, 190), width=2,
    )
    draw.arc((x2 - 34, center_y - 13, x2 - 15, center_y + 13), 65, 292,
             fill=(60, 83, 94, 230), width=2)

    # Recent seven-day contribution markers: capped for legibility, never fabricated.
    recent = max(0, int(stats.get("last7Contributions", 0)))
    for index in range(min(12, recent)):
        px = x1 + 22 + index * max(4, (length - 45) // 12)
        peak = center_y - int((thickness - 6) * max(0.25, math.sin(math.pi * (px - x1) / max(1, length))))
        draw.rectangle((px, peak, px + 3, peak + 3), fill=(255, 205, 105, 255))

    # Face, eyes and whiskers.
    draw.ellipse((x2 - 17, center_y - 9, x2 - 13, center_y - 5), fill=(17, 35, 48, 255))
    draw.ellipse((x2 - 17, center_y + 5, x2 - 13, center_y + 9), fill=(17, 35, 48, 255))
    draw.line((x2 - 5, center_y - 2, x2 + 3, center_y - 3), fill=(48, 69, 81, 255), width=2)
    draw.line((x2 - 5, center_y + 2, x2 + 3, center_y + 3), fill=(48, 69, 81, 255), width=2)
    draw.line((x2 - 4, center_y, x2 + 9, center_y - 7), fill=(45, 67, 78, 230), width=1)
    draw.line((x2 - 4, center_y + 2, x2 + 8, center_y + 9), fill=(45, 67, 78, 230), width=1)

    return image.resize((840, 570), Image.Resampling.NEAREST)


def to_gif_frame(rgba):
    """Reserve a dedicated palette index for transparent pixels."""
    alpha = rgba.getchannel("A")
    indexed = rgba.convert("RGB").quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    palette = indexed.getpalette() or []
    palette = (palette + [0] * 768)[:768]
    palette[765:768] = [255, 0, 255]
    indexed.putpalette(palette)
    transparent_mask = alpha.point(lambda value: 255 if value < 128 else 0)
    indexed.paste(255, mask=transparent_mask)
    return indexed


def write_outputs(stats, fixture=False):
    OUT.mkdir(exist_ok=True)
    gif_path = FIXTURE_GIF if fixture else DASHBOARD_GIF
    json_path = FIXTURE_JSON if fixture else EVOLUTION_JSON
    frames = [to_gif_frame(render(stats, index / 12)) for index in range(12)]
    frames[0].save(
        gif_path,
        save_all=True,
        append_images=frames[1:],
        duration=130,
        loop=0,
        optimize=False,
        transparency=255,
        disposal=2,
    )
    json_path.write_text(json.dumps(stats, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        "Generated", gif_path, "from", stats["lifetimeContributions"],
        "contributions and", stats["trackedLanguages"], "languages; original koi.gif was not changed.",
    )


def fixture_stats():
    languages = [
        {"name": "TypeScript", "bytes": 500, "fraction": 0.40, "repositories": 12, "color": "#3178C6", "colorSource": "fixture"},
        {"name": "Python", "bytes": 300, "fraction": 0.24, "repositories": 8, "color": "#3572A5", "colorSource": "fixture"},
        {"name": "JavaScript", "bytes": 220, "fraction": 0.176, "repositories": 6, "color": "#F1E05A", "colorSource": "fixture"},
        {"name": "HTML", "bytes": 120, "fraction": 0.096, "repositories": 4, "color": "#E34C26", "colorSource": "fixture"},
        {"name": "C++", "bytes": 70, "fraction": 0.056, "repositories": 2, "color": "#F34B7D", "colorSource": "fixture"},
        {"name": "Rust", "bytes": 40, "fraction": 0.032, "repositories": 1, "color": "#DEA584", "colorSource": "fixture"},
    ]
    return {
        "schemaVersion": 2,
        "username": USER,
        "generatedAt": "fixture",
        "source": "offline fixture only",
        "lifetimeContributions": 1141,
        "last365Contributions": 640,
        "last30Contributions": 86,
        "last7Contributions": 17,
        "contributionTypes": {
            "commits": 710, "issues": 38, "pullRequests": 56,
            "pullRequestReviews": 21, "repositories": 12,
        },
        "restrictedContributions": 0,
        "observedOn": "fixture",
        "dateRange": ["fixture", "fixture"],
        "publicOwnedRepositories": 46,
        "forkedRepositories": 3,
        "archivedRepositories": 2,
        "totalLanguageBytes": sum(language["bytes"] for language in languages),
        "languages": languages,
        "growth": math.log1p(1141) / math.log1p(2500),
        "stage": "Mature koi",
        "trackedLanguages": len(languages),
        "definition": "Fixture only; never publish this file.",
    }


def main():
    import sys

    if "--fixture" in sys.argv:
        write_outputs(fixture_stats(), fixture=True)
        return
    write_outputs(get_github_stats())


if __name__ == "__main__":
    main()
