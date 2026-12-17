from typing import Iterable, Protocol, TypeVar


class HasPriority(Protocol):
    priority: int


T = TypeVar("T", bound=HasPriority)


def sort_by_priority(items: Iterable[T]) -> list[T]:
    return sorted(
        items,
        key=lambda item: (
            item.priority == 0,
            item.priority,
        ),
    )
