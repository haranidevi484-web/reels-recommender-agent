"""
Data models for AI-Powered Tech Reel Recommendation Agent (v4.0 Ultra Suite).
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Dict, Any, Optional


class Category(str, Enum):
    AI = "AI"
    DSA = "DSA"
    JAVA = "Java"
    HLD = "HLD"
    CYBERSECURITY = "Cybersecurity"
    CLOUD = "Cloud"
    HARDWARE = "Hardware"
    CAREER = "Career"
    OTHER = "Other"


class Difficulty(str, Enum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"


class Confidence(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


@dataclass
class LearningLadderNode:
    """Represents one progressive cognitive step in a 5-stage learning ladder."""
    level: int
    concept: str
    difficulty: Difficulty
    estimated_time: str
    prerequisite: str
    catalog_ref_id: Optional[str] = None
    summary: str = ""


@dataclass
class Reel:
    """Represents a watched or candidate short-form video Reel with deep multimodal context."""
    id: str
    title: str
    creator: str
    duration_seconds: int
    primary_genre: str
    transcript: str
    visual_cues: str
    tags: List[str]
    is_educational: bool = False
    signal_to_noise_score: float = 0.8  # 0.0 to 1.0 (higher = more conceptual value)
    is_hype_clickbait: bool = False     # Flags traps like "10 AI tools to get you a job"
    target_category: Optional[Category] = None
    difficulty: Difficulty = Difficulty.BEGINNER
    learning_takeaway: str = ""
    prerequisites: List[str] = field(default_factory=list)
    related_concepts: List[str] = field(default_factory=list)
    learning_value: float = 0.9
    ladder_nodes: List[LearningLadderNode] = field(default_factory=list)


@dataclass
class InterestScore:
    """Individual interest topic with confidence percentage for progress meters."""
    topic: str
    score_percent: int


@dataclass
class InferredInterest:
    """Represents the latent interest and cognitive intent extracted from content."""
    topic: str
    underlying_intent: str
    evidence: str
    broader_domain: str
    cognitive_persona: str
    interest_scores: List[InterestScore] = field(default_factory=list)
    category_weights: Dict[Category, float] = field(default_factory=dict)
    confidence: Confidence = Confidence.HIGH
    trap_warning: Optional[str] = None
    visual_breakdown: str = ""
    audio_breakdown: str = ""
    core_theme: str = ""
    technical_concepts: List[str] = field(default_factory=list)


@dataclass
class RecommendationResult:
    """The strict required output schema matching user specifications with dynamic explainability."""
    current_reel_ref: str
    interest_detected: str
    why_evidence: str
    recommended_tech_reel: str
    category: Category
    why_this_recommendation: str
    difficulty: Difficulty
    confidence: Confidence
    reel_content: str = ""
    diversity_mode: str = "Direct Next Step"  # Direct Next Step, Adjacent Concept, Deeper Concept, Career/Application
    learning_ladder: List[LearningLadderNode] = field(default_factory=list)
    interest_scores: List[InterestScore] = field(default_factory=list)

    def format_output(self) -> str:
        """Renders the exact formatted text required by the prompt."""
        content_line = f"REEL CONTENT: {self.reel_content}\n" if self.reel_content else ""
        return (
            f"CURRENT REEL: {self.current_reel_ref}\n"
            f"{content_line}"
            f"INTEREST DETECTED: {self.interest_detected}\n"
            f"WHY: {self.why_evidence}\n"
            f"RECOMMENDED TECH REEL: {self.recommended_tech_reel}\n"
            f"CATEGORY: {self.category.value}\n"
            f"WHY THIS RECOMMENDATION: {self.why_this_recommendation}\n"
            f"DIFFICULTY: {self.difficulty.value}\n"
            f"CONFIDENCE: {self.confidence.value}"
        )


@dataclass
class EvaluationCase:
    """Labeled benchmark test case comparing Keyword vs Contextual Recommendation."""
    case_id: str
    watched_title: str
    watched_context: str
    keyword_rec: str
    keyword_flaw: str
    contextual_rec: str
    contextual_why: str
    context_relevance_keyword: float  # 0.0 to 1.0
    context_relevance_ai: float
    learning_relevance_keyword: float
    learning_relevance_ai: float
    diversity_score_ai: float
    explainability_score_ai: float