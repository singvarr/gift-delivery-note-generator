from dataclasses import dataclass


@dataclass
class GiftProperty:
    name: str
    gift: str
    keywords: list[str]
    comment: str
    priority: int = 0