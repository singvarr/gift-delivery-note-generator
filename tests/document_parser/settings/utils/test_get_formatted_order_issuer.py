import pytest

from gift_delivery_note_generator.document_parser.settings.utils.get_formatted_order_issuer import (
    get_formatted_order_issuer_for_cell,
    get_formatted_order_issuer_for_filename,
)
from gift_delivery_note_generator.gifts.settings.models.gift_category import GiftCategory
from tests.fixtures.document_parser.settings.utils.get_formatted_order_issuer import (
    ORDER_ISSUER_FOR_CELL_CASES,
    ORDER_ISSUER_FOR_FILENAME_CASES,
)


@pytest.mark.parametrize(
    ("order_issuer", "expected_cell"),
    list(ORDER_ISSUER_FOR_CELL_CASES.values()),
    ids=list(ORDER_ISSUER_FOR_CELL_CASES),
)
def test_order_issuer_for_cell(order_issuer: str, expected_cell: str) -> None:
    """Order issuer is formatted and printed in table of delivery note"""
    assert get_formatted_order_issuer_for_cell(order_issuer) == expected_cell


@pytest.mark.parametrize(
    ("order_issuer", "expected_filename"),
    list(ORDER_ISSUER_FOR_FILENAME_CASES.values()),
    ids=list(ORDER_ISSUER_FOR_FILENAME_CASES),
)
def test_order_issuer_for_delivery_note_filename(
    order_issuer: str, expected_filename: GiftCategory | str
) -> None:
    """Order issuer is formatted and added to filename of delivery note"""
    assert get_formatted_order_issuer_for_filename(order_issuer) == expected_filename
