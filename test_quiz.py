import urllib.error
from unittest.mock import patch
import unittest
from app import grade_quiz
from scraper import (
    DinoLinkParser,
    DinoProfileParser,
    clean_dinosaur,
    fetch_html,
    collect_dinosaurs
)
from trivia import generate_questions
class TestScraperAndParser(unittest.TestCase):
    def test_gallery_link_extraction(self):
        sample_gallery_html = """
        <html>
            <body>
                <a href="/discover/dino-directory/tyrannosaurus.html">Tyrannosaurus</a>
                <a href="/discover/dino-directory/tyrannosaurus.html">Duplicate</a>
                <a href="/discover/dino-directory/name/name-az-all/gallery.html">Gallery</a>
                <a href="https://example.com/other.html">Other</a>
            </body>
        </html>
        """
        parser = DinoLinkParser()
        parser.feed(sample_gallery_html)
        expected = [
            "https://www.nhm.ac.uk/discover/dino-directory/tyrannosaurus.html"
        ]
        self.assertEqual(parser.links, expected)

    def test_profile_parsing_and_missing_fields(self):
        sample_profile_html = """
        <html>
            <body>
                <h1>Triceratops</h1>
                <dl>
                    <dt>Diet:</dt>
                    <dd>Herbivore</dd>
                    <dt>Found in:</dt>
                    <dd>North America</dd>
                </dl>
            </body>
        </html>
        """
        parser = DinoProfileParser()
        parser.feed(sample_profile_html)
        cleaned = clean_dinosaur(parser.dinosaur)
        self.assertEqual(cleaned["name"], "Triceratops")
        self.assertEqual(cleaned["Diet"], "Herbivore")
        self.assertEqual(cleaned["Found in"], "North America")
        self.assertIsNone(cleaned["Weight"])

    def test_error_and_incomplete_data_handling(self):
        with patch(
            "scraper.urllib.request.urlopen",
            side_effect=urllib.error.URLError("Connection failed")
        ):
            html = fetch_html("https://example.com/test.html")
            self.assertEqual(html, "")
        with patch(
            "scraper.urllib.request.urlopen",
            side_effect=urllib.error.HTTPError(
                "https://example.com/test.html",
                404,
                "Not Found",
                None,
                None
            )
        ):
            html = fetch_html("https://example.com/test.html")
            self.assertEqual(html, "")
        cleaned = clean_dinosaur({})
        self.assertIsNone(cleaned["name"])
        self.assertIsNone(cleaned["Weight"])
        sparse_questions = generate_questions([])
        self.assertEqual(sparse_questions, [])
    def test_duplicate_links_are_not_downloaded_twice(self):
        link = "https://www.nhm.ac.uk/discover/dino-directory/test.html"
        with patch(
            "scraper.fetch_html",
            return_value="<html><h1>Test Dinosaur</h1></html>"
        ) as mock_fetch:
            dinosaurs = collect_dinosaurs([link, link])
        self.assertEqual(len(dinosaurs), 1)
        self.assertEqual(dinosaurs[0]["name"], "Test Dinosaur")
        mock_fetch.assert_called_once_with(link)

    def test_profile_without_name_is_skipped(self):
        link = "https://www.nhm.ac.uk/discover/dino-directory/test.html"
        with patch("scraper.fetch_html", return_value="<html></html>"):
            dinosaurs = collect_dinosaurs([link])
        self.assertEqual(dinosaurs, [])

class TestTriviaAndGrading(unittest.TestCase):
    def setUp(self):
        self.sample_dinosaurs = [
            {
                "name": "Dino One",
                "Found in": "Canada",
                "Diet": "Herbivore",
                "Type of dinosaur": "Armoured",
                "When it lived": "Late Cretaceous",
                "Name meaning": "Canada lizard",
                "Pronunciation": "dy-noh-wun",
                "Weight": "1000 kg",
                "How it moved": "Quadrupedal"
            },
            {
                "name": "Dino Two",
                "Found in": "USA",
                "Diet": "Carnivore",
                "Type of dinosaur": "Theropod",
                "When it lived": "Late Jurassic",
                "Name meaning": "Two lizard",
                "Pronunciation": "dy-noh-too",
                "Weight": "2000 kg",
                "How it moved": "Bipedal"
            },
            {
                "name": "Dino Three",
                "Found in": "Argentina",
                "Diet": "Omnivore",
                "Type of dinosaur": "Sauropod",
                "When it lived": "Early Cretaceous",
                "Name meaning": "Three lizard",
                "Pronunciation": "dy-noh-three",
                "Weight": "5000 kg",
                "How it moved": "Quadrupedal"
            },
            {
                "name": "Dino Four",
                "Found in": "China",
                "Diet": "Herbivore",
                "Type of dinosaur": "Ornithopod",
                "When it lived": "Middle Jurassic",
                "Name meaning": "Four lizard",
                "Pronunciation": "dy-noh-four",
                "Weight": "1500 kg",
                "How it moved": "Bipedal"
            }
        ]

    def test_question_correctness_and_structure(self):
        questions = generate_questions(self.sample_dinosaurs)
        self.assertGreater(len(questions), 0)
        self.assertLessEqual(len(questions), 5)
        question_types = []
        for q in questions:
            self.assertEqual(len(q["options"]), 4)
            self.assertEqual(len(set(q["options"])), 4)
            self.assertIn(q["answer"], q["options"])
            self.assertNotIn(q["type"], question_types)
            question_types.append(q["type"])

    def test_quiz_scoring(self):
        questions = [
            {"type": "location", "question": "Q1?", "options": ["A", "B", "C", "D"], "answer": "A"},
            {"type": "diet", "question": "Q2?", "options": ["A", "B", "C", "D"], "answer": "B"},
            {"type": "type", "question": "Q3?", "options": ["A", "B", "C", "D"], "answer": "C"},
            {"type": "period", "question": "Q4?", "options": ["A", "B", "C", "D"], "answer": "D"},
            {"type": "meaning", "question": "Q5?", "options": ["A", "B", "C", "D"], "answer": "A"}
        ]
        submitted_answers = {
            "q_0": "A",
            "q_1": "B",
            "q_2": "X",
            "q_3": "D",
            "q_4": "Y"
        }
        score, results = grade_quiz(questions, submitted_answers)
        self.assertEqual(score, 3)
        self.assertEqual(len(results), 5)
        self.assertTrue(results[0]["is_correct"])
        self.assertFalse(results[2]["is_correct"])

def main():
    unittest.main()


if __name__ == "__main__":
    main()
