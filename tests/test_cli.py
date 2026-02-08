from __future__ import annotations

from pathlib import Path

from macro_analyzer.cli import main


def _write_csv(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def test_cli_average_gdp_outputs_table(tmp_path, capsys):
    f1 = tmp_path / "data1.csv"
    f2 = tmp_path / "data2.csv"

    _write_csv(
        f1,
        "country,year,gdp,gdp_growth,inflation,unemployment,population,continent\n"
        "United States,2023,100,2.1,3.4,3.7,339,North America\n"
        "China,2023,50,5.2,2.5,5.2,1425,Asia\n",
    )
    _write_csv(
        f2,
        "country,year,gdp,gdp_growth,inflation,unemployment,population,continent\n"
        "United States,2022,300,2.1,8.0,3.6,338,North America\n",
    )

    code = main(["--files", str(f1), str(f2), "--report", "average-gdp"])
    assert code == 0

    out = capsys.readouterr().out
    # Проверяем, что таблица содержит ожидаемые страны и что США выше Китая по среднему (200 против 50)
    assert "United States" in out
    assert "China" in out

    assert out.find("United States") < out.find("China")


def test_cli_unknown_file_exits_with_error(tmp_path):
    missing = tmp_path / "missing.csv"
    # argparse должен упасть SystemExit при неверном аргументе типа файла
    try:
        main(["--files", str(missing), "--report", "average-gdp"])
        assert False, "Expected SystemExit"
    except SystemExit as e:
        assert e.code != 0
