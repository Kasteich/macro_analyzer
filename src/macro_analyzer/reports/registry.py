from __future__ import annotations

from macro_analyzer.reports.average_gdp import AverageGDPReport

REPORTS = {
    AverageGDPReport.name: AverageGDPReport(),
}


def get_report(name: str):
    return REPORTS.get(name)


def available_reports() -> list[str]:
    return sorted(REPORTS.keys())
