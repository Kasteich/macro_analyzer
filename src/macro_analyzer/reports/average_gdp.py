from __future__ import annotations

from collections import defaultdict
from statistics import mean
from typing import Iterable, Dict, List

from macro_analyzer.csv_loader import Record
from macro_analyzer.reports.base import ReportRow


class AverageGDPReport:
    name = "average-gdp"

    def build(self, records: Iterable[Record]) -> List[ReportRow]:
        by_country: Dict[str, List[float]] = defaultdict(list)

        for r in records:
            by_country[r.country].append(r.gdp)

        rows = [ReportRow(country=c, value=mean(values)) for c, values in by_country.items()]
        rows.sort(key=lambda x: x.value, reverse=True)
        return rows
