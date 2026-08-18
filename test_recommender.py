"""
Comprehensive Test Suite for AI-Powered Tech Reel Recommendation Agent.
Validates exact schema compliance, category enums, anti-trap synthesis, and anti-hype filtering.
"""

import unittest
from models import Category, Difficulty, Confidence
from samples import SAMPLE_REELS
from catalog import TECH_REELS_CATALOG
from recommender import TechReelRecommender
from analyzer import ReelAnalyzer


class TestTechReelRecommender(unittest.TestCase):

    def setUp(self):
        self.recommender = TechReelRecommender()

    def test_schema_compliance_all_samples(self):
        """Ensures all 8 sample inputs produce valid, non-empty outputs adhering to schema."""
        self.assertEqual(len(SAMPLE_REELS), 8, "Expected 8 sample reels.")

        valid_categories = {c.value for c in Category}
        valid_difficulties = {d.value for d in Difficulty}
        valid_confidences = {cf.value for cf in Confidence}

        for idx, sample in enumerate(SAMPLE_REELS, 1):
            result = self.recommender.recommend_for_single_reel(sample)

            self.assertTrue(result.current_reel_ref.startswith("["), f"Invalid ref in sample {idx}")
            self.assertTrue(len(result.interest_detected) > 0, f"Empty interest in sample {idx}")
            self.assertTrue(len(result.why_evidence) > 0, f"Empty why_evidence in sample {idx}")
            self.assertTrue(len(result.recommended_tech_reel) > 0, f"Empty recommended reel in sample {idx}")
            self.assertIn(result.category.value, valid_categories, f"Invalid category in sample {idx}")
            self.assertTrue(len(result.why_this_recommendation) > 0, f"Empty why_this_rec in sample {idx}")
            self.assertIn(result.difficulty.value, valid_difficulties, f"Invalid difficulty in sample {idx}")
            self.assertIn(result.confidence.value, valid_confidences, f"Invalid confidence in sample {idx}")

            # Check rendered text contains exact required labels
            formatted = result.format_output()
            self.assertIn("CURRENT REEL:", formatted)
            self.assertIn("INTEREST DETECTED:", formatted)
            self.assertIn("WHY:", formatted)
            self.assertIn("RECOMMENDED TECH REEL:", formatted)
            self.assertIn("CATEGORY:", formatted)
            self.assertIn("WHY THIS RECOMMENDATION:", formatted)
            self.assertIn("DIFFICULTY:", formatted)
            self.assertIn("CONFIDENCE:", formatted)

    def test_built_in_trap_avoidance(self):
        """
        Validates the Built-In Trap:
        A student watching Java meme + SWE lifestyle + interview joke + laptop comparison
        must NOT get a shallow duplicate Java meme or '10 AI tools' hype.
        The system must infer broader Software Engineering / CS Foundations intent.
        """
        trap_session = [
            SAMPLE_REELS[1],  # Java Meme
            SAMPLE_REELS[2],  # SWE Lifestyle
            SAMPLE_REELS[3],  # Interview Joke
            SAMPLE_REELS[4],  # Laptop Comparison
        ]

        inferred = ReelAnalyzer.synthesize_multi_reel_session(trap_session)
        self.assertIsNotNone(inferred.trap_warning)
        self.assertIn("TRAP AVOIDED", inferred.trap_warning)
        self.assertIn("Software Engineering", inferred.cognitive_persona)

        result = self.recommender.recommend_for_multi_reel_session(trap_session)

        # Must not recommend shallow meme or hype reel
        self.assertNotIn("Another Java Semicolon Joke", result.recommended_tech_reel)
        self.assertNotIn("10 AI Tools", result.recommended_tech_reel)

        # Category should be high-signal (DSA / HLD / Career / Systems)
        self.assertIn(result.category, [Category.DSA, Category.HLD, Category.CAREER, Category.JAVA, Category.HARDWARE])

    def test_anti_hype_filter(self):
        """Ensures that hype clickbait reels in catalog are never selected by the recommender."""
        filtered = self.recommender._filter_candidates(TECH_REELS_CATALOG)
        for reel in filtered:
            self.assertFalse(reel.is_hype_clickbait, f"Hype reel {reel.title} was not filtered out!")
            self.assertTrue(reel.is_educational, f"Non-educational reel {reel.title} was not filtered out!")
            self.assertGreaterEqual(reel.signal_to_noise_score, 0.70)


if __name__ == "__main__":
    unittest.main()
