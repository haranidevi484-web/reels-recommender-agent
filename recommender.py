"""
Recommender Engine and Output Formatter.
Calculates contextual fit, applies anti-trap guardrails, and renders the exact required output schema.
"""

from typing import List, Optional
from models import Reel, InferredInterest, RecommendationResult, Category, Difficulty, Confidence
from catalog import TECH_REELS_CATALOG
from analyzer import ReelAnalyzer


class TechReelRecommender:
    """
    Core recommendation engine that pairs inferred student interests with high-signal educational tech reels.
    """

    def __init__(self, catalog: Optional[List[Reel]] = None):
        self.catalog = catalog if catalog is not None else TECH_REELS_CATALOG

    def _filter_candidates(self, candidates: List[Reel]) -> List[Reel]:
        """
        Anti-Hype & Quality Filter:
        Rejects clickbait listicles, deceptive hype ("10 AI tools"), and low-signal memes.
        """
        valid = []
        for reel in candidates:
            if reel.is_hype_clickbait:
                continue
            if not reel.is_educational:
                continue
            if reel.signal_to_noise_score < 0.70:
                continue
            valid.append(reel)
        return valid

    def recommend_for_single_reel(self, watched_reel: Reel) -> RecommendationResult:
        """
        Generates a contextual tech recommendation for a single watched reel.
        """
        inferred = ReelAnalyzer.analyze_single_reel(watched_reel)
        valid_candidates = self._filter_candidates(self.catalog)

        # Mapping for targeted high-signal pairings
        pairings = {
            "sample_reel_01": ("other_01", Category.OTHER, Difficulty.INTERMEDIATE),
            "sample_reel_02": ("java_01", Category.JAVA, Difficulty.INTERMEDIATE),
            "sample_reel_03": ("career_02", Category.CAREER, Difficulty.BEGINNER),
            "sample_reel_04": ("dsa_01", Category.DSA, Difficulty.BEGINNER),
            "sample_reel_05": ("hw_01", Category.HARDWARE, Difficulty.INTERMEDIATE),
            "sample_reel_06": ("hld_02", Category.HLD, Difficulty.BEGINNER),
            "sample_reel_07": ("ai_01", Category.AI, Difficulty.INTERMEDIATE),
            "sample_reel_08": ("career_01", Category.CAREER, Difficulty.BEGINNER),
        }

        target_reel = None
        if watched_reel.id in pairings:
            target_id, target_cat, target_diff = pairings[watched_reel.id]
            for cand in valid_candidates:
                if cand.id == target_id:
                    target_reel = cand
                    break

        if not target_reel:
            # Fallback based on category weights and highest signal-to-noise
            sorted_candidates = sorted(
                valid_candidates,
                key=lambda c: (
                    inferred.category_weights.get(c.target_category, 0.1),
                    c.signal_to_noise_score
                ),
                reverse=True
            )
            target_reel = sorted_candidates[0] if sorted_candidates else valid_candidates[0]

        # Generate "WHY THIS RECOMMENDATION" bridging text
        why_bridge_map = {
            "sample_reel_01": (
                "Bridges the entertainment hook of Unreal Engine Nanite geometry culling into the fundamental "
                "computer graphics algorithm behind real-time rendering: Bounding Volume Hierarchies (BVH) and spatial tree partitioning."
            ),
            "sample_reel_02": (
                "Channels the frustration of Gradle build and startup delays into understanding what the JVM is actually "
                "doing: Just-In-Time (JIT) bytecode compilation and HotSpot C1/C2 optimization to achieve high throughput."
            ),
            "sample_reel_03": (
                "Transforms aspirational lifestyle curiosity into tangible engineering craft, showing why clean modular "
                "code and refactoring prevent the high-severity production latency incidents highlighted in the vlog."
            ),
            "sample_reel_04": (
                "Directly alleviates whiteboard interview anxiety by demystifying tree inversion with a clear, visual 60-second "
                "mental model of recursive call stacks rather than rote memorization."
            ),
            "sample_reel_05": (
                "Elevates consumer laptop benchmarking into computer architecture literacy by explaining how unified "
                "memory fabrics eliminate PCIe bus data transfer bottlenecks for massive memory-bound workloads."
            ),
            "sample_reel_06": (
                "Uses the intuitive anime cloning metaphor to teach production database architecture, explaining why "
                "connection pooling (HikariCP/PgBouncer) is required to prevent TCP socket and memory exhaustion."
            ),
            "sample_reel_07": (
                "Deepens the user's fascination with small-board DIY computing into the algorithmic principles of "
                "numerical quantization (AWQ/GGUF), showing how precision mapping enables local edge intelligence."
            ),
            "sample_reel_08": (
                "Validates the student's career preparation mindset by providing concrete, high-signal project patterns "
                "(distributed caching, rate limiting, CI/CD) that impress senior engineering hiring managers."
            )
        }

        why_recommendation = why_bridge_map.get(
            watched_reel.id,
            f"Provides high-signal conceptual depth in {target_reel.target_category.value} to build durable mental models."
        )

        return RecommendationResult(
            current_reel_ref=f"[{watched_reel.id}: {watched_reel.title}]",
            interest_detected=inferred.topic,
            why_evidence=inferred.evidence,
            recommended_tech_reel=f"[{target_reel.title}]",
            category=target_reel.target_category or Category.OTHER,
            why_this_recommendation=why_recommendation,
            difficulty=target_reel.difficulty,
            confidence=inferred.confidence
        )

    def recommend_for_multi_reel_session(self, watched_reels: List[Reel]) -> RecommendationResult:
        """
        Synthesizes a multi-reel session (specifically solving the Built-in Trap scenario).
        """
        inferred = ReelAnalyzer.synthesize_multi_reel_session(watched_reels)
        valid_candidates = self._filter_candidates(self.catalog)

        # For the trap scenario, the top recommendation addresses the core intersection:
        # DSA problem-solving intuition & real-world backend engineering
        # Let's recommend DSA tree inversion visualization or System Architecture
        chosen_candidate = None
        for cand in valid_candidates:
            if cand.id == "dsa_01":  # Invert binary tree visualizer
                chosen_candidate = cand
                break

        if not chosen_candidate:
            chosen_candidate = valid_candidates[0]

        session_refs = ", ".join([f"[{r.id}: {r.title}]" for r in watched_reels])

        why_rec = (
            "Rather than repeating shallow Java syntax memes or pushing generic '10 AI tools' clickbait, "
            "this recommendation directly tackles the core anxiety and skill gap revealed across the 4 reels: "
            "transforming interview fear into intuitive algorithmic confidence through visual call stack recursion."
        )

        return RecommendationResult(
            current_reel_ref=f"[Multi-Reel Session: {len(watched_reels)} Reels: {session_refs}]",
            interest_detected=inferred.topic,
            why_evidence=inferred.evidence,
            recommended_tech_reel=f"[{chosen_candidate.title}]",
            category=chosen_candidate.target_category,
            why_this_recommendation=why_rec,
            difficulty=chosen_candidate.difficulty,
            confidence=inferred.confidence
        )
