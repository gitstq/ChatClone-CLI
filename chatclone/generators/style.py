"""Text generator - generates text in a cloned writing style."""

import random
import re
from typing import List, Optional, Tuple
from collections import Counter
from ..core.models import ChatMessage, StyleProfile, GeneratedMessage
from ..analyzers.style import StyleAnalyzer


# Response templates organized by tone
RESPONSE_TEMPLATES = {
    "positive": [
        "{emoji} {greeting}！{topic_relevant}真的太{adj}了！{closing}",
        "哈哈{emoji} {topic_relevant}，我觉得特别{adj}！{closing}",
        "{greeting}～{topic_relevant}{emoji} 感觉超{adj}的！{closing}",
        "哇{emoji} {topic_relevant}！真的{adj}！{closing}",
        "{topic_relevant}{emoji} 太{adj}了吧！{closing}",
    ],
    "neutral": [
        "{greeting}，{topic_relevant}，{opinion}",
        "关于{topic_relevant}，我觉得{opinion}",
        "{greeting}～{topic_relevant}，{opinion}",
        "嗯，{topic_relevant}，{opinion}",
        "{topic_relevant}，{opinion}",
    ],
    "question": [
        "{greeting}，{topic_relevant}？{emoji}",
        "对了，{topic_relevant}？想听听你的看法{emoji}",
        "好奇问一下，{topic_relevant}？{emoji}",
        "想问问，{topic_relevant}？{emoji}",
        "突然想到，{topic_relevant}？{emoji}",
    ],
    "enthusiastic": [
        "{emoji}{emoji} {topic_relevant}！太{adj}了！！{closing}",
        "啊啊啊{emoji} {topic_relevant}！简直{adj}到爆炸！{closing}",
        "天哪{emoji} {topic_relevant}！{adj}到不行！{closing}",
        "绝了{emoji} {topic_relevant}！真的{adj}！{closing}",
        "救命{emoji} {topic_relevant}！太{adj}了！{closing}",
    ],
    "thoughtful": [
        "{topic_relevant}...让我想想...",
        "嗯...{topic_relevant}，感觉{opinion}...",
        "关于{topic_relevant}...我觉得{opinion}...",
        "话说{topic_relevant}...{opinion}...",
        "{topic_relevant}...{opinion}...",
    ],
}

# Topic-relevant phrases
TOPIC_PHRASES = {
    "default": [
        "最近的事情", "今天发生的事", "刚想到的",
        "一直在想的", "突然发现的", "之前提到的",
    ],
}

# Adjectives by sentiment
ADJECTIVES = {
    "positive": ["好", "棒", "赞", "厉害", "不错", "优秀", "漂亮", "有趣", "精彩", "完美"],
    "neutral": ["特别", "挺", "比较", "蛮", "还挺", "相当"],
    "negative": ["一般", "有点", "不太", "不够", "差了点"],
}

# Closing phrases
CLOSINGS = {
    "positive": ["开心！", "推荐！", "冲冲冲！", "太棒了！", "期待期待！", "强烈推荐！"],
    "neutral": ["你觉得呢？", "你怎么看？", "有没有同感？", "大家觉得呢？"],
    "enthusiastic": ["啊啊啊！", "太绝了！", "爱了爱了！", "必须安利！", "冲！"],
}

# Greetings
GREETINGS = {
    "casual": ["哈哈", "嘿", "哟", "嗨", "诶"],
    "friendly": ["你好呀", "哈喽", "嗨嗨", "亲", "宝子"],
    "neutral": ["你好", "hi", "hello"],
}


