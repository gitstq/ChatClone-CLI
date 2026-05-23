"""Core engine - orchestrates all components."""

import json
import sys
from pathlib import Path
from typing import List, Optional

from .models import ChatMessage, StyleProfile, Platform
from .parser import ChatParser
from ..analyzers.style import StyleAnalyzer
from ..analyzers.privacy import PrivacySanitizer
from ..generators.style import StyleGenerator
from ..ui.dashboard import TUIDashboard
from ..utils.helpers import (
    save_json, save_text, format_profile_text, get_default_output_path,
)


class ChatCloneEngine:
    """Main engine that orchestrates chat style analysis and cloning."""

    def __init__(self):
        self._analyzer = StyleAnalyzer()
        self._sanitizer = PrivacySanitizer()
        self._generator = StyleGenerator()
        self._dashboard = TUIDashboard()

    def analyze(
        self,
        input_file: str,
        output_format: str = "json",
        output_path: Optional[str] = None,
    ):
        """Analyze writing style from a chat history file."""
        # Parse messages
        messages = ChatParser.parse(input_file)
        if not messages:
            print("⚠️  No messages found in the input file.")
            return

        # Get unique senders
        senders = list(set(m.sender for m in messages))
        print(f"\n🔍 Found {len(messages)} messages from {len(senders)} sender(s): {', '.join(senders[:5])}")

        # Analyze each sender
        profiles = {}
        for sender in senders:
            profile = self._analyzer.analyze(messages, sender)
            profiles[sender] = profile

        # Display dashboard for the most active sender
        main_sender = max(profiles, key=lambda s: profiles[s].total_messages)
        self._dashboard.display_profile(profiles[main_sender], main_sender)

        # Save results
        if not output_path:
            output_path = get_default_output_path(input_file, "style", f".{output_format}")

        if output_format == "json":
            data = {sender: profile.to_dict() for sender, profile in profiles.items()}
            save_json(data, output_path)
        else:
            text = ""
            for sender, profile in profiles.items():
                text += format_profile_text(profile.to_dict()) + "\n\n"
            save_text(text, output_path)

        print(f"💾 Results saved to: {output_path}")

    def clone(
        self,
        input_file: str,
        prompt: str = "",
        count: int = 5,
        output_path: Optional[str] = None,
    ):
        """Generate text in a cloned writing style."""
        # Parse messages
        messages = ChatParser.parse(input_file)
        if not messages:
            print("⚠️  No messages found in the input file.")
            return

        # Get unique senders
        senders = list(set(m.sender for m in messages))

        if len(senders) == 1:
            target = senders[0]
        else:
            print(f"\n👤 Multiple senders detected: {', '.join(senders)}")
            print(f"   Analyzing the most active sender for cloning...")
            target = max(senders, key=lambda s: sum(1 for m in messages if m.sender == s))

        # Learn style
        self._generator.learn_style(messages, target)
        profile = self._analyzer.analyze(messages, target)

        # Display style summary
        print(f"\n🎭 Cloning style of: {Colors.BOLD}{target}{Colors.RESET}")
        signature = self._analyzer.get_style_signature(profile)
        print(f"   Style Signature: {signature}")
        print(f"   Messages Analyzed: {profile.total_messages}")

        # Generate messages
        generated = self._generator.generate(prompt=prompt, count=count)

        # Display results
        self._dashboard.display_generated(generated, target)

        # Save results
        if output_path:
            data = {
                "target_sender": target,
                "style_signature": signature,
                "messages": [
                    {
                        "content": msg.content,
                        "confidence": msg.style_confidence,
                        "patterns": msg.matched_patterns,
                    }
                    for msg in generated
                ],
            }
            save_json(data, output_path)
            print(f"💾 Results saved to: {output_path}")

    def compare(self, file_a: str, file_b: str):
        """Compare writing styles between two chat histories."""
        # Parse both files
        messages_a = ChatParser.parse(file_a)
        messages_b = ChatParser.parse(file_b)

        if not messages_a:
            print(f"⚠️  No messages found in: {file_a}")
            return
        if not messages_b:
            print(f"⚠️  No messages found in: {file_b}")
            return

        # Analyze both
        senders_a = list(set(m.sender for m in messages_a))
        senders_b = list(set(m.sender for m in messages_b))

        # Use most active sender from each
        target_a = max(senders_a, key=lambda s: sum(1 for m in messages_a if m.sender == s))
        target_b = max(senders_b, key=lambda s: sum(1 for m in messages_b if m.sender == s))

        profile_a = self._analyzer.analyze(messages_a, target_a)
        profile_b = self._analyzer.analyze(messages_b, target_b)

        # Compare
        result = self._analyzer.compare_profiles(profile_a, profile_b)

        # Display
        self._dashboard.display_comparison(result, target_a, target_b)

    def import_chat(
        self,
        source: str,
        input_path: Optional[str] = None,
        output_path: Optional[str] = None,
    ):
        """Import chat history from a platform."""
        from ..importers.platforms import get_importer

        importer = get_importer(source)

        if not input_path:
            print(f"📥 Importing from {source}...")
            print(f"   Please provide an input file with --input/-i flag.")
            print(f"   Supported formats depend on the platform:")
            print(f"   - wechat: JSON or TXT export")
            print(f"   - telegram: JSON export (result.json)")
            print(f"   - qq: TXT export")
            print(f"   - whatsapp: TXT export")
            print(f"   - generic: Any text file with chat format")
            return

        if not Path(input_path).exists():
            print(f"❌ Input file not found: {input_path}")
            return

        messages = importer.import_data(input_path)

        if not messages:
            print(f"⚠️  No messages could be imported from: {input_path}")
            return

        # Apply privacy sanitization
        sanitized = self._sanitizer.sanitize(messages)
        stats = self._sanitizer.get_stats()

        print(f"\n📥 Imported {len(messages)} messages from {source}")
        print(f"🛡️  Privacy sanitization applied")

        self._dashboard.display_privacy_stats(stats)

        # Save as JSON
        if not output_path:
            output_path = get_default_output_path(input_path, f"{source}_imported", ".json")

        data = [
            {
                "sender": m.sender,
                "content": m.content,
                "timestamp": m.timestamp,
            }
            for m in sanitized
        ]
        save_json(data, output_path)
        print(f"💾 Imported data saved to: {output_path}")

    def report(self, input_file: str, output_path: Optional[str] = None):
        """Generate a comprehensive style analysis report."""
        # Parse messages
        messages = ChatParser.parse(input_file)
        if not messages:
            print("⚠️  No messages found in the input file.")
            return

        # Apply privacy sanitization first
        sanitized = self._sanitizer.sanitize(messages)
        stats = self._sanitizer.get_stats()

        print(f"\n📋 Generating comprehensive style report...")
        print(f"   Total messages: {len(messages)}")

        # Display privacy stats
        self._dashboard.display_privacy_stats(stats)

        # Get all senders
        senders = list(set(m.sender for m in sanitized))

        # Analyze each sender
        all_profiles = {}
        for sender in senders:
            profile = self._analyzer.analyze(sanitized, sender)
            all_profiles[sender] = profile
            self._dashboard.display_profile(profile, sender)

        # Generate comparison if multiple senders
        if len(senders) >= 2:
            print(f"\n📊 Cross-Sender Comparison:")
            for i in range(len(senders)):
                for j in range(i + 1, len(senders)):
                    result = self._analyzer.compare_profiles(
                        all_profiles[senders[i]], all_profiles[senders[j]]
                    )
                    self._dashboard.display_comparison(result, senders[i], senders[j])

        # Save report
        if not output_path:
            output_path = get_default_output_path(input_file, "report", ".json")

        report_data = {
            "input_file": input_file,
            "total_messages": len(messages),
            "privacy_stats": stats,
            "profiles": {
                sender: profile.to_dict() for sender, profile in all_profiles.items()
            },
        }

        save_json(report_data, output_path)
        print(f"💾 Report saved to: {output_path}")

    def demo(self):
        """Run interactive demo with sample data."""
        print()
        print(f"{Colors.BG_BLUE}{Colors.WHITE}{Colors.BOLD}{' ' * 8}🎭 ChatClone-CLI Interactive Demo{' ' * 12}{Colors.RESET}")
        print(f"{Colors.DIM}  Lightweight AI Chat Style Cloning & Analysis Engine{Colors.RESET}")
        print(self._separator("═"))

        # Load sample data
        messages = ChatParser.parse_sample_data()
        print(f"\n📦 Loaded {len(messages)} sample messages")

        # Show sample messages
        print(f"\n{Colors.CYAN}{Colors.BOLD}  💬 Sample Chat Preview{Colors.RESET}")
        print(self._separator("─"))
        for msg in messages[:6]:
            emoji = "🟢" if msg.sender == "Alice" else "🔵"
            print(f"  {emoji} {msg.sender}: {msg.content[:50]}{'...' if len(msg.content) > 50 else ''}")
        print(f"  {Colors.DIM}... and {len(messages) - 6} more messages{Colors.RESET}")

        # Analyze Alice's style
        print(f"\n{Colors.YELLOW}{Colors.BOLD}  🔍 Analyzing Alice's writing style...{Colors.RESET}")
        profile = self._analyzer.analyze(messages, "Alice")
        self._dashboard.display_profile(profile, "Alice")

        # Generate cloned messages
        print(f"{Colors.YELLOW}{Colors.BOLD}  🎭 Generating messages in Alice's style...{Colors.RESET}")
        self._generator.learn_style(messages, "Alice")
        generated = self._generator.generate(prompt="今天学了新东西", count=5)
        self._dashboard.display_generated(generated, "Alice")

        # Compare Alice vs Bob
        print(f"{Colors.YELLOW}{Colors.BOLD}  📊 Comparing Alice vs Bob styles...{Colors.RESET}")
        profile_bob = self._analyzer.analyze(messages, "Bob")
        result = self._analyzer.compare_profiles(profile, profile_bob)
        self._dashboard.display_comparison(result, "Alice", "Bob")

        # Privacy demo
        print(f"{Colors.YELLOW}{Colors.BOLD}  🛡️  Privacy Sanitization Demo{Colors.RESET}")
        test_messages = [
            ChatMessage("Test", "我的手机号是13812345678，邮箱是test@example.com"),
            ChatMessage("Test", "身份证号110101199001011234，银行卡6222021234567890123"),
        ]
        sanitized = self._sanitizer.sanitize(test_messages)
        stats = self._sanitizer.get_stats()
        self._dashboard.display_privacy_stats(stats)
        print(f"  Original: {test_messages[0].content}")
        print(f"  Sanitized: {Colors.GREEN}{sanitized[0].content}{Colors.RESET}")
        print(f"  Original: {test_messages[1].content}")
        print(f"  Sanitized: {Colors.GREEN}{sanitized[1].content}{Colors.RESET}")

        print(f"\n{Colors.BG_GREEN}{Colors.WHITE}{Colors.BOLD}{' ' * 10}✅ Demo Complete!{' ' * 22}{Colors.RESET}")
        print(f"{Colors.DIM}  Try: chatclone analyze <file> | chatclone clone <file> | chatclone demo{Colors.RESET}")
        print()

    @staticmethod
    def _separator(char: str = "─", width: int = 60) -> str:
        return char * width


# Color shortcuts for engine
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BG_BLUE = "\033[44m"
    BG_GREEN = "\033[42m"
    BG_RED = "\033[41m"
