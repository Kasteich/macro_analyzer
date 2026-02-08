from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List


@dataclass(frozen=True)
class Record:
    country: str
    year: int
    gdp: float


def load_records(files: Iterable[Path]) -> List[Record]:
    records: List[Record] = []

    for file_path in files:
        with file_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # По ТЗ считаем, что содержимое валидно
                records.append(
                    Record(
                        country=row["country"],
                        year=int(row["year"]),
                        gdp=float(row["gdp"]),
                    )
                )

    return records
