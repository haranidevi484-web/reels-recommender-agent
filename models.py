"""
Data models for AI-Powered Tech Reel Recommendation Agent.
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
class Reel:
    """Represents a watched or candidate short-form video Reel."""
    id: str
    title: str
    creator: str
    duration_seconds: int
    primary_genre: str
    transcript: str
    visual_cues: str
    tags: List[str]
    is_educational: bool = False
    signal_to_noise_score: float = 0.8  # 0.0 to 1.0 (higher = more educational/conceptual value)
    is_hype_clickbait: bool = False     # Flags traps like "10 AI tools to get you a job"
    target_category: Optional[Category] = None
    difficulty: Difficulty = Difficulty.BEGINNER
    learning_takeaway: str = ""


@dataclass
class InferredInterest:
    """Represents the latent interest and cognitive intent extracted from content."""
    topic: str
    underlying_intent: str
    evidence: str
    broader_domain: str
    cognitive_persona: str  # e.g., "Aspiring Software Engineer", "Curious Tech Explorer", "Systems Enthusiast"
    category_weights: Dict[Category, float] = field(default_factory=dict)
    confidence: Confidence = Confidence.HIGH
    trap_warning: Optional[str] = None


@dataclass
class RecommendationResult:
    """The strict required output schema matching user specifications."""
    current_reel_ref: str
    interest_detected: str
    why_evidence: str
    recommended_tech_reel: str
    category: Category
    why_this_recommendation: str
    difficulty: Difficulty
    confidence: Confidence
    reel_content: str = ""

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

