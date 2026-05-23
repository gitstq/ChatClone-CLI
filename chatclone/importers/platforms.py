"""Chat history importers for various platforms."""

import json
import re
import html
from pathlib import Path
from typing import List, Optional
from ..core.models import ChatMessage, Platform


class BaseImporter:
    """Base class for chat importers."""

    def __init__(self):
        self.platform = Platform.GENERIC

    def import_data(self, input_path: str) -> List[ChatMessage]:
        """Import chat data from a file. Override in subclasses."""
        raise NotImplementedError

    def _clean_text(self, text: str) -> str:
        """Clean and normalize text."""
        if not text:
            return ""
        # Remove HTML tags
        text = re.sub(r"<[^>]+>", "", text)
        # Unescape HTML entities
        text = html.unescape(text)
        # Normalize whitespace
        text = re.sub(r"\s+", " ", text).strip()
        return text


class WechatImporter(BaseImporter):
    """Import WeChat chat history."""

    def __init__(self):
        super().__init__()
        self.platform = Platform.WECHAT

    def import_data(self, input_path: str) -> List[ChatMessage]:
        """Import from WeChat exported format."""
        messages = []
        path = Path(input_path)

        if path.suffix.lower() == ".json":
            messages = self._import_json(input_path)
        else:
            messages = self._import_txt(input_path)

        return messages

    def _import_json(self, input_path: str) -> List[ChatMessage]:
        """Import from WeChat JSON export."""
        messages = []
        with open(input_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        records = data if isinstance(data, list) else data.get("messages", data.get("data", []))

        for record in records:
            if not isinstance(record, dict):
                continue

            sender = record.get("sender", record.get("talker", record.get("nickname", "Unknown")))
            content = record.get("content", record.get("msg", record.get("text", "")))
            timestamp = record.get("createTime", record.get("timestamp", record.get("time")))

            content = self._clean_text(str(content))
            if content:
                messages.append(ChatMessage(
                    sender=str(sender),
                    content=content,
                    timestamp=float(timestamp) if timestamp else None,
                    platform=self.platform,
                ))

        return messages

    def _import_txt(self, input_path: str) -> List[ChatMessage]:
        """Import from WeChat TXT export format."""
        messages = []
        pattern = re.compile(
            r"(\d{4}[-/]\d{2}[-/]\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?)\n(.+)",
            re.MULTILINE,
        )

        with open(input_path, "r", encoding="utf-8") as f:
            content = f.read()

        for match in pattern.finditer(content):
            timestamp_str, sender, text = match.groups()
            text = self._clean_text(text)
            if text:
                messages.append(ChatMessage(
                    sender=sender.strip(),
                    content=text,
                    platform=self.platform,
                ))

        return messages


class TelegramImporter(BaseImporter):
    """Import Telegram chat history (JSON export)."""

    def __init__(self):
        super().__init__()
        self.platform = Platform.TELEGRAM

    def import_data(self, input_path: str) -> List[ChatMessage]:
        """Import from Telegram JSON export (result.json)."""
        messages = []
        with open(input_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        records = data.get("messages", data if isinstance(data, list) else [])

        for record in records:
            if not isinstance(record, dict):
                continue

            # Skip service messages
            if record.get("type") == "service" or record.get("action"):
                continue

            sender = record.get("from", record.get("from_id", "Unknown"))
            if isinstance(sender, dict):
                sender = sender.get("name", sender.get("id", "Unknown"))

            content = record.get("text", "")
            if isinstance(content, list):
                # Handle rich text format
                parts = []
                for part in content:
                    if isinstance(part, str):
                        parts.append(part)
                    elif isinstance(part, dict):
                        parts.append(part.get("text", ""))
                content = "".join(parts)

            content = self._clean_text(str(content))
            timestamp = record.get("date", record.get("date_unixtime"))

            if content:
                messages.append(ChatMessage(
                    sender=str(sender),
                    content=content,
                    timestamp=float(timestamp) if timestamp else None,
                    platform=self.platform,
                ))

        return messages


class QQImporter(BaseImporter):
    """Import QQ chat history."""

    def __init__(self):
        super().__init__()
        self.platform = Platform.QQ

    def import_data(self, input_path: str) -> List[ChatMessage]:
        """Import from QQ exported format."""
        messages = []
        with open(input_path, "r", encoding="utf-8") as f:
            content = f.read()

        # QQ export format: timestamp sender\n message content
        pattern = re.compile(
            r"(\d{4}[-/]\d{2}[-/]\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?)\n(.+?)(?=\n\d{4}[-/]|$)",
            re.DOTALL,
        )

        for match in pattern.finditer(content):
            _, sender, text = match.groups()
            text = self._clean_text(text)
            if text:
                messages.append(ChatMessage(
                    sender=sender.strip(),
                    content=text,
                    platform=self.platform,
                ))

        return messages


class WhatsAppImporter(BaseImporter):
    """Import WhatsApp chat history (TXT export)."""

    def __init__(self):
        super().__init__()
        self.platform = Platform.WHATSAPP

    def import_data(self, input_path: str) -> List[ChatMessage]:
        """Import from WhatsApp TXT export."""
        messages = []
        with open(input_path, "r", encoding="utf-8") as f:
            content = f.read()

        # WhatsApp format: [1/1/24, 12:00:00] Name: message
        pattern = re.compile(
            r"\[(\d{1,2}/\d{1,2}/\d{2,4},?\s+\d{1,2}:\d{2}(?::\d{2})?)\]\s*(.+?):\s*(.+)",
            re.DOTALL,
        )

        for match in pattern.finditer(content):
            _, sender, text = match.groups()
            text = self._clean_text(text)
            if text:
                messages.append(ChatMessage(
                    sender=sender.strip(),
                    content=text,
                    platform=self.platform,
                ))

        return messages


class GenericImporter(BaseImporter):
    """Generic importer for unstructured chat data."""

    def __init__(self):
        super().__init__()
        self.platform = Platform.GENERIC

    def import_data(self, input_path: str) -> List[ChatMessage]:
        """Import from generic text file."""
        from ..core.parser import ChatParser
        return ChatParser.parse(input_path, self.platform)


def get_importer(platform: str) -> BaseImporter:
    """Get the appropriate importer for a platform."""
    importers = {
        "wechat": WechatImporter,
        "telegram": TelegramImporter,
        "qq": QQImporter,
        "whatsapp": WhatsAppImporter,
        "generic": GenericImporter,
    }
    importer_class = importers.get(platform.lower(), GenericImporter)
    return importer_class()
