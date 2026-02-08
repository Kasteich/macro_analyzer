from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Sequence

from tabulate import tabulate

from macro_analyzer.csv_loader import load_records
from macro_analyzer.reports.registry import available_reports, get_report


def _existing_file(path_str: str) -> Path:
    p = Path(path_str)
    if not p.exists():
        raise argparse.ArgumentTypeError(f"File does not exist: {path_str}")
    if not p.is_file():
        raise argparse.ArgumentTypeError(f"Not a file: {path_str}")
    return p


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="macro_analyzer",
        description="Process macroeconomic CSV files and build reports.",
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        type=_existing_file,
        help="Paths to CSV files",
    )
    parser.add_argument(
        "--report",
        required=True,
        choices=available_reports(),
        help="Report name",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    report = get_report(args.report)
    if report is None:
        # страховка
        print(f"Unknown report: {args.report}", file=sys.stderr)
        return 2

    records = load_records(args.files)
    rows = report.build(records)

    table = tabulate(
        [(r.country, r.value) for r in rows],
        headers=["country", "average_gdp"],
        tablefmt="github",
        floatfmt=".2f",
    )
    print(table)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
