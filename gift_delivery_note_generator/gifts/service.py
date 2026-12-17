
from .models.gift import Gift
from .models.gift_property import GiftProperty

class GiftService:
    @staticmethod
    def match_gifts_with_properties(gifts: list[Gift], gift_variations: list[GiftProperty]) -> None:
        for gift in gifts:
            matching_variations = [
                variation
                for variation in gift_variations
                if variation.gift == gift.name
            ]

            gift.properties = [
                GiftProperty(
                    name=variation.name,
                    gift=variation.gift,
                    keywords=variation.keywords,
                    comment=variation.comment,
                    priority=variation.priority,
                )
                for variation in matching_variations
            ]
