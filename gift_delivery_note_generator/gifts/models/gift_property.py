from dataclasses import dataclass
from typing import Optional


@dataclass
class GiftProperty:
    name: str
    gift: str
    keywords: list[str]
    comment: Optional[str]
    priority: int = 0
