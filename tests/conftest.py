# The package has a circular import (app <-> document_parser) that only resolves when
# `app` is imported first, as main.py does. Mirror that order so tests can import any module.
import gift_delivery_note_generator.app  # noqa: F401