class StyleGenerator:
    """Generate text that mimics a person's writing style."""

    def __init__(self):
        self._analyzer = StyleAnalyzer()
        self._messages: List[ChatMessage] = []
        self._profile: Optional[StyleProfile] = None

    def learn_style(self, messages: List[ChatMessage], target_sender: Optional[str] = None):
        """Learn a writing style from messages."""
        if target_sender:
            self._messages = [m for m in messages if m.sender == target_sender]
        else:
            self._messages = messages

        self._profile = self._analyzer.analyze(self._messages, target_sender)

    def generate(
        self,
        prompt: str = "",
        count: int = 5,
        tone: Optional[str] = None,
    ) -> List[GeneratedMessage]:
        """Generate messages in the learned style.

        Args:
            prompt: Topic or context for generation
            count: Number of messages to generate
            tone: Override tone (positive/neutral/question/enthusiastic/thoughtful)

        Returns:
            List of generated messages
        """
        if not self._profile:
            return []

        results = []
        detected_tone = tone or self._detect_tone()

        for _ in range(count):
            message = self._generate_single(prompt, detected_tone)
            results.append(message)

        return results

    def _detect_tone(self) -> str:
        """Detect the dominant tone from the style profile."""
        if not self._profile:
            return "neutral"

        p = self._profile

        # Score each tone
        scores = {
            "positive": p.sentiment_tendency * 0.5 + p.emoji_frequency * 0.2,
            "neutral": 0.3,
            "question": p.question_ratio * 2.0,
            "enthusiastic": p.exclamation_ratio * 2.0 + p.emoji_frequency * 0.3 + p.humor_score * 0.5,
            "thoughtful": p.ellipsis_ratio * 2.0 + (1 - p.formality_score) * 0.2,
        }

        return max(scores, key=scores.get)

    def _generate_single(self, prompt: str, tone: str) -> GeneratedMessage:
        """Generate a single message."""
        p = self._profile
        if not p:
            return GeneratedMessage(content="", style_confidence=0.0)

        # Select template
        templates = RESPONSE_TEMPLATES.get(tone, RESPONSE_TEMPLATES["neutral"])
        template = random.choice(templates)

        # Build components
        greeting = self._select_greeting()
        emoji = self._select_emoji()
        adj = self._select_adjective()
        closing = self._select_closing(tone)
        topic = prompt if prompt else random.choice(TOPIC_PHRASES["default"])
        opinion = self._generate_opinion(prompt)

        # Fill template
        try:
            content = template.format(
                greeting=greeting,
                emoji=emoji,
                topic_relevant=topic,
                adj=adj,
                closing=closing,
                opinion=opinion,
            )
        except (KeyError, IndexError):
            content = f"{greeting} {topic}"

        # Apply style transformations
        content = self._apply_style_transforms(content)

        # Calculate confidence
        confidence = self._calculate_confidence(tone)

        # Detect matched patterns
        patterns = self._detect_matched_patterns(content)

        return GeneratedMessage(
            content=content,
            style_confidence=confidence,
            matched_patterns=patterns,
        )

    def _select_greeting(self) -> str:
        """Select a greeting based on style profile."""
        p = self._profile
        if not p or not p.greeting_words:
            return ""

        if p.formality_score > 0.6:
            pool = GREETINGS["neutral"]
        elif p.formality_score < 0.3:
            pool = GREETINGS["casual"]
        else:
            pool = GREETINGS["friendly"]

        # Mix learned greetings with pool
        all_greetings = pool + p.greeting_words[:3]
        return random.choice(all_greetings)

    def _select_emoji(self) -> str:
        """Select an emoji based on style profile."""
        p = self._profile
        if not p or not p.emoji_list:
            return ""

        # Higher emoji frequency = more likely to include emoji
        if random.random() < min(p.emoji_frequency, 1.0):
            return random.choice(p.emoji_list)
        return ""

    def _select_adjective(self) -> str:
        """Select an adjective based on sentiment tendency."""
        p = self._profile
        if not p:
            return random.choice(ADJECTIVES["neutral"])

        if p.sentiment_tendency > 0.3:
            pool = ADJECTIVES["positive"]
        elif p.sentiment_tendency < -0.3:
            pool = ADJECTIVES["negative"]
        else:
            pool = ADJECTIVES["neutral"]

        return random.choice(pool)

    def _select_closing(self, tone: str) -> str:
        """Select a closing phrase."""
        p = self._profile
        if not p:
            return ""

        # Only add closing sometimes
        if random.random() > 0.4:
            return ""

        closing_pool = CLOSINGS.get(tone, CLOSINGS["neutral"])
        return random.choice(closing_pool)

    def _generate_opinion(self, prompt: str) -> str:
        """Generate an opinion phrase."""
        p = self._profile
        if not p or not p.common_phrases:
            return "挺不错的"

        # Use common phrases as opinion seeds
        if p.common_phrases and random.random() > 0.5:
            phrase, _ = random.choice(p.common_phrases[:5])
            return phrase

        opinions = [
            "我觉得挺好的", "感觉还不错", "挺有意思的",
            "我觉得可以", "还不错吧", "挺好的呀",
            "感觉很有意思", "我觉得很棒", "挺赞的",
        ]
        return random.choice(opinions)

    def _apply_style_transforms(self, text: str) -> str:
        """Apply style-specific transformations to generated text."""
        p = self._profile
        if not p:
            return text

        # Add filler words based on profile
        if p.filler_words and random.random() > 0.6:
            filler = random.choice(p.filler_words[:5])
            # Insert filler at a natural position
            words = list(text)
            if len(words) > 5:
                pos = random.randint(2, min(8, len(words) - 2))
                text = text[:pos] + filler + text[pos:]

        # Add trailing particles based on formality
        if p.formality_score < 0.4 and random.random() > 0.5:
            particles = ["呀", "呢", "嘛", "～", "~", "哈哈"]
            text += random.choice(particles)

        # Add extra punctuation based on style
        if p.exclamation_ratio > 0.3 and random.random() > 0.5:
            if not text.endswith(("!", "！", "？", "?", "～", "~")):
                text += random.choice(["!", "！", "!!"])

        return text

    def _calculate_confidence(self, tone: str) -> float:
        """Calculate style match confidence."""
        p = self._profile
        if not p:
            return 0.0

        confidence = 0.5  # base confidence

        # More data = higher confidence
        if p.total_messages > 50:
            confidence += 0.2
        elif p.total_messages > 20:
            confidence += 0.1

        # Consistent style = higher confidence
        if p.vocabulary_richness > 0.3:
            confidence += 0.1

        # Rich emoji usage = more distinctive style
        if p.emoji_frequency > 0.5:
            confidence += 0.1

        # Distinctive punctuation = more recognizable
        if p.exclamation_ratio > 0.2 or p.question_ratio > 0.2:
            confidence += 0.1

        return min(confidence, 0.99)

    def _detect_matched_patterns(self, text: str) -> List[str]:
        """Detect which style patterns are matched in generated text."""
        patterns = []
        p = self._profile
        if not p:
            return patterns

        if p.emoji_list and any(e in text for e in p.emoji_list):
            patterns.append("emoji_usage")
        if p.greeting_words and any(g in text for g in p.greeting_words):
            patterns.append("greeting_style")
        if p.filler_words and any(f in text for f in p.filler_words):
            patterns.append("filler_words")
        if p.exclamation_ratio > 0.2 and ("!" in text or "！" in text):
            patterns.append("exclamation_style")
        if p.question_ratio > 0.2 and ("?" in text or "？" in text):
            patterns.append("question_style")
        if p.formality_score < 0.3 and any(c in text for c in ["呀", "呢", "嘛", "～"]):
            patterns.append("casual_particles")

        return patterns
