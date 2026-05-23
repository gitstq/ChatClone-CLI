"""Utility functions."""

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional


def ensure_dir(path: str) -> str:
    """Ensure directory exists, create if not."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    return str(p)


def save_json(data: Any, file_path: str, indent: int = 2) -> str:
    """Save data to JSON file."""
    path = ensure_dir(file_path)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=indent)
    return path


def load_json(file_path: str) -> Any:
    """Load data from JSON file."""
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_text(content: str, file_path: str) -> str:
    """Save content to text file."""
    path = ensure_dir(file_path)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path


def format_profile_text(profile_dict: dict) -> str:
    """Format a style profile as readable text."""
    lines = [
        "=" * 50,
        "🎭 ChatClone Style Profile",
        "=" * 50,
        "",
        "📊 Basic Statistics",
        "-" * 30,
        f"  Total Messages:    {profile_dict.get('total_messages', 0):,}",
        f"  Total Words:       {profile_dict.get('total_words', 0):,}",
        f"  Total Chars:       {profile_dict.get('total_chars', 0):,}",
        f"  Avg Message Length:{profile_dict.get('avg_message_length', 0):.1f}",
        f"  Avg Word Count:    {profile_dict.get('avg_word_count', 0):.1f}",
        f"  Unique Words:      {profile_dict.get('unique_words', 0):,}",
        f"  Vocabulary Richness:{profile_dict.get('vocabulary_richness', 0):.2%}",
        "",
        "✍️  Sentence Patterns",
        "-" * 30,
        f"  Avg Sentence Length: {profile_dict.get('avg_sentence_length', 0):.1f}",
        f"  Question Ratio:     {profile_dict.get('question_ratio', 0):.2%}",
        f"  Exclamation Ratio:  {profile_dict.get('exclamation_ratio', 0):.2%}",
        f"  Ellipsis Ratio:     {profile_dict.get('ellipsis_ratio', 0):.2%}",
        "",
        "😊 Emoji & Expression",
        "-" * 30,
        f"  Emoji Frequency:    {profile_dict.get('emoji_frequency', 0):.2%}",
        f"  Top Emojis:         {' '.join(profile_dict.get('emoji_list', [])[:10])}",
        "",
        "🎭 Tone Analysis",
        "-" * 30,
        f"  Formality Score:    {profile_dict.get('formality_score', 0):.2f}",
        f"  Sentiment Tendency: {profile_dict.get('sentiment_tendency', 0):+.2f}",
        f"  Humor Score:        {profile_dict.get('humor_score', 0):.2f}",
        "",
        "💬 Communication Patterns",
        "-" * 30,
        f"  Greeting Words:     {', '.join(profile_dict.get('greeting_words', [])[:5])}",
        f"  Farewell Words:     {', '.join(profile_dict.get('farewell_words', [])[:5])}",
        f"  Filler Words:       {', '.join(profile_dict.get('filler_words', [])[:5])}",
        "",
        "📝 Top Vocabulary",
        "-" * 30,
    ]

    for i, (word, count) in enumerate(profile_dict.get("top_words", [])[:15], 1):
        lines.append(f"  {i:2d}. {word:<15} ({count})")

    lines.extend([
        "",
        "🌐 Social Patterns",
        "-" * 30,
        f"  Link Frequency:     {profile_dict.get('link_frequency', 0):.2%}",
        f"  Mention Frequency:  {profile_dict.get('mention_frequency', 0):.2%}",
        f"  Language Mix Ratio: {profile_dict.get('language_mix_ratio', 0):.2%}",
        "",
        "=" * 50,
    ])

    return "\n".join(lines)


def get_default_output_path(input_path: str, suffix: str, extension: str = ".json") -> str:
    """Generate a default output path based on input path."""
    p = Path(input_path)
    return str(p.parent / f"{p.stem}_{suffix}{extension}")
