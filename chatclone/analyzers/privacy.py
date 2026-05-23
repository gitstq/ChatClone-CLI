"""Privacy sanitizer - removes sensitive information from chat data."""

import re
from typing import List, Tuple
from ..core.models import ChatMessage


# Chinese phone number pattern
PHONE_PATTERN = re.compile(
    r"(?:\+?86[-\s]?)?1[3-9]\d[-\s]?\d{4}[-\s]?\d{4}"
)

# Chinese ID card pattern
ID_CARD_PATTERN = re.compile(r"\d{17}[\dXx]")

# Email pattern
EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")

# Bank card pattern (simplified)
BANK_CARD_PATTERN = re.compile(r"\d{16,19}")

# IP address pattern
IP_PATTERN = re.compile(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")

# Chinese address pattern (simplified)
ADDRESS_PATTERN = re.compile(
    r"(?:北京市|上海市|天津市|重庆市|广东省|浙江省|江苏省|四川省|湖北省|湖南省|"
    r"山东省|河南省|河北省|福建省|安徽省|陕西省|辽宁省|吉林省|黑龙江省|江西省|"
    r"山西省|贵州省|云南省|广西|海南省|甘肃省|青海省|内蒙古自治区|宁夏|新疆|西藏)"
    r".{2,20}(?:路|街|道|巷|弄|号|栋|楼|室|层|区|县|市|镇|村)"
)

# WeChat ID pattern
WECHAT_ID_PATTERN = re.compile(r"wx[a-zA-Z0-9_]{6,20}")

# Common sensitive keywords
SENSITIVE_KEYWORDS = [
    "密码", "password", "身份证号", "id card", "银行卡号", "bank card",
    "信用卡", "credit card", "验证码", "verification code", "otp",
    "社保号", "护照号", "passport",
]


class PrivacySanitizer:
    """Sanitize sensitive information from chat messages."""

    def __init__(self, mask_char: str = "*"):
        self.mask_char = mask_char
        self.stats = {
            "phones_masked": 0,
            "emails_masked": 0,
            "id_cards_masked": 0,
            "bank_cards_masked": 0,
            "ips_masked": 0,
            "addresses_masked": 0,
            "wechat_ids_masked": 0,
            "keywords_masked": 0,
        }

    def sanitize(self, messages: List[ChatMessage]) -> List[ChatMessage]:
        """Remove sensitive information from messages."""
        sanitized = []
        for msg in messages:
            content = msg.content
            content = self._mask_phones(content)
            content = self._mask_emails(content)
            content = self._mask_id_cards(content)
            content = self._mask_bank_cards(content)
            content = self._mask_ips(content)
            content = self._mask_addresses(content)
            content = self._mask_wechat_ids(content)
            content = self._mask_sensitive_keywords(content)
            sanitized.append(ChatMessage(
                sender=msg.sender,
                content=content,
                timestamp=msg.timestamp,
                platform=msg.platform,
            ))
        return sanitized

    def _mask_phones(self, text: str) -> str:
        """Mask phone numbers, keeping first 3 and last 4 digits."""
        def mask(match):
            phone = match.group()
            self.stats["phones_masked"] += 1
            if len(phone) >= 11:
                return phone[:3] + self.mask_char * 4 + phone[-4:]
            return self.mask_char * len(phone)
        return PHONE_PATTERN.sub(mask, text)

    def _mask_emails(self, text: str) -> str:
        """Mask email addresses."""
        def mask(match):
            email = match.group()
            self.stats["emails_masked"] += 1
            parts = email.split("@")
            if len(parts) == 2:
                name = parts[0]
                if len(name) > 2:
                    return name[0] + self.mask_char * (len(name) - 2) + name[-1] + "@" + parts[1]
                return self.mask_char * len(name) + "@" + parts[1]
            return self.mask_char * len(email)
        return EMAIL_PATTERN.sub(mask, text)

    def _mask_id_cards(self, text: str) -> str:
        """Mask ID card numbers."""
        def mask(match):
            self.stats["id_cards_masked"] += 1
            card = match.group()
            return card[:4] + self.mask_char * 11 + card[-4:]
        return ID_CARD_PATTERN.sub(mask, text)

    def _mask_bank_cards(self, text: str) -> str:
        """Mask bank card numbers."""
        def mask(match):
            self.stats["bank_cards_masked"] += 1
            card = match.group()
            return card[:4] + self.mask_char * (len(card) - 8) + card[-4:]
        return BANK_CARD_PATTERN.sub(mask, text)

    def _mask_ips(self, text: str) -> str:
        """Mask IP addresses."""
        def mask(match):
            self.stats["ips_masked"] += 1
            return self.mask_char * 3 + "." + self.mask_char * 3 + "." + self.mask_char * 3 + ".xxx"
        return IP_PATTERN.sub(mask, text)

    def _mask_addresses(self, text: str) -> str:
        """Mask addresses."""
        def mask(match):
            self.stats["addresses_masked"] += 1
            addr = match.group()
            return addr[:3] + self.mask_char * (len(addr) - 3)
        return ADDRESS_PATTERN.sub(mask, text)

    def _mask_wechat_ids(self, text: str) -> str:
        """Mask WeChat IDs."""
        def mask(match):
            self.stats["wechat_ids_masked"] += 1
            return "[微信ID已隐藏]"
        return WECHAT_ID_PATTERN.sub(mask, text)

    def _mask_sensitive_keywords(self, text: str) -> str:
        """Mask context around sensitive keywords."""
        for keyword in SENSITIVE_KEYWORDS:
            if keyword.lower() in text.lower():
                # Mask 10 characters after the keyword
                pattern = re.compile(
                    re.escape(keyword) + r".{0,10}",
                    re.IGNORECASE,
                )
                text = pattern.sub(
                    lambda m: m.group()[:len(keyword)] + self.mask_char * (len(m.group()) - len(keyword)),
                    text,
                )
                self.stats["keywords_masked"] += 1
        return text

    def get_stats(self) -> dict:
        """Return sanitization statistics."""
        total = sum(self.stats.values())
        return {
            **self.stats,
            "total_masked": total,
        }
