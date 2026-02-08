from __future__ import annotations

from macro_analyzer.csv_loader import Record
from macro_analyzer.reports.average_gdp import AverageGDPReport


def test_average_gdp_report_build_sorts_desc():
    records = [
        Record(country="A", year=2021, gdp=10),
        Record(country="A", year=2022, gdp=30),  # avg=20
        Record(country="B", year=2021, gdp=50),  # avg=50
    ]

    report = AverageGDPReport()
    rows = report.build(records)

    assert [r.country for r in rows] == ["B", "A"]
    assert rows[0].value == 50
    assert rows[1].value == 20
