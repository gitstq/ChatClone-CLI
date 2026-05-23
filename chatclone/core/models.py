"""Core data models for ChatClone-CLI."""

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple
from enum import Enum
import time


class Platform(Enum):
    """Supported chat platforms."""
    WECHAT = "wechat"
    TELEGRAM = "telegram"
    QQ = "qq"
    WHATSAPP = "whatsapp"
    GENERIC = "generic"


@dataclass
class ChatMessage:
    """Represents a single chat message."""
    sender: str
    content: str
    timestamp: Optional[float] = None
    platform: Platform = Platform.GENERIC

    @property
    def word_count(self) -> int:
        """Count words in the message content."""
        return len(self.content.split())

    @property
    def char_count(self) -> int:
        """Count characters in the message content."""
        return len(self.content)


@dataclass
class StyleProfile:
    """Represents a person's writing style profile."""
    # Basic statistics
    total_messages: int = 0
    total_words: int = 0
    total_chars: int = 0
    avg_message_length: float = 0.0
    avg_word_count: float = 0.0

    # Vocabulary metrics
    unique_words: int = 0
    vocabulary_richness: float = 0.0  # unique_words / total_words
    top_words: List[Tuple[str, int]] = field(default_factory=list)

    # Sentence patterns
    avg_sentence_length: float = 0.0
    avg_paragraph_length: float = 0.0
    question_ratio: float = 0.0
    exclamation_ratio: float = 0.0
    ellipsis_ratio: float = 0.0

    # Punctuation habits
    comma_frequency: float = 0.0
    period_frequency: float = 0.0
    emoji_frequency: float = 0.0
    emoji_list: List[str] = field(default_factory=list)

    # Expression patterns
    greeting_words: List[str] = field(default_factory=list)
    farewell_words: List[str] = field(default_factory=list)
    filler_words: List[str] = field(default_factory=list)
    common_phrases: List[Tuple[str, int]] = field(default_factory=list)

    # Tone indicators
    formality_score: float = 0.0  # 0=informal, 1=formal
    sentiment_tendency: float = 0.0  # -1=negative, 0=neutral, 1=positive
    humor_score: float = 0.0  # 0=serious, 1=humorous

    # Time patterns
    active_hours: List[int] = field(default_factory=list)
    avg_response_time: float = 0.0
    message_frequency_by_hour: Dict[int, int] = field(default_factory=dict)

    # Language patterns
    language_mix_ratio: float = 0.0  # ratio of non-primary language words
    code_switch_patterns: List[str] = field(default_factory=list)

    # Structural patterns
    link_frequency: float = 0.0
    mention_frequency: float = 0.0
    hashtag_frequency: float = 0.0
    media_share_frequency: float = 0.0

    def to_dict(self) -> dict:
        """Convert profile to dictionary."""
        return {
            "total_messages": self.total_messages,
            "total_words": self.total_words,
            "total_chars": self.total_chars,
            "avg_message_length": round(self.avg_message_length, 2),
            "avg_word_count": round(self.avg_word_count, 2),
            "unique_words": self.unique_words,
            "vocabulary_richness": round(self.vocabulary_richness, 4),
            "top_words": self.top_words[:20],
            "avg_sentence_length": round(self.avg_sentence_length, 2),
            "question_ratio": round(self.question_ratio, 4),
            "exclamation_ratio": round(self.exclamation_ratio, 4),
            "ellipsis_ratio": round(self.ellipsis_ratio, 4),
            "emoji_frequency": round(self.emoji_frequency, 4),
            "emoji_list": self.emoji_list[:15],
            "greeting_words": self.greeting_words[:10],
            "farewell_words": self.farewell_words[:10],
            "filler_words": self.filler_words[:10],
            "common_phrases": self.common_phrases[:10],
            "formality_score": round(self.formality_score, 2),
            "sentiment_tendency": round(self.sentiment_tendency, 2),
            "humor_score": round(self.humor_score, 2),
            "active_hours": self.active_hours[:5],
            "avg_response_time": round(self.avg_response_time, 2),
            "link_frequency": round(self.link_frequency, 4),
            "mention_frequency": round(self.mention_frequency, 4),
            "hashtag_frequency": round(self.hashtag_frequency, 4),
            "language_mix_ratio": round(self.language_mix_ratio, 4),
        }


@dataclass
class ComparisonResult:
    """Result of comparing two style profiles."""
    similarity_score: float = 0.0  # 0-1, higher = more similar
    differences: List[dict] = field(default_factory=list)
    common_traits: List[str] = field(default_factory=list)
    summary: str = ""


@dataclass
class GeneratedMessage:
    """A generated message in a cloned style."""
    content: str
    style_confidence: float = 0.0
    matched_patterns: List[str] = field(default_factory=list)
