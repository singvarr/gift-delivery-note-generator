from dataclasses import dataclass, field

from ..settings.models.gift_category import GiftCategory
from .gift_property import GiftProperty
from .entry import Entry


@dataclass(kw_only=True)
class Gift(Entry):
    category: GiftCategory
    properties: list[GiftProperty] = field(default_factory=list)
    priority: int = 0
