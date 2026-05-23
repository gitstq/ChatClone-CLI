"""Chat history parser - supports multiple input formats."""

import json
import csv
import re
from pathlib import Path
from typing import List, Optional, Dict
from ..core.models import ChatMessage, Platform


class ChatParser:
    """Parse chat history from various file formats."""

    @staticmethod
    def detect_format(file_path: str) -> str:
        """Detect the file format based on extension and content."""
        path = Path(file_path)
        ext = path.suffix.lower()

        if ext == ".json":
            return "json"
        elif ext == ".csv":
            return "csv"
        elif ext in (".txt", ".log", ".text"):
            return "txt"
        else:
            # Try to detect by reading first bytes
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    first_line = f.readline().strip()
                    if first_line.startswith("[") or first_line.startswith("{"):
                        return "json"
                    elif "," in first_line and not first_line.startswith("["):
                        return "csv"
                    return "txt"
            except Exception:
                return "txt"

    @staticmethod
    def parse(file_path: str, platform: Platform = Platform.GENERIC) -> List[ChatMessage]:
        """Parse chat history from a file."""
        fmt = ChatParser.detect_format(file_path)

        parsers = {
            "json": ChatParser._parse_json,
            "csv": ChatParser._parse_csv,
            "txt": ChatParser._parse_txt,
        }

        parser = parsers.get(fmt, ChatParser._parse_txt)
        return parser(file_path, platform)

    @staticmethod
    def _parse_json(file_path: str, platform: Platform) -> List[ChatMessage]:
        """Parse JSON format chat history."""
        messages = []
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Handle different JSON structures
        if isinstance(data, list):
            items = data
        elif isinstance(data, dict):
            # Try common keys
            for key in ("messages", "chats", "conversations", "data", "history"):
                if key in data:
                    items = data[key]
                    break
            else:
                items = [data]
        else:
            return messages

        for item in items:
            if not isinstance(item, dict):
                continue

            # Try various field names
            sender = (
                item.get("sender") or item.get("from") or item.get("name") or
                item.get("user") or item.get("author") or item.get("who") or "Unknown"
            )
            content = (
                item.get("content") or item.get("text") or item.get("message") or
                item.get("body") or item.get("msg") or ""
            )
            timestamp = item.get("timestamp") or item.get("time") or item.get("date") or item.get("ts")

            if isinstance(timestamp, (int, float)):
                ts = float(timestamp)
            elif isinstance(timestamp, str):
                try:
                    ts = float(timestamp)
                except ValueError:
                    ts = None
            else:
                ts = None

            if content and isinstance(content, str) and content.strip():
                messages.append(ChatMessage(
                    sender=str(sender),
                    content=content.strip(),
                    timestamp=ts,
                    platform=platform,
                ))

        return messages

    @staticmethod
    def _parse_csv(file_path: str, platform: Platform) -> List[ChatMessage]:
        """Parse CSV format chat history."""
        messages = []
        with open(file_path, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)

            for row in reader:
                sender = (
                    row.get("sender") or row.get("from") or row.get("name") or
                    row.get("user") or row.get("author") or "Unknown"
                )
                content = (
                    row.get("content") or row.get("text") or row.get("message") or
                    row.get("body") or ""
                )

                if content and content.strip():
                    messages.append(ChatMessage(
                        sender=str(sender),
                        content=content.strip(),
                        platform=platform,
                    ))

        return messages

    @staticmethod
    def _parse_txt(file_path: str, platform: Platform) -> List[ChatMessage]:
        """Parse plain text format chat history.

        Supports common formats:
        - [2024-01-01 12:00] Name: Message
        - 2024/01/01 12:00:00 Name: Message
        - Name: Message
        - <Name> Message
        """
        messages = []
        patterns = [
            # [timestamp] Name: Message
            re.compile(
                r"\[(\d{4}[-/]\d{2}[-/]\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\]\s*(.+?):\s*(.+)",
                re.DOTALL,
            ),
            # timestamp Name: Message
            re.compile(
                r"(\d{4}[-/]\d{2}[-/]\d{2}\s+\d{2}:\d{2}(?::\d{2})?)\s+(.+?):\s*(.+)",
                re.DOTALL,
            ),
            # <Name> Message
            re.compile(r"<(.+?)>\s*(.+)", re.DOTALL),
            # Name: Message (simplest format)
            re.compile(r"^([^:\n]{1,30}):\s*(.+)$", re.MULTILINE),
        ]

        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        lines = content.split("\n")
        current_sender = None
        current_content = []

        for line in lines:
            line = line.strip()
            if not line:
                if current_sender and current_content:
                    text = " ".join(current_content).strip()
                    if text:
                        messages.append(ChatMessage(
                            sender=current_sender,
                            content=text,
                            platform=platform,
                        ))
                    current_content = []
                continue

            matched = False
            for pattern in patterns:
                match = pattern.match(line)
                if match:
                    # Save previous message
                    if current_sender and current_content:
                        text = " ".join(current_content).strip()
                        if text:
                            messages.append(ChatMessage(
                                sender=current_sender,
                                content=text,
                                platform=platform,
                            ))

                    groups = match.groups()
                    if len(groups) == 3:
                        current_sender = groups[1].strip()
                        current_content = [groups[2].strip()]
                    elif len(groups) == 2:
                        current_sender = groups[0].strip()
                        current_content = [groups[1].strip()]
                    matched = True
                    break

            if not matched and current_sender:
                current_content.append(line)

        # Don't forget the last message
        if current_sender and current_content:
            text = " ".join(current_content).strip()
            if text:
                messages.append(ChatMessage(
                    sender=current_sender,
                    content=text,
                    platform=platform,
                ))

        return messages

    @staticmethod
    def parse_sample_data() -> List[ChatMessage]:
        """Generate sample chat data for demo purposes."""
        samples = [
            ChatMessage("Alice", "哈哈，今天天气真好啊！☀️", platform=Platform.GENERIC),
            ChatMessage("Bob", "是啊，难得的好天气，要不要出去走走？"),
            ChatMessage("Alice", "好主意！我们去公园吧～我已经迫不及待了哈哈哈"),
            ChatMessage("Bob", "行，那下午两点老地方见？"),
            ChatMessage("Alice", "没问题！我带点零食过去 🍪"),
            ChatMessage("Bob", "好的，我带饮料 😄"),
            ChatMessage("Alice", "对了，你最近在忙什么呀？感觉好久没聊天了"),
            ChatMessage("Bob", "最近在学Python，想做一个有意思的小项目"),
            ChatMessage("Alice", "哇塞，Python啊！厉害厉害 👍 我之前也想学来着"),
            ChatMessage("Bob", "其实不难的，我可以教你呀～"),
            ChatMessage("Alice", "真的吗？！太好了！那下次见面你教我！"),
            ChatMessage("Bob", "没问题，包在我身上 😎"),
            ChatMessage("Alice", "你太靠谱了！感动哭哭 😭"),
            ChatMessage("Bob", "哈哈别夸张了...对了，你上次说的那个电影看了吗？"),
            ChatMessage("Alice", "看了看了！超好看的！强烈推荐！剧情反转太绝了"),
            ChatMessage("Bob", "那我今晚看看，你打几分？"),
            ChatMessage("Alice", "9分！扣一分是因为有点短...不过瑕不掩瑜！"),
            ChatMessage("Bob", "好的好的，期待期待 🍿"),
            ChatMessage("Alice", "看完告诉我你的感受哦～不许剧透给别人！"),
            ChatMessage("Bob", "放心吧我嘴最严了 😏"),
            ChatMessage("Alice", "那就好哈哈哈，我去准备下午的零食了，回聊！"),
            ChatMessage("Bob", "好的，下午见！拜拜～"),
            ChatMessage("Alice", "拜拜！开心开心 🎉"),
        ]
        return samples
