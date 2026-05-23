"""Style analyzer - extracts writing style features from chat messages."""

import re
import math
from collections import Counter, defaultdict
from typing import List, Dict, Tuple, Optional
from ..core.models import ChatMessage, StyleProfile


# Common emoji patterns
EMOJI_PATTERN = re.compile(
    "["
    "\U0001F600-\U0001F64F"  # emoticons
    "\U0001F300-\U0001F5FF"  # symbols & pictographs
    "\U0001F680-\U0001F6FF"  # transport & map
    "\U0001F1E0-\U0001F1FF"  # flags
    "\U00002702-\U000027B0"
    "\U000024C2-\U0001F251"
    "\U0001f926-\U0001f937"
    "\U00010000-\U0010ffff"
    "\u2640-\u2642"
    "\u2600-\u2B55"
    "\u200d"
    "\u23cf"
    "\u23e9"
    "\u231a"
    "\ufe0f"
    "\u3030"
    "\u200b"
    "]+",
    flags=re.UNICODE,
)

# Chinese character pattern
CHINESE_PATTERN = re.compile(r"[\u4e00-\u9fff]")
# English word pattern
ENGLISH_PATTERN = re.compile(r"[a-zA-Z]+")
# URL pattern
URL_PATTERN = re.compile(r"https?://\S+")
# Mention pattern
MENTION_PATTERN = re.compile(r"@\w+")
# Hashtag pattern
HASHTAG_PATTERN = re.compile(r"#\w+")

# Positive sentiment words (Chinese + English)
POSITIVE_WORDS = {
    "好", "棒", "厉害", "开心", "喜欢", "爱", "赞", "优秀", "漂亮", "不错",
    "哈哈", "嘻嘻", "太好了", "真好", "感动", "期待", "推荐", "绝了", "靠谱",
    "good", "great", "awesome", "nice", "love", "like", "amazing", "wonderful",
    "happy", "excellent", "perfect", "cool", "fantastic", "brilliant",
}

# Negative sentiment words
NEGATIVE_WORDS = {
    "差", "烂", "讨厌", "烦", "难过", "伤心", "失望", "无聊", "累", "困",
    "烦死了", "无语", "崩溃", "受不了", "不行", "垃圾", "坑", "坑爹",
    "bad", "terrible", "awful", "hate", "boring", "sad", "angry", "annoying",
}

# Humor indicators
HUMOR_INDICATORS = {
    "哈哈", "哈哈哈", "哈哈哈哈", "嘻嘻", "呵呵", "233", "666", "笑死",
    "lol", "haha", "lmao", "rofl", "jk", "joking",
}

# Formality markers
FORMAL_WORDS = {
    "您", "请", "谢谢", "感谢", "麻烦", "打扰", "请问", "不好意思",
    "thank", "please", "sorry", "excuse", "regards", "sincerely",
    "would", "could", "may", "perhaps", "therefore", "however",
}

# Informal markers
INFORMAL_WORDS = {
    "哈哈", "呀", "呢", "嘛", "呗", "噢", "嗯嗯", "啊啊", "哦哦",
    "lol", "omg", "btw", "imo", "tbh", "bruh", "yep", "nah",
}

# Greeting patterns
GREETING_WORDS = {
    "你好", "嗨", "早上好", "下午好", "晚上好", "早安", "午安", "晚安",
    "hello", "hi", "hey", "good morning", "good afternoon", "good evening",
    "yo", "sup", "what's up",
}

# Farewell patterns
FAREWELL_WORDS = {
    "再见", "拜拜", "回聊", "先走了", "下次见", "晚安",
    "bye", "goodbye", "see you", "later", "cya", "gtg",
}

# Filler words
FILLER_WORDS = {
    "那个", "就是", "然后", "其实", "说实话", "怎么说呢", "反正",
    "basically", "like", "actually", "honestly", "literally", "kinda",
    "sorta", "you know", "i mean", "well", "so",
}


