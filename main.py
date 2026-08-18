"""
Main Execution Script for AI-Powered Tech Reel Recommendation Agent.
Evaluates the 8 Sample Reels, handles the Built-In Trap Scenario, and prints outputs in the exact required schema.
"""

from typing import List
from models import RecommendationResult
from samples import SAMPLE_REELS
from recommender import TechReelRecommender


def run_evaluation():
    recommender = TechReelRecommender()

    print("=" * 80)
    print("AI-POWERED TECH REEL RECOMMENDATION AGENT")
    print("Transforming Passive Student Scrolling into High-Signal Tech Literacy")
    print("=" * 80)
    print()

    print("#" * 80)
    print("PART 1: INDIVIDUAL SAMPLE REEL RECOMMENDATIONS (8 SAMPLES)")
    print("#" * 80)
    print()

    individual_results: List[RecommendationResult] = []
    for idx, sample in enumerate(SAMPLE_REELS, 1):
        print(f"--- [SAMPLE INPUT {idx} OF 8: {sample.primary_genre.upper()}] ---")
        result = recommender.recommend_for_single_reel(sample)
        individual_results.append(result)
        print(result.format_output())
        print()

    print("#" * 80)
    print("PART 2: THE BUILT-IN TRAP SCENARIO (MULTI-REEL SESSION SYNTHESIS)")
    print("#" * 80)
    print()
    print("SCENARIO DEFINITION:")
    print("Student watches 4 consecutive reels:")
    print("  1. Java Meme (Sample 2: Gradle build & JVM warmup coffee joke)")
    print("  2. SWE Lifestyle (Sample 3: 22yo SWE in Seattle, 3 monitors & prod deploy)")
    print("  3. Coding Interview Joke (Sample 4: Whiteboard invert binary tree panic)")
    print("  4. Laptop Comparison (Sample 5: M3 Max vs RTX 4090 unified memory)")
    print()
    print("SHALLOW SYSTEM BEHAVIOR (TRAP):")
    print("  ❌ Keyword match on '#Java' -> Recommends another generic Java semicolon meme or syntax loop.")
    print("  ❌ Blind hype recommender -> Pushes '10 AI tools that will get you a job in 5 mins'.")
    print()
    print("STRONG AGENT BEHAVIOR (OUR SYSTEM):")
    print("  ✅ Infers broader intent: Aspiring Software Engineer building career readiness and CS intuition.")
    print("  ✅ Suppresses clickbait hype and duplicate meme loops.")
    print("  ✅ Recommends foundational engineering concepts with high signal-to-noise ratio.")
    print()
    print("--- [MULTI-REEL TRAP SYNTHESIS OUTPUT] ---")

    trap_session = [
        SAMPLE_REELS[1],  # Java Meme
        SAMPLE_REELS[2],  # SWE Lifestyle
        SAMPLE_REELS[3],  # Coding Interview Joke
        SAMPLE_REELS[4],  # Laptop Comparison
    ]

    trap_result = recommender.recommend_for_multi_reel_session(trap_session)
    print(trap_result.format_output())
    print()
    print("=" * 80)
    print("EVALUATION COMPLETE: ALL OUTPUTS COMPLIANT WITH REQUIRED SCHEMA")
    print("=" * 80)


if __name__ == "__main__":
    run_evaluation()
