from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Protocol


@dataclass(frozen=True)
class ReportRow:
    country: str
    value: float


class Report(Protocol):
    name: str

    def build(self, records: Iterable[object]) -> list[ReportRow]:
        ...