class StyleAnalyzer:
    """Analyze writing style from chat messages."""

    # Chinese punctuation to split on
    _CHINESE_PUNCT = set("，。！？、；：""''（）【】《》—…·～")

    def __init__(self):
        self._word_freq = Counter()
        self._phrase_freq = Counter()
        self._bigram_freq = Counter()

    @staticmethod
    def _tokenize(text: str) -> list:
        """Tokenize text into words, handling both Chinese and English.

        For Chinese: extract bigrams (2-char sequences) as approximate words.
        For English: split on whitespace.
        """
        tokens = []
        # Remove emojis first
        clean = EMOJI_PATTERN.sub("", text)

        # Extract English words
        english_words = ENGLISH_PATTERN.findall(clean)
        tokens.extend(w.lower() for w in english_words if len(w) > 1)

        # Extract Chinese bigrams (2-char word approximation)
        chinese_chars = CHINESE_PATTERN.findall(clean)
        for i in range(len(chinese_chars) - 1):
            bigram = chinese_chars[i] + chinese_chars[i + 1]
            tokens.append(bigram)

        # Also add single Chinese chars for character-level analysis
        tokens.extend(chinese_chars)

        return tokens

    @staticmethod
    def _count_chinese_words(text: str) -> int:
        """Count Chinese characters as word units."""
        return len(CHINESE_PATTERN.findall(text))

    @staticmethod
    def _count_english_words(text: str) -> int:
        """Count English words."""
        return len(ENGLISH_PATTERN.findall(text))

    def analyze(self, messages: List[ChatMessage], target_sender: Optional[str] = None) -> StyleProfile:
        """Analyze writing style from a list of messages.

        Args:
            messages: List of chat messages
            target_sender: If specified, only analyze messages from this sender

        Returns:
            StyleProfile with extracted style features
        """
        if target_sender:
            messages = [m for m in messages if m.sender == target_sender]

        if not messages:
            return StyleProfile()

        profile = StyleProfile()
        all_text = " ".join(m.content for m in messages)
        all_words = []
        all_emojis = []
        sentence_lengths = []
        paragraph_lengths = []
        question_count = 0
        exclamation_count = 0
        ellipsis_count = 0
        comma_count = 0
        period_count = 0
        link_count = 0
        mention_count = 0
        hashtag_count = 0
        positive_count = 0
        negative_count = 0
        humor_count = 0
        formal_count = 0
        informal_count = 0
        chinese_char_count = 0
        english_word_count = 0
        hour_counter = defaultdict(int)

        self._word_freq.clear()
        self._phrase_freq.clear()
        self._bigram_freq.clear()

        for msg in messages:
            text = msg.content
            words = text.split()
            all_words.extend(words)

            # Count per-message stats
            profile.total_chars += len(text)
            # Use Chinese-aware word counting
            msg_word_count = self._count_chinese_words(text) + self._count_english_words(text)
            profile.total_words += msg_word_count

            # Sentence length
            sentences = re.split(r'[。！？.!?]+', text)
            sentences = [s.strip() for s in sentences if s.strip()]
            for s in sentences:
                slen = len(s)
                if slen > 0:
                    sentence_lengths.append(slen)

            # Paragraph length (message length in chars)
            if text.strip():
                paragraph_lengths.append(len(text.strip()))

            # Punctuation counts
            question_count += text.count("?") + text.count("？")
            exclamation_count += text.count("!") + text.count("！")
            ellipsis_count += text.count("...") + text.count("…") + text.count("。。。")
            comma_count += text.count(",") + text.count("，") + text.count("、")
            period_count += text.count(".") + text.count("。")

            # Links, mentions, hashtags
            link_count += len(URL_PATTERN.findall(text))
            mention_count += len(MENTION_PATTERN.findall(text))
            hashtag_count += len(HASHTAG_PATTERN.findall(text))

            # Emoji extraction
            emojis = EMOJI_PATTERN.findall(text)
            all_emojis.extend(emojis)

            # Language detection
            chinese_char_count += len(CHINESE_PATTERN.findall(text))
            english_word_count += len(ENGLISH_PATTERN.findall(text))

            # Sentiment analysis
            text_lower = text.lower()
            for word in POSITIVE_WORDS:
                if word in text_lower:
                    positive_count += 1
            for word in NEGATIVE_WORDS:
                if word in text_lower:
                    negative_count += 1

            # Humor detection
            for word in HUMOR_INDICATORS:
                if word in text_lower:
                    humor_count += 1

            # Formality detection
            for word in FORMAL_WORDS:
                if word in text_lower:
                    formal_count += 1
            for word in INFORMAL_WORDS:
                if word in text_lower:
                    informal_count += 1

            # Greeting/farewell detection
            for word in GREETING_WORDS:
                if word in text_lower and word not in profile.greeting_words:
                    profile.greeting_words.append(word)
            for word in FAREWELL_WORDS:
                if word in text_lower and word not in profile.farewell_words:
                    profile.farewell_words.append(word)
            for word in FILLER_WORDS:
                if word in text_lower and word not in profile.filler_words:
                    profile.filler_words.append(word)

            # Time pattern
            if msg.timestamp:
                try:
                    from datetime import datetime
                    dt = datetime.fromtimestamp(float(msg.timestamp))
                    hour_counter[dt.hour] += 1
                except (ValueError, OSError, OverflowError):
                    pass

            # Word frequency (Chinese-aware tokenization)
            tokens = self._tokenize(text)
            all_words.extend(tokens)
            cleaned_tokens = [t for t in tokens if len(t) >= 2]
            self._word_freq.update(cleaned_tokens)

            # Bigram frequency (from cleaned tokens)
            for i in range(len(cleaned_tokens) - 1):
                bigram = f"{cleaned_tokens[i]} {cleaned_tokens[i+1]}"
                self._bigram_freq[bigram] += 1

            # Phrase detection (3-token sequences)
            for i in range(len(cleaned_tokens) - 2):
                phrase = " ".join(cleaned_tokens[i:i+3])
                self._phrase_freq[phrase] += 1

        # Calculate profile metrics
        profile.total_messages = len(messages)
        profile.avg_message_length = profile.total_chars / max(profile.total_messages, 1)
        profile.avg_word_count = profile.total_words / max(profile.total_messages, 1)

        # Vocabulary
        profile.unique_words = len(set(t for t in all_words if len(t) >= 2))
        profile.vocabulary_richness = profile.unique_words / max(len(all_words), 1)
        profile.top_words = self._word_freq.most_common(30)

        # Common phrases (appear more than once)
        profile.common_phrases = [(p, c) for p, c in self._phrase_freq.most_common(20) if c > 1]

        # Sentence/paragraph averages
        profile.avg_sentence_length = sum(sentence_lengths) / max(len(sentence_lengths), 1)
        profile.avg_paragraph_length = sum(paragraph_lengths) / max(len(paragraph_lengths), 1)

        # Punctuation ratios
        profile.question_ratio = question_count / max(profile.total_messages, 1)
        profile.exclamation_ratio = exclamation_count / max(profile.total_messages, 1)
        profile.ellipsis_ratio = ellipsis_count / max(profile.total_messages, 1)
        profile.comma_frequency = comma_count / max(profile.total_chars, 1)
        profile.period_frequency = period_count / max(profile.total_chars, 1)

        # Emoji stats
        profile.emoji_frequency = len(all_emojis) / max(profile.total_messages, 1)
        emoji_counter = Counter(all_emojis)
        profile.emoji_list = [e for e, _ in emoji_counter.most_common(20)]

        # Sentiment
        total_sentiment = positive_count + negative_count
        if total_sentiment > 0:
            profile.sentiment_tendency = (positive_count - negative_count) / total_sentiment
        else:
            profile.sentiment_tendency = 0.0

        # Humor
        profile.humor_score = min(humor_count / max(profile.total_messages, 1), 1.0)

        # Formality
        total_formality = formal_count + informal_count
        if total_formality > 0:
            profile.formality_score = formal_count / total_formality
        else:
            profile.formality_score = 0.5

        # Active hours
        if hour_counter:
            sorted_hours = sorted(hour_counter.items(), key=lambda x: x[1], reverse=True)
            profile.active_hours = [h for h, _ in sorted_hours[:5]]
            profile.message_frequency_by_hour = dict(sorted_hours)

        # Link/mention/hashtag frequency
        profile.link_frequency = link_count / max(profile.total_messages, 1)
        profile.mention_frequency = mention_count / max(profile.total_messages, 1)
        profile.hashtag_frequency = hashtag_count / max(profile.total_messages, 1)

        # Language mix ratio
        total_lang = chinese_char_count + english_word_count
        if total_lang > 0:
            profile.language_mix_ratio = min(chinese_char_count, english_word_count) / max(total_lang, 1)
        else:
            profile.language_mix_ratio = 0.0

        return profile

    def get_style_signature(self, profile: StyleProfile) -> str:
        """Generate a human-readable style signature."""
        traits = []

        # Message length trait
        if profile.avg_message_length < 15:
            traits.append("concise/简洁")
        elif profile.avg_message_length < 40:
            traits.append("moderate/适中")
        else:
            traits.append("verbose/详细")

        # Emoji usage
        if profile.emoji_frequency > 1.5:
            traits.append("emoji-heavy/爱用表情")
        elif profile.emoji_frequency > 0.5:
            traits.append("emoji-friendly/适当表情")
        else:
            traits.append("text-focused/纯文字")

        # Punctuation style
        if profile.exclamation_ratio > 0.3:
            traits.append("enthusiastic/热情")
        if profile.question_ratio > 0.3:
            traits.append("inquisitive/爱提问")
        if profile.ellipsis_ratio > 0.2:
            traits.append("thoughtful/沉思")

        # Formality
        if profile.formality_score > 0.7:
            traits.append("formal/正式")
        elif profile.formality_score < 0.3:
            traits.append("casual/随意")

        # Sentiment
        if profile.sentiment_tendency > 0.5:
            traits.append("positive/积极")
        elif profile.sentiment_tendency < -0.3:
            traits.append("critical/批判")

        # Humor
        if profile.humor_score > 0.3:
            traits.append("humorous/幽默")

        return " | ".join(traits) if traits else "neutral/中性"

    def compare_profiles(self, profile_a: StyleProfile, profile_b: StyleProfile) -> dict:
        """Compare two style profiles and calculate similarity."""
        differences = []
        common_traits = []

        # Compare key metrics
        metrics = [
            ("avg_message_length", "Average Message Length", 20),
            ("avg_word_count", "Average Word Count", 10),
            ("vocabulary_richness", "Vocabulary Richness", 0.1),
            ("question_ratio", "Question Ratio", 0.1),
            ("exclamation_ratio", "Exclamation Ratio", 0.1),
            ("emoji_frequency", "Emoji Frequency", 0.5),
            ("formality_score", "Formality Score", 0.2),
            ("sentiment_tendency", "Sentiment Tendency", 0.3),
            ("humor_score", "Humor Score", 0.2),
        ]

        total_diff = 0.0
        metric_count = 0

        for attr, label, threshold in metrics:
            val_a = getattr(profile_a, attr, 0)
            val_b = getattr(profile_b, attr, 0)

            if threshold > 0:
                diff = abs(val_a - val_b) / threshold
                diff = min(diff, 1.0)
            else:
                diff = 0.0

            total_diff += diff
            metric_count += 1

            if diff < 0.2:
                common_traits.append(f"Similar {label}")
            elif diff > 0.5:
                differences.append({
                    "metric": label,
                    "value_a": round(val_a, 4),
                    "value_b": round(val_b, 4),
                    "difference": round(diff, 4),
                })

        similarity = 1.0 - (total_diff / max(metric_count, 1))

        return {
            "similarity_score": round(similarity, 4),
            "differences": differences,
            "common_traits": common_traits,
        }
