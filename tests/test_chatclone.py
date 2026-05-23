"""Comprehensive tests for ChatClone-CLI."""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from chatclone.core.models import ChatMessage, StyleProfile, Platform
from chatclone.core.parser import ChatParser
from chatclone.analyzers.style import StyleAnalyzer
from chatclone.analyzers.privacy import PrivacySanitizer
from chatclone.generators.style import StyleGenerator
from chatclone.utils.helpers import save_json, load_json, format_profile_text, get_default_output_path


class TestChatMessage(unittest.TestCase):
    """Test ChatMessage model."""

    def test_word_count(self):
        msg = ChatMessage("Alice", "Hello world, this is a test")
        self.assertEqual(msg.word_count, 6)

    def test_char_count(self):
        msg = ChatMessage("Alice", "Hello")
        self.assertEqual(msg.char_count, 5)

    def test_empty_message(self):
        msg = ChatMessage("Alice", "")
        self.assertEqual(msg.word_count, 0)
        self.assertEqual(msg.char_count, 0)


class TestChatParser(unittest.TestCase):
    """Test chat parser functionality."""

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _write_file(self, content: str, filename: str) -> str:
        path = os.path.join(self.temp_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return path

    def test_parse_json(self):
        data = [
            {"sender": "Alice", "content": "Hello!", "timestamp": 1700000000},
            {"sender": "Bob", "content": "Hi there!", "timestamp": 1700000001},
        ]
        path = self._write_file(json.dumps(data), "test.json")
        messages = ChatParser.parse(path)
        self.assertEqual(len(messages), 2)
        self.assertEqual(messages[0].sender, "Alice")
        self.assertEqual(messages[0].content, "Hello!")

    def test_parse_json_alternative_keys(self):
        data = [
            {"from": "Alice", "text": "Hello!", "time": 1700000000},
            {"name": "Bob", "message": "Hi there!"},
        ]
        path = self._write_file(json.dumps(data), "test2.json")
        messages = ChatParser.parse(path)
        self.assertEqual(len(messages), 2)
        self.assertEqual(messages[0].sender, "Alice")
        self.assertEqual(messages[1].sender, "Bob")

    def test_parse_txt_bracket_format(self):
        content = "[2024-01-01 12:00] Alice: Hello!\n[2024-01-01 12:01] Bob: Hi!\n"
        path = self._write_file(content, "test.txt")
        messages = ChatParser.parse(path)
        self.assertEqual(len(messages), 2)

    def test_parse_txt_simple_format(self):
        content = "Alice: Hello there!\nBob: Hi!\nAlice: How are you?\n"
        path = self._write_file(content, "test_simple.txt")
        messages = ChatParser.parse(path)
        self.assertGreaterEqual(len(messages), 2)

    def test_parse_csv(self):
        content = "sender,content\nAlice,Hello!\nBob,Hi there!\n"
        path = self._write_file(content, "test.csv")
        messages = ChatParser.parse(path)
        self.assertEqual(len(messages), 2)

    def test_detect_format(self):
        json_path = self._write_file('{"key": "value"}', "detect.json")
        self.assertEqual(ChatParser.detect_format(json_path), "json")

        csv_path = self._write_file("a,b,c\n1,2,3", "detect.csv")
        self.assertEqual(ChatParser.detect_format(csv_path), "csv")

        txt_path = self._write_file("Hello world", "detect.txt")
        self.assertEqual(ChatParser.detect_format(txt_path), "txt")

    def test_parse_sample_data(self):
        messages = ChatParser.parse_sample_data()
        self.assertGreater(len(messages), 10)
        self.assertTrue(any(m.sender == "Alice" for m in messages))
        self.assertTrue(any(m.sender == "Bob" for m in messages))

    def test_parse_empty_file(self):
        path = self._write_file("", "empty.txt")
        messages = ChatParser.parse(path)
        self.assertEqual(len(messages), 0)


class TestStyleAnalyzer(unittest.TestCase):
    """Test style analyzer functionality."""

    def setUp(self):
        self.analyzer = StyleAnalyzer()
        self.messages = ChatParser.parse_sample_data()

    def test_analyze_basic(self):
        profile = self.analyzer.analyze(self.messages, "Alice")
        self.assertGreater(profile.total_messages, 0)
        self.assertGreater(profile.total_words, 0)
        self.assertGreater(profile.total_chars, 0)

    def test_analyze_all_senders(self):
        profile = self.analyzer.analyze(self.messages)
        self.assertGreater(profile.total_messages, 0)

    def test_analyze_empty(self):
        profile = self.analyzer.analyze([])
        self.assertEqual(profile.total_messages, 0)

    def test_vocabulary_richness(self):
        profile = self.analyzer.analyze(self.messages, "Alice")
        self.assertGreater(profile.vocabulary_richness, 0)
        self.assertLessEqual(profile.vocabulary_richness, 1.0)

    def test_top_words(self):
        profile = self.analyzer.analyze(self.messages, "Alice")
        self.assertGreater(len(profile.top_words), 0)

    def test_emoji_detection(self):
        profile = self.analyzer.analyze(self.messages, "Alice")
        self.assertGreater(len(profile.emoji_list), 0)

    def test_sentiment_analysis(self):
        profile = self.analyzer.analyze(self.messages, "Alice")
        self.assertGreaterEqual(profile.sentiment_tendency, -1.0)
        self.assertLessEqual(profile.sentiment_tendency, 1.0)

    def test_formality_score(self):
        profile = self.analyzer.analyze(self.messages, "Alice")
        self.assertGreaterEqual(profile.formality_score, 0.0)
        self.assertLessEqual(profile.formality_score, 1.0)

    def test_style_signature(self):
        profile = self.analyzer.analyze(self.messages, "Alice")
        sig = self.analyzer.get_style_signature(profile)
        self.assertIsInstance(sig, str)
        self.assertGreater(len(sig), 0)

    def test_compare_profiles(self):
        profile_a = self.analyzer.analyze(self.messages, "Alice")
        profile_b = self.analyzer.analyze(self.messages, "Bob")
        result = self.analyzer.compare_profiles(profile_a, profile_b)
        self.assertIn("similarity_score", result)
        self.assertGreaterEqual(result["similarity_score"], 0)
        self.assertLessEqual(result["similarity_score"], 1)

    def test_profile_to_dict(self):
        profile = self.analyzer.analyze(self.messages, "Alice")
        d = profile.to_dict()
        self.assertIsInstance(d, dict)
        self.assertIn("total_messages", d)
        self.assertIn("vocabulary_richness", d)


class TestPrivacySanitizer(unittest.TestCase):
    """Test privacy sanitizer functionality."""

    def setUp(self):
        self.sanitizer = PrivacySanitizer()

    def test_mask_phone(self):
        msg = ChatMessage("Test", "我的手机号是13812345678")
        result = self.sanitizer.sanitize([msg])
        self.assertNotIn("13812345678", result[0].content)
        self.assertIn("138", result[0].content)
        self.assertIn("5678", result[0].content)

    def test_mask_email(self):
        msg = ChatMessage("Test", "邮箱是testuser@example.com")
        result = self.sanitizer.sanitize([msg])
        self.assertNotIn("testuser@example.com", result[0].content)

    def test_mask_id_card(self):
        msg = ChatMessage("Test", "身份证号110101199001011234")
        result = self.sanitizer.sanitize([msg])
        self.assertNotIn("110101199001011234", result[0].content)

    def test_mask_bank_card(self):
        msg = ChatMessage("Test", "银行卡号6222021234567890123")
        result = self.sanitizer.sanitize([msg])
        self.assertNotIn("6222021234567890123", result[0].content)

    def test_mask_ip(self):
        msg = ChatMessage("Test", "服务器IP是192.168.1.100")
        result = self.sanitizer.sanitize([msg])
        self.assertNotIn("192.168.1.100", result[0].content)

    def test_stats(self):
        msg = ChatMessage("Test", "手机13812345678 邮箱test@test.com")
        self.sanitizer.sanitize([msg])
        stats = self.sanitizer.get_stats()
        self.assertEqual(stats["phones_masked"], 1)
        self.assertEqual(stats["emails_masked"], 1)
        self.assertGreater(stats["total_masked"], 0)

    def test_no_sensitive_data(self):
        msg = ChatMessage("Test", "今天天气真好啊！")
        result = self.sanitizer.sanitize([msg])
        self.assertEqual(result[0].content, "今天天气真好啊！")
        stats = self.sanitizer.get_stats()
        self.assertEqual(stats["total_masked"], 0)


class TestStyleGenerator(unittest.TestCase):
    """Test style generator functionality."""

    def setUp(self):
        self.generator = StyleGenerator()
        self.messages = ChatParser.parse_sample_data()

    def test_learn_style(self):
        self.generator.learn_style(self.messages, "Alice")
        self.assertIsNotNone(self.generator._profile)
        self.assertGreater(self.generator._profile.total_messages, 0)

    def test_generate(self):
        self.generator.learn_style(self.messages, "Alice")
        results = self.generator.generate(prompt="test", count=3)
        self.assertEqual(len(results), 3)
        for msg in results:
            self.assertIsInstance(msg.content, str)
            self.assertGreater(len(msg.content), 0)
            self.assertGreater(msg.style_confidence, 0)

    def test_generate_without_learning(self):
        results = self.generator.generate(count=3)
        self.assertEqual(len(results), 0)

    def test_generate_with_tone(self):
        self.generator.learn_style(self.messages, "Alice")
        for tone in ["positive", "neutral", "question", "enthusiastic", "thoughtful"]:
            results = self.generator.generate(prompt="test", count=1, tone=tone)
            self.assertEqual(len(results), 1)

    def test_matched_patterns(self):
        self.generator.learn_style(self.messages, "Alice")
        results = self.generator.generate(prompt="test", count=5)
        for msg in results:
            self.assertIsInstance(msg.matched_patterns, list)


class TestHelpers(unittest.TestCase):
    """Test utility helper functions."""

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_save_and_load_json(self):
        path = os.path.join(self.temp_dir, "test.json")
        data = {"key": "value", "number": 42}
        save_json(data, path)
        loaded = load_json(path)
        self.assertEqual(loaded, data)

    def test_format_profile_text(self):
        profile_dict = {
            "total_messages": 100,
            "total_words": 500,
            "total_chars": 2000,
            "avg_message_length": 20.0,
            "avg_word_count": 5.0,
            "unique_words": 200,
            "vocabulary_richness": 0.4,
            "top_words": [("hello", 10), ("world", 5)],
            "avg_sentence_length": 15.0,
            "question_ratio": 0.1,
            "exclamation_ratio": 0.2,
            "ellipsis_ratio": 0.05,
            "emoji_frequency": 0.5,
            "emoji_list": ["😀", "👍"],
            "greeting_words": ["你好", "嗨"],
            "farewell_words": ["拜拜"],
            "filler_words": ["那个", "就是"],
            "common_phrases": [],
            "formality_score": 0.3,
            "sentiment_tendency": 0.5,
            "humor_score": 0.4,
            "active_hours": [10, 14, 20],
            "link_frequency": 0.1,
            "mention_frequency": 0.05,
            "hashtag_frequency": 0.02,
            "language_mix_ratio": 0.1,
        }
        text = format_profile_text(profile_dict)
        self.assertIn("ChatClone Style Profile", text)
        self.assertIn("100", text)

    def test_get_default_output_path(self):
        path = get_default_output_path("/tmp/test.json", "style", ".json")
        self.assertEqual(path, "/tmp/test_style.json")

    def test_save_text(self):
        from chatclone.utils.helpers import save_text
        path = os.path.join(self.temp_dir, "test.txt")
        save_text("Hello World", path)
        with open(path, "r") as f:
            self.assertEqual(f.read(), "Hello World")


class TestIntegration(unittest.TestCase):
    """Integration tests."""

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_full_pipeline(self):
        """Test the full analysis pipeline."""
        messages = ChatParser.parse_sample_data()
        analyzer = StyleAnalyzer()
        profile = analyzer.analyze(messages, "Alice")

        # Verify profile
        self.assertGreater(profile.total_messages, 0)
        self.assertGreater(profile.vocabulary_richness, 0)

        # Test generation
        generator = StyleGenerator()
        generator.learn_style(messages, "Alice")
        generated = generator.generate(prompt="test", count=3)

        self.assertEqual(len(generated), 3)
        for msg in generated:
            self.assertGreater(len(msg.content), 0)

    def test_privacy_then_analyze(self):
        """Test privacy sanitization before analysis."""
        messages = [
            ChatMessage("Alice", "我的手机号是13812345678，今天天气好"),
            ChatMessage("Alice", "邮箱test@test.com，出去玩吧"),
            ChatMessage("Alice", "身份证110101199001011234，哈哈"),
        ]

        sanitizer = PrivacySanitizer()
        sanitized = sanitizer.sanitize(messages)

        # Verify sanitization
        self.assertNotIn("13812345678", sanitized[0].content)
        self.assertNotIn("test@test.com", sanitized[1].content)
        self.assertNotIn("110101199001011234", sanitized[2].content)

        # Analyze sanitized data
        analyzer = StyleAnalyzer()
        profile = analyzer.analyze(sanitized, "Alice")
        self.assertGreater(profile.total_messages, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
