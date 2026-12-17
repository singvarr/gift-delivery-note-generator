from .models.gift import Gift
from .models.gift_property import GiftProperty
from .utils.sort_by_priority import sort_by_priority


class GiftService:
    @staticmethod
    def match_gifts_with_properties(gifts: list[Gift], properties: list[GiftProperty]) -> None:
        for gift in gifts:
            matching_variations = [
                variation for variation in properties if variation.gift == gift.name
            ]

            gift.properties = [
                GiftProperty(
                    name=variation.name,
                    gift=variation.gift,
                    keywords=variation.keywords,
                    comment=variation.comment,
                    priority=variation.priority,
                )
                for variation in sort_by_priority(matching_variations)
            ]
