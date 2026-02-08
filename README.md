## Macro Analyzer

Консольный скрипт для обработки CSV-файлов с макроэкономическими данными по странам  
и формирования отчётов в виде таблицы.

На данный момент реализован отчёт со средним ВВП (GDP) по странам.

---

## Установка

Создать и активировать виртуальное окружение:

```bash
python -m venv .venv
```

#### Linux / macOS
```bash
source .venv/bin/activate
```
#### Windows
```bash
.venv\Scripts\activate  
```

## Установить зависимости и пакет:
```bash
pip install -r requirements.txt
pip install -e .
```
## Запуск
#### Пример запуска отчёта со средним ВВП по странам:
```bash
python -m macro_analyzer.cli --files economic1.csv economic2.csv --report average-gdp
```

## Тесты и покрытие
#### Запуск тестов:
```bash
pytest
```
#### Запуск тестов с измерением покрытия:
```bash
pytest --cov=macro_analyzer --cov-report=term-missing
```

## Архитектура и расширение

#### Проект построен с учётом возможности добавления новых отчётов.

### Чтобы добавить новый отчёт:

- Создать файл с реализацией отчёта в `src/macro_analyzer/reports/`

- Реализовать класс с атрибутом name и методом build

- Зарегистрировать отчёт в `reports/registry.py`

- После этого новый отчёт будет доступен через параметр `--report`

## Примеры запуска

- Запуск CLI: `screenshots/run_cli.png`
- Тесты: `screenshots/pytest.png`
- Покрытие: `screenshots/coverage.png`
