"""Tests of the page builder. Run: python -m unittest discover tests"""

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

import build
import card

TOPICS = build.load_topics()


class BuildTest(unittest.TestCase):
    def setUp(self):
        self.topics = copy.deepcopy(TOPICS)
        self.paper = self.topics[0]["papers"][0]

    def test_pages_are_up_to_date(self):
        for language, name in build.PAGES.items():
            self.assertEqual((ROOT / name).read_text(encoding="utf-8"), build.build_page(TOPICS, language))

    def test_second_paper_of_a_topic_adds_one_row_and_one_foldout(self):
        self.topics[0]["papers"].append({**self.paper, "repository": "another"})
        for language in build.PAGES:
            section = build.topic_section(self.topics[0], language)
            self.assertEqual(section.count("|---"), 6)
            self.assertEqual(section.count("| **["), 2)
            self.assertEqual(section.count("<details>"), 2)

    def test_code_has_its_own_column_with_a_link_to_the_repository(self):
        link = f"**[{self.paper['repository']}](https://github.com/tryumanshow/{self.paper['repository']})**"
        for language in build.PAGES:
            self.assertTrue(build.table_row(self.paper, language).startswith(f"| {link} | ["))
            self.assertIn(self.paper["repository"], build.foldout(self.paper, language))

    def test_missing_mismatch_is_refused(self):
        self.paper["ko"]["mismatch"] = " "
        with self.assertRaisesRegex(ValueError, "'mismatch' is empty in 'ko'"):
            build.check_paper(self.paper)

    def test_long_table_cell_is_refused(self):
        self.paper["en"]["gap"] = "x" * (build.LONGEST_GAP + 1)
        with self.assertRaisesRegex(ValueError, "longer than"):
            build.check_paper(self.paper)

    def test_card_and_its_text_name_no_topic(self):
        svg = card.card_svg()
        self.assertIn(card.TITLE, svg)
        self.assertIn(card.AUTHOR, svg)
        for language, name in build.PAGES.items():
            page = build.build_page(TOPICS, language)
            picture = next(line for line in page.splitlines() if line.startswith("!["))
            for topic in TOPICS:
                self.assertNotIn(topic["name"].lower(), (svg + picture).lower(), name)


if __name__ == "__main__":
    unittest.main()
