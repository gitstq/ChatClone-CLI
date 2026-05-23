"""TUI Dashboard for displaying analysis results."""

import json
import os
import sys
from typing import Optional
from ..core.models import StyleProfile, ComparisonResult


class Colors:
    """ANSI color codes for terminal output."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BG_BLUE = "\033[44m"
    BG_GREEN = "\033[42m"
    BG_RED = "\033[41m"

    @staticmethod
    def disable():
        """Disable colors for non-terminal output."""
        for attr in ["RESET", "BOLD", "DIM", "RED", "GREEN", "YELLOW", "BLUE",
                      "MAGENTA", "CYAN", "WHITE", "BG_BLUE", "BG_GREEN", "BG_RED"]:
            setattr(Colors, attr, "")


def _supports_color() -> bool:
    """Check if terminal supports colors."""
    if os.environ.get("NO_COLOR"):
        return False
    if not hasattr(sys.stdout, "isatty"):
        return False
    if not sys.stdout.isatty():
        return False
    return True


if not _supports_color():
    Colors.disable()


class TUIDashboard:
    """Terminal UI Dashboard for displaying style analysis."""

    WIDTH = 60

    @staticmethod
    def _center(text: str, width: int = None) -> str:
        """Center text within given width."""
        w = width or TUIDashboard.WIDTH
        # Account for ANSI codes
        visible_len = len(text)
        for code in ["\033[", "\033"]:
            idx = text.find(code)
            while idx != -1:
                end = text.find("m", idx)
                if end != -1:
                    visible_len -= (end - idx + 1)
                idx = text.find(code, end if end != -1 else idx + 1)
        padding = max(0, (w - visible_len) // 2)
        return " " * padding + text

    @staticmethod
    def _separator(char: str = "─", width: int = None) -> str:
        """Draw a separator line."""
        w = width or TUIDashboard.WIDTH
        return char * w

    @staticmethod
    def _bar(value: float, max_val: float = 1.0, length: int = 20) -> str:
        """Draw a progress bar."""
        if max_val == 0:
            filled = 0
        else:
            filled = int(min(value / max_val, 1.0) * length)
        empty = length - filled
        return f"{Colors.GREEN}{'█' * filled}{Colors.DIM}{'░' * empty}{Colors.RESET}"

    @staticmethod
    def _score_color(score: float) -> str:
        """Get color based on score value."""
        if score >= 0.7:
            return Colors.GREEN
        elif score >= 0.4:
            return Colors.YELLOW
        else:
            return Colors.RED

    @classmethod
    def display_profile(cls, profile: StyleProfile, sender: str = "Unknown"):
        """Display a complete style profile dashboard."""
        w = cls.WIDTH
        print()
        print(f"{Colors.BG_BLUE}{Colors.WHITE}{Colors.BOLD}{' ' * 5}🎭 ChatClone Style Analysis Dashboard{' ' * 10}{Colors.RESET}")
        print(cls._separator("═"))
        print(f"{Colors.BOLD}  👤 Target: {sender}{Colors.RESET}")
        print(f"  📊 Messages Analyzed: {profile.total_messages}")
        print(cls._separator("─"))

        # Basic Statistics
        print(f"\n{Colors.CYAN}{Colors.BOLD}  📈 Basic Statistics{Colors.RESET}")
        print(cls._separator("─"))
        print(f"  Total Words:      {profile.total_words:,}")
        print(f"  Total Chars:      {profile.total_chars:,}")
        print(f"  Avg Msg Length:   {profile.avg_message_length:.1f} chars")
        print(f"  Avg Word Count:   {profile.avg_word_count:.1f} words/msg")
        print(f"  Unique Words:     {profile.unique_words:,}")
        print(f"  Vocab Richness:   {profile.vocabulary_richness:.2%}")
        print(f"  Richness Bar:     {cls._bar(profile.vocabulary_richness)}")

        # Sentence Patterns
        print(f"\n{Colors.CYAN}{Colors.BOLD}  ✍️  Sentence Patterns{Colors.RESET}")
        print(cls._separator("─"))
        print(f"  Avg Sentence Len: {profile.avg_sentence_length:.1f} chars")
        print(f"  Question Ratio:   {profile.question_ratio:.2%}")
        print(f"  Exclamation Ratio:{profile.exclamation_ratio:.2%}")
        print(f"  Ellipsis Ratio:   {profile.ellipsis_ratio:.2%}")
        print(f"  Comma Freq:       {profile.comma_frequency:.4f}")
        print(f"  Period Freq:      {profile.period_frequency:.4f}")

        # Emoji & Expression
        print(f"\n{Colors.CYAN}{Colors.BOLD}  😊 Emoji & Expression{Colors.RESET}")
        print(cls._separator("─"))
        emoji_str = " ".join(profile.emoji_list[:10]) if profile.emoji_list else "None detected"
        print(f"  Emoji Freq:       {profile.emoji_frequency:.2%}")
        print(f"  Top Emojis:       {emoji_str}")

        # Tone Analysis
        print(f"\n{Colors.CYAN}{Colors.BOLD}  🎭 Tone Analysis{Colors.RESET}")
        print(cls._separator("─"))
        formality = "Formal" if profile.formality_score > 0.6 else ("Casual" if profile.formality_score < 0.3 else "Balanced")
        sentiment = "Positive" if profile.sentiment_tendency > 0.3 else ("Negative" if profile.sentiment_tendency < -0.3 else "Neutral")
        print(f"  Formality:        {profile.formality_score:.2f} ({formality})")
        print(f"  Formality Bar:    {cls._bar(profile.formality_score)}")
        print(f"  Sentiment:        {profile.sentiment_tendency:+.2f} ({sentiment})")
        sc = cls._score_color(abs(profile.sentiment_tendency))
        print(f"  Sentiment Bar:    {sc}{cls._bar(abs(profile.sentiment_tendency))}{Colors.RESET}")
        print(f"  Humor Score:      {profile.humor_score:.2f}")
        print(f"  Humor Bar:        {cls._bar(profile.humor_score)}")

        # Communication Patterns
        print(f"\n{Colors.CYAN}{Colors.BOLD}  💬 Communication Patterns{Colors.RESET}")
        print(cls._separator("─"))
        if profile.greeting_words:
            print(f"  Greetings:        {', '.join(profile.greeting_words[:5])}")
        if profile.farewell_words:
            print(f"  Farewells:        {', '.join(profile.farewell_words[:5])}")
        if profile.filler_words:
            print(f"  Filler Words:     {', '.join(profile.filler_words[:5])}")
        if profile.common_phrases:
            print(f"  Common Phrases:   {', '.join([p for p, _ in profile.common_phrases[:5]])}")

        # Top Words
        print(f"\n{Colors.CYAN}{Colors.BOLD}  📝 Top Vocabulary{Colors.RESET}")
        print(cls._separator("─"))
        for i, (word, count) in enumerate(profile.top_words[:10], 1):
            bar_len = int(count / max(profile.top_words[0][1], 1) * 15) if profile.top_words else 0
            print(f"  {i:2d}. {Colors.BOLD}{word:<12}{Colors.RESET} {Colors.GREEN}{'█' * bar_len}{Colors.DIM}{'░' * (15 - bar_len)}{Colors.RESET} ({count})")

        # Social Patterns
        print(f"\n{Colors.CYAN}{Colors.BOLD}  🌐 Social Patterns{Colors.RESET}")
        print(cls._separator("─"))
        print(f"  Link Freq:        {profile.link_frequency:.2%}")
        print(f"  Mention Freq:     {profile.mention_frequency:.2%}")
        print(f"  Hashtag Freq:     {profile.hashtag_frequency:.2%}")
        print(f"  Language Mix:     {profile.language_mix_ratio:.2%}")

        # Active Hours
        if profile.active_hours:
            print(f"\n{Colors.CYAN}{Colors.BOLD}  ⏰ Active Hours (Top 5){Colors.RESET}")
            print(cls._separator("─"))
            for hour in profile.active_hours:
                count = profile.message_frequency_by_hour.get(hour, 0)
                bar_len = int(count / max(profile.message_frequency_by_hour.values()) * 20)
                print(f"  {hour:02d}:00  {Colors.GREEN}{'█' * bar_len}{Colors.DIM}{'░' * (20 - bar_len)}{Colors.RESET} ({count} msgs)")

        print(cls._separator("═"))
        print()

    @classmethod
    def display_comparison(cls, result: dict, name_a: str, name_b: str):
        """Display style comparison results."""
        w = cls.WIDTH
        print()
        print(f"{Colors.BG_BLUE}{Colors.WHITE}{Colors.BOLD}{' ' * 5}📊 Style Comparison Dashboard{' ' * 16}{Colors.RESET}")
        print(cls._separator("═"))
        print(f"  {Colors.BOLD}A: {name_a}{Colors.RESET}  vs  {Colors.BOLD}B: {name_b}{Colors.RESET}")
        print(cls._separator("─"))

        # Similarity Score
        score = result.get("similarity_score", 0)
        sc = cls._score_color(score)
        print(f"\n  {Colors.BOLD}Similarity Score:{Colors.RESET}")
        print(f"  {sc}{Colors.BOLD}{score:.1%}{Colors.RESET}")
        print(f"  {cls._bar(score)}")

        # Label
        if score >= 0.8:
            label = f"{Colors.GREEN}Very Similar - Likely same person or very close style{Colors.RESET}"
        elif score >= 0.6:
            label = f"{Colors.YELLOW}Similar - Some shared writing habits{Colors.RESET}"
        elif score >= 0.4:
            label = f"{Colors.CYAN}Moderate - Some overlap in style{Colors.RESET}"
        else:
            label = f"{Colors.RED}Different - Distinct writing styles{Colors.RESET}"
        print(f"  {label}")

        # Differences
        diffs = result.get("differences", [])
        if diffs:
            print(f"\n{Colors.CYAN}{Colors.BOLD}  🔍 Key Differences{Colors.RESET}")
            print(cls._separator("─"))
            for diff in diffs[:8]:
                metric = diff.get("metric", "")
                val_a = diff.get("value_a", 0)
                val_b = diff.get("value_b", 0)
                print(f"  {Colors.YELLOW}▸{Colors.RESET} {metric}: A={val_a} vs B={val_b}")

        # Common Traits
        common = result.get("common_traits", [])
        if common:
            print(f"\n{Colors.CYAN}{Colors.BOLD}  ✅ Common Traits{Colors.RESET}")
            print(cls._separator("─"))
            for trait in common[:8]:
                print(f"  {Colors.GREEN}▸{Colors.RESET} {trait}")

        print(cls._separator("═"))
        print()

    @classmethod
    def display_generated(cls, messages, sender: str = "Cloned"):
        """Display generated messages."""
        w = cls.WIDTH
        print()
        print(f"{Colors.BG_GREEN}{Colors.WHITE}{Colors.BOLD}{' ' * 5}🎭 Generated Messages (Style: {sender}){' ' * 5}{Colors.RESET}")
        print(cls._separator("═"))

        for i, msg in enumerate(messages, 1):
            confidence = getattr(msg, "style_confidence", 0)
            content = getattr(msg, "content", str(msg))
            patterns = getattr(msg, "matched_patterns", [])

            conf_color = cls._score_color(confidence)
            print(f"\n  {Colors.BOLD}{Colors.CYAN}[{i}]{Colors.RESET} {content}")
            print(f"  {Colors.DIM}   Confidence: {conf_color}{confidence:.0%}{Colors.RESET}", end="")
            if patterns:
                print(f"  {Colors.DIM}| Patterns: {', '.join(patterns)}{Colors.RESET}", end="")
            print()

        print(cls._separator("═"))
        print()

    @classmethod
    def display_privacy_stats(cls, stats: dict):
        """Display privacy sanitization statistics."""
        print()
        print(f"{Colors.BG_RED}{Colors.WHITE}{Colors.BOLD}{' ' * 5}🛡️  Privacy Sanitization Report{' ' * 14}{Colors.RESET}")
        print(cls._separator("═"))
        total = stats.get("total_masked", 0)
        print(f"  {Colors.BOLD}Total Items Masked: {total}{Colors.RESET}")
        print(cls._separator("─"))
        for key, value in stats.items():
            if key == "total_masked":
                continue
            label = key.replace("_", " ").title()
            if value > 0:
                print(f"  {Colors.YELLOW}▸{Colors.RESET} {label}: {value}")
        if total == 0:
            print(f"  {Colors.GREEN}✓ No sensitive information detected{Colors.RESET}")
        print(cls._separator("═"))
        print()
