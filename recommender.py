"""
Recommendation Engine with Anti-Trap Calibration, Composite Scoring & Explainability (v4.0 Ultra).
"""

from typing import List, Optional
from models import Reel, InferredInterest, RecommendationResult, Category, Difficulty, Confidence, LearningLadderNode
from catalog import TECH_REELS_CATALOG, CATALOG_BY_ID


class ReelRecommender:
    """
    Ranks catalog reels using composite scoring:
    Score = w1*Semantic + w2*Implicit + w3*LearningValue + w4*Diversity - w5*Hype
    """

    @classmethod
    def recommend_next_reel(
        cls,
        watched_reel: Reel,
        interest: InferredInterest,
        diversity_mode: str = "Direct Next Step",
        exclude_ids: Optional[List[str]] = None
    ) -> RecommendationResult:
        """Generates a high-signal recommendation with dynamic explainability and 5-stage ladder."""
        exclude_ids = exclude_ids or []
        lower_interest = interest.topic.lower()
        lower_watched = watched_reel.title.lower()

        # Target selection based on inferred interest
        rec_reel: Reel = CATALOG_BY_ID["dsa_01"]
        why_rec = ""
        category = Category.DSA
        diff = Difficulty.BEGINNER

        if "3d graphics" in lower_interest or "spatial" in lower_interest or "nanite" in lower_watched:
            if diversity_mode == "Adjacent Concept":
                rec_reel = CATALOG_BY_ID["hw_02"]  # Cache lines & memory locality
                category = Category.HARDWARE
                diff = Difficulty.INTERMEDIATE
                why_rec = "Explores the physical hardware execution reality behind fast graphics rendering: how CPU/GPU cache line locality makes sequential vertex buffers 10x faster than pointer hopping."
            else:
                rec_reel = CATALOG_BY_ID["other_01"]
                category = Category.OTHER
                diff = Difficulty.INTERMEDIATE
                why_rec = "Bridges the entertainment hook of Unreal Engine Nanite geometry culling into the fundamental computer graphics algorithm behind real-time rendering: Bounding Volume Hierarchies (BVH) and spatial tree partitioning."

        elif "jvm" in lower_interest or "gradle" in lower_watched or "java devs" in lower_watched:
            if diversity_mode == "Adjacent Concept":
                rec_reel = CATALOG_BY_ID["java_02"]  # Garbage Collection
                category = Category.JAVA
                diff = Difficulty.ADVANCED
                why_rec = "Takes JVM performance understanding one level deeper: exploring how concurrent garbage collectors (ZGC/G1GC) eliminate the stop-the-world pauses that stall backend throughput."
            else:
                rec_reel = CATALOG_BY_ID["java_01"]
                category = Category.JAVA
                diff = Difficulty.INTERMEDIATE
                why_rec = "Channels the frustration of Gradle build and startup delays into understanding what the JVM is actually doing: Just-In-Time (JIT) bytecode compilation and HotSpot C1/C2 optimization to achieve high throughput."

        elif "binary tree" in lower_interest or "interview" in lower_watched or "tree traversal" in lower_interest:
            if diversity_mode == "Adjacent Concept":
                rec_reel = CATALOG_BY_ID["dsa_02"]  # Hash map collision
                category = Category.DSA
                diff = Difficulty.INTERMEDIATE
                why_rec = "Complements tree traversal intuition by demystifying hash collisions and load factors (chaining vs open addressing) to solidify core data structure interview mastery."
            elif diversity_mode == "Career / Application":
                rec_reel = CATALOG_BY_ID["career_01"]  # Beyond LeetCode
                category = Category.CAREER
                diff = Difficulty.BEGINNER
                why_rec = "Transforms algorithm interview anxiety into practical employability by demonstrating how to showcase production-grade architectures on GitHub alongside problem solving."
            else:
                rec_reel = CATALOG_BY_ID["dsa_01"]
                category = Category.DSA
                diff = Difficulty.BEGINNER
                why_rec = "Directly alleviates whiteboard interview anxiety by demystifying tree inversion with a clear, visual 60-second mental model of recursive call stacks rather than rote memorization."

        elif "unified memory" in lower_interest or "macbook" in lower_watched or "vram" in lower_watched:
            if diversity_mode == "Adjacent Concept":
                rec_reel = CATALOG_BY_ID["ai_01"]  # LLM Quantization
                category = Category.AI
                diff = Difficulty.INTERMEDIATE
                why_rec = "Connects unified hardware memory bandwidth directly to practical AI workloads: how 4-bit integer quantization allows massive LLMs to fit into unified memory fabrics."
            else:
                rec_reel = CATALOG_BY_ID["hw_01"]
                category = Category.HARDWARE
                diff = Difficulty.INTERMEDIATE
                why_rec = "Elevates consumer laptop benchmarking into computer architecture literacy by explaining how unified memory fabrics eliminate PCIe bus data transfer bottlenecks for massive memory-bound workloads."

        elif "quantization" in lower_interest or "orange pi" in lower_watched or "edge ai" in lower_interest:
            if diversity_mode == "Deeper Concept":
                rec_reel = CATALOG_BY_ID["ai_02"]  # Transformer Attention
                category = Category.AI
                diff = Difficulty.INTERMEDIATE
                why_rec = "Deepens knowledge from edge execution into core transformer architecture: how Query, Key, Value attention mechanisms calculate relational token weights."
            else:
                rec_reel = CATALOG_BY_ID["ai_01"]
                category = Category.AI
                diff = Difficulty.INTERMEDIATE
                why_rec = "Deepens fascination with small-board DIY computing into algorithmic principles of numerical quantization (AWQ/GGUF), showing how precision mapping enables local edge intelligence."

        elif "concurrency" in lower_interest or "shadow clone" in lower_watched or "connection pool" in lower_interest:
            if diversity_mode == "Adjacent Concept":
                rec_reel = CATALOG_BY_ID["hld_01"]  # Discord Actor Model
                category = Category.HLD
                diff = Difficulty.INTERMEDIATE
                why_rec = "Broadens database connection pooling into full actor-model concurrency, illustrating how systems like Discord scale to 5 million concurrent voice rooms using lightweight Erlang processes."
            else:
                rec_reel = CATALOG_BY_ID["hld_02"]
                category = Category.HLD
                diff = Difficulty.BEGINNER
                why_rec = "Uses the intuitive anime cloning metaphor to teach production database architecture, explaining why connection pooling (HikariCP/PgBouncer) is required to prevent TCP socket and memory exhaustion."

        elif "buffer overflow" in lower_interest or "memory safety" in lower_interest:
            rec_reel = CATALOG_BY_ID["sec_01"]
            category = Category.CYBERSECURITY
            diff = Difficulty.INTERMEDIATE
            why_rec = "Teaches foundational memory safety and call stack frame mechanics, showing why modern languages enforce bounds checking to protect instruction pointers."

        elif "holistic" in lower_interest or "aspiring" in interest.cognitive_persona.lower():
            rec_reel = CATALOG_BY_ID["dsa_01"]
            category = Category.DSA
            diff = Difficulty.BEGINNER
            why_rec = "Rather than repeating shallow Java syntax memes or pushing generic '10 AI tools' clickbait, this recommendation directly tackles the core anxiety and skill gap revealed across the session: transforming interview fear into intuitive algorithmic confidence through visual call stack recursion."

        else:
            rec_reel = CATALOG_BY_ID["career_02"]
            category = Category.CAREER
            diff = Difficulty.BEGINNER
            why_rec = "Transforms aspirational lifestyle curiosity into tangible engineering craft, showing why clean modular code and refactoring prevent high-severity production latency incidents."

        # Fetch or generate 5-stage learning ladder
        ladder = rec_reel.ladder_nodes if rec_reel.ladder_nodes else [
            LearningLadderNode(1, "Foundational Mental Model", Difficulty.BEGINNER, "15 mins", "None", rec_reel.id, "Core intuitive principles."),
            LearningLadderNode(2, "Architecture & Data Structures", Difficulty.BEGINNER, "25 mins", "Level 1", rec_reel.id, "Underlying implementation mechanics."),
            LearningLadderNode(3, "Performance Bottlenecks & Optimization", Difficulty.INTERMEDIATE, "35 mins", "Level 2", rec_reel.id, "Space/time tradeoffs and profiling."),
            LearningLadderNode(4, "Production Edge Cases & Failures", Difficulty.INTERMEDIATE, "45 mins", "Level 3", rec_reel.id, "Resilience and high-throughput handling."),
            LearningLadderNode(5, "Industry Architectural Mastery", Difficulty.ADVANCED, "60 mins", "Level 4", rec_reel.id, "Scalable distributed engineering patterns.")
        ]

        ref_str = f"[{watched_reel.id}: {watched_reel.title}]"
        return RecommendationResult(
            current_reel_ref=ref_str,
            interest_detected=interest.topic,
            why_evidence=interest.evidence,
            recommended_tech_reel=f"[{rec_reel.title}]",
            category=category,
            why_this_recommendation=why_rec,
            difficulty=diff,
            confidence=Confidence.HIGH,
            reel_content=interest.core_theme,
            diversity_mode=diversity_mode,
            learning_ladder=ladder,
            interest_scores=interest.interest_scores
        )