# Python Log Analyzer

A lightweight command-line log analyser for quickly summarising service health and repeated errors. Built using Python's standard library, with unit tests.

## Run

```bash
python log_analyzer.py sample.log
```

## Test

```bash
python -m unittest discover -s tests -v
```

## Log format

```text
[2026-12-04 09:02:12] ERROR Connection timeout
```

Accepted levels are `DEBUG`, `INFO`, `WARNING`, and `ERROR`. Malformed lines are counted rather than crashing the program.

## Features
- Counts log events by severity
- Identifies the top three recurring error messages
- Reports malformed records
- Zero external dependencies
- Automated unit tests

## Future improvements
- JSON output and severity filters
- Analyse multiple files and detect unusual error spikes
