"""Offline regression checks for full-coverage language and contribution rendering."""
import datetime as dt
import unittest
from unittest.mock import patch

from PIL import Image

from generate_evolution import (
    CONTRIBUTION_FIELDS,
    QUERY,
    REPOS,
    collect_contribution_history,
    collect_repository_languages,
    generated_language_color,
    get_github_stats,
    resolve_language_color,
    render,
    scale_language_assignments,
)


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

    def test_growth_changes_fish_body_geometry(self):
        tiny = render(example(0, [("Python", "#3572A5")]), 0).convert("RGBA")
        large = render(example(1, [("Python", "#3572A5")]), 0).convert("RGBA")
        small_box = tiny.getchannel("A").getbbox()
        large_box = large.getchannel("A").getbbox()
        self.assertGreater(large_box[2] - large_box[0], small_box[2] - small_box[0])
        self.assertGreater(large_box[3] - large_box[1], small_box[3] - small_box[1])

    def test_every_language_color_is_rendered(self):
        languages = [
            ("TypeScript", "#3178C6"),
            ("Python", "#3572A5"),
            ("JavaScript", "#F1E05A"),
            ("HTML", "#E34C26"),
            ("C++", "#F34B7D"),
            ("Rust", "#DEA584"),
        ]
        image = render(example(0.7, languages), 0).convert("RGB")
        pixels = set(image.getdata())
        for _, color in languages:
            value = tuple(int(color[index:index + 2], 16) for index in (1, 3, 5))
            self.assertIn(value, pixels)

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
