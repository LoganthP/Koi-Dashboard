"""Offline regression checks for full-coverage language and contribution rendering."""
import datetime as dt
import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw

from generate_evolution import (
    CONTRIBUTION_FIELDS,
    QUERY,
    REPOS,
    collect_contribution_history,
    collect_repository_languages,
    generated_language_color,
    get_github_stats,
    resolve_language_color,
    scale_language_assignments,
)

_PREPARE_PATH = Path(__file__).with_name("prepare-dashboard-koi.py")
_PREPARE_SPEC = importlib.util.spec_from_file_location("prepare_dashboard_koi", _PREPARE_PATH)
prepare_dashboard_koi = importlib.util.module_from_spec(_PREPARE_SPEC)
_PREPARE_SPEC.loader.exec_module(prepare_dashboard_koi)
centered_frame = prepare_dashboard_koi.centered_frame
recolor_scale_pixels = prepare_dashboard_koi.recolor_scale_pixels



def example(growth, languages):
    return {
        "growth": growth,
        "last7Contributions": 8,
        "languages": [
            {
                "name": name,
                "fraction": 1 / len(languages),
                "color": color,
                "bytes": 100,
                "repositories": 1,
            }
            for name, color in languages
        ],
    }


class FishEvolutionTests(unittest.TestCase):
    def test_repository_query_paginates_all_owned_public_repositories_and_languages(self):
        self.assertIn("repositories(first: 100", REPOS)
        self.assertIn("privacy: PUBLIC", REPOS)
        self.assertIn("ownerAffiliations: [OWNER]", REPOS)
        self.assertIn("languages(first: 100", REPOS)
        self.assertNotIn("isFork: false", REPOS)
        self.assertNotIn("isArchived: false", REPOS)

    def test_query_requests_each_contribution_category(self):
        for field in CONTRIBUTION_FIELDS.values():
            self.assertIn(field, QUERY)
        self.assertIn("totalContributions", QUERY)

    def test_scale_recoloring_preserves_original_silhouette_and_fin_pixels(self):
        source = Image.new("RGBA", (320, 320), (0, 0, 0, 0))
        draw = ImageDraw.Draw(source)
        # Synthetic body follows the original Asagi diagonal centerline.
        draw.line((104, 190, 263, 108), fill=(232, 205, 132, 255), width=48)
        draw.line((104, 190, 263, 108), fill=(45, 57, 67, 255), width=2)
        # A fin and an eye are outside the scale mask and must remain untouched.
        draw.polygon([(184, 111), (174, 75), (207, 102)], fill=(238, 91, 61, 255))
        draw.ellipse((258, 103, 264, 109), fill=(15, 22, 30, 255))
        languages = [
            {"name": "TypeScript", "fraction": .40, "color": "#3178C6"},
            {"name": "Python", "fraction": .24, "color": "#3572A5"},
            {"name": "JavaScript", "fraction": .17, "color": "#F1E05A"},
            {"name": "HTML", "fraction": .09, "color": "#E34C26"},
            {"name": "C++", "fraction": .06, "color": "#F34B7D"},
            {"name": "Rust", "fraction": .04, "color": "#DEA584"},
        ]
        result, scale_count = recolor_scale_pixels(source, languages)
        self.assertGreaterEqual(scale_count, len(languages))
        self.assertEqual(source.getchannel("A").tobytes(), result.getchannel("A").tobytes())
        self.assertEqual(source.getpixel((184, 80)), result.getpixel((184, 80)))
        self.assertEqual(source.getpixel((261, 106)), result.getpixel((261, 106)))
        changed = sum(a != b for a, b in zip(source.getdata(), result.getdata()))
        self.assertGreater(changed, 50)

    def test_centering_keeps_the_original_fish_pixel_scale(self):
        source = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
        ImageDraw.Draw(source).line((170, 340, 340, 170), fill=(230, 205, 130, 255), width=42)
        centered = centered_frame(source)
        self.assertEqual(centered.size, (320, 320))
        source_box = source.getchannel("A").getbbox()
        centered_box = centered.getchannel("A").getbbox()
        self.assertEqual(centered_box[2] - centered_box[0], source_box[2] - source_box[0])
        self.assertEqual(centered_box[3] - centered_box[1], source_box[3] - source_box[1])

    def test_scale_allocation_includes_each_language_when_pixels_allow(self):
        languages = [
            {"fraction": 0.97},
            {"fraction": 0.02},
            {"fraction": 0.01},
        ]
        assignments = scale_language_assignments(languages, 120)
        self.assertEqual(len(assignments), 120)
        self.assertEqual(set(assignments), {0, 1, 2})

    def test_scale_allocation_handles_more_languages_than_visible_pixels(self):
        languages = [
            {"fraction": 0.8},
            {"fraction": 0.15},
            {"fraction": 0.05},
        ]
        assignments = scale_language_assignments(languages, 2)
        self.assertEqual(len(assignments), 2)
        self.assertTrue(set(assignments).issubset({0, 1, 2}))
        self.assertIn(0, assignments)

    def test_official_github_color_is_preserved_and_missing_colors_get_fallbacks(self):
        official = resolve_language_color("C#", "#7355dd")
        self.assertEqual(official, ("#7355DD", "GitHub Linguist"))
        fallback = resolve_language_color("UnlistedLanguage", None)
        self.assertEqual(fallback[1], "stable generated fallback")
        self.assertRegex(fallback[0], r"^#[0-9A-F]{6}$")

    def test_unknown_language_gets_stable_valid_color(self):
        first = generated_language_color("AnUnlistedLanguage")
        second = generated_language_color("AnUnlistedLanguage")
        self.assertEqual(first, second)
        self.assertRegex(first, r"^#[0-9a-f]{6}$")

    def test_full_language_and_contribution_data_are_collected(self):
        now = dt.datetime.now(dt.timezone.utc)
        language_names = [f"Language{i}" for i in range(14)]
        edges = [
            {"size": 100 + index, "node": {"name": name, "color": "#123456"}}
            for index, name in enumerate(language_names)
        ]

        def fake_gql(query, variables):
            if query == REPOS:
                return {
                    "user": {
                        "repositories": {
                            "pageInfo": {"hasNextPage": False, "endCursor": None},
                            "nodes": [
                                {"isArchived": False, "isFork": False, "languages": {"edges": edges}},
                                {"isArchived": True, "isFork": True, "languages": {"edges": edges[:2]}},
                            ],
                        }
                    }
                }
            year = now.year
            return {
                "user": {
                    "createdAt": f"{year}-01-01T00:00:00Z",
                    "contributionsCollection": {
                        "totalCommitContributions": 11,
                        "totalIssueContributions": 3,
                        "totalPullRequestContributions": 5,
                        "totalPullRequestReviewContributions": 2,
                        "totalRepositoryContributions": 1,
                        "restrictedContributionsCount": 0,
                        "contributionCalendar": {
                            "totalContributions": 23,
                            "weeks": [{
                                "contributionDays": [{
                                    "date": now.date().isoformat(),
                                    "contributionCount": 23,
                                }]
                            }],
                        },
                    },
                }
            }

        with patch("generate_evolution.gql", side_effect=fake_gql):
            stats = get_github_stats()

        self.assertEqual(stats["publicOwnedRepositories"], 2)
        self.assertEqual(stats["forkedRepositories"], 1)
        self.assertEqual(stats["archivedRepositories"], 1)
        self.assertEqual(stats["trackedLanguages"], 14)
        self.assertEqual({item["name"] for item in stats["languages"]}, set(language_names))
        self.assertEqual(stats["contributionTypes"]["commits"], 11)
        self.assertEqual(stats["contributionTypes"]["issues"], 3)
        self.assertEqual(stats["contributionTypes"]["pullRequests"], 5)
        self.assertEqual(stats["contributionTypes"]["pullRequestReviews"], 2)
        self.assertEqual(stats["contributionTypes"]["repositories"], 1)
        self.assertEqual(stats["lifetimeContributions"], 23)
        self.assertEqual(stats["contributionTypes"]["other"], 1)


if __name__ == "__main__":
    unittest.main()
