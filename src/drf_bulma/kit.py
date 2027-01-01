"""What is particular to Bulma."""

from collections.abc import Callable
from typing import Any

# Option: its default and the values that it can have
OPTIONS: dict[str, tuple[Any, tuple[str, ...]]] = {}


def stylesheet(option: Callable[[str], Any]) -> str:
    return "drf_bulma/css/bulma.css"
