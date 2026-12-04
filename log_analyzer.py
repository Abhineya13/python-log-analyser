"""Small standard-library log analyser for incident monitoring."""
from collections import Counter
from pathlib import Path
import argparse
import re

PATTERN = re.compile(r"^\[(?P<date>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\] (?P<level>INFO|WARNING|ERROR|DEBUG) (?P<message>.+)$")


def analyse(lines):
    """Return counts and top error messages, ignoring malformed lines."""
    levels = Counter()
    errors = Counter()
    invalid = 0
    for line in lines:
        match = PATTERN.match(line.strip())
        if not match:
            invalid += 1
            continue
        level, message = match.group('level'), match.group('message')
        levels[level] += 1
        if level == 'ERROR':
            errors[message] += 1
    return levels, errors, invalid


def report(lines):
    levels, errors, invalid = analyse(lines)
    total = sum(levels.values())
    output = [f'Valid events: {total}', f'Malformed lines: {invalid}', 'Levels:']
    output += [f'  {level}: {levels[level]}' for level in ('DEBUG', 'INFO', 'WARNING', 'ERROR')]
    output.append('Most common errors:')
    output += [f'  {count}x {message}' for message, count in errors.most_common(3)] or ['  None']
    return '\n'.join(output)


def main():
    parser = argparse.ArgumentParser(description='Summarise application logs')
    parser.add_argument('file', type=Path, help='UTF-8 log file to analyse')
    args = parser.parse_args()
    try:
        print(report(args.file.read_text(encoding='utf-8').splitlines()))
    except OSError as exc:
        parser.exit(1, f'Cannot read file: {exc}\n')


if __name__ == '__main__':
    main()
