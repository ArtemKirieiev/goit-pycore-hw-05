"""Homework 5, task 3: log file statistics by logging level."""

import sys
from collections import Counter

from colorama import Fore, init

HEADER_LEVEL = "Log level"
HEADER_COUNT = "Count"

# Levels that are not listed here are printed in the default color
LEVEL_COLORS = {
    "ERROR": Fore.RED,
    "INFO": Fore.BLUE,
    "WARNING": Fore.YELLOW,
}


def parse_log_line(line: str) -> dict[str, str]:
    """
    Parse a log line into its components.

    Parameters
    ----------
    line : str
        Line in the format 'date time LEVEL message'.

    Returns
    -------
    dict[str, str]
        Dictionary with keys 'date', 'time', 'level' and 'message'.
        The level is converted to upper case.

    Raises
    ------
    ValueError
        If the line has fewer than four parts.
    """
    # maxsplit=3 keeps the whole message as one string
    date, time, level, message = line.strip().split(maxsplit=3)

    return {
        "date": date,
        "time": time,
        "level": level.upper(),
        "message": message,
    }


def load_logs(file_path: str) -> list[dict[str, str]]:
    """
    Read and parse all records from a log file.

    Empty lines are skipped. Lines with an invalid format are skipped
    with a warning, so one bad line does not discard the whole file.

    Parameters
    ----------
    file_path : str
        Absolute or relative path to a UTF-8 log file.

    Returns
    -------
    list[dict[str, str]]
        Parsed log records. Empty list if the file cannot be read.
    """
    logs = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                if not line.strip():
                    continue
                try:
                    logs.append(parse_log_line(line))
                except ValueError:
                    print(f"Warning: line {line_number} skipped, "
                          "invalid format.")
    except FileNotFoundError:
        print(f"Error: file '{file_path}' not found.")
        return []
    except UnicodeDecodeError:
        # Raised while reading lines, so the inner except can't catch it
        print(f"Error: file '{file_path}' is not in UTF-8 encoding.")
        return []
    except OSError as error:
        # Other reading problems: no permission, path is a directory, etc.
        print(f"Error: cannot read '{file_path}': {error}")
        return []

    return logs


def filter_logs_by_level(
    logs: list[dict[str, str]],
    level: str,
) -> list[dict[str, str]]:
    """
    Select log records of the given level.

    Parameters
    ----------
    logs : list[dict[str, str]]
        Parsed log records.
    level : str
        Logging level, case-insensitive.

    Returns
    -------
    list[dict[str, str]]
        Records whose level matches `level`.
    """
    level = level.upper()
    return [log for log in logs if log["level"] == level]


def count_logs_by_level(logs: list[dict[str, str]]) -> dict[str, int]:
    """
    Count log records for each level found in the logs.

    Parameters
    ----------
    logs : list[dict[str, str]]
        Parsed log records.

    Returns
    -------
    dict[str, int]
        Level -> number of records.
    """
    return dict(Counter(log["level"] for log in logs))


def display_log_counts(counts: dict[str, int]) -> None:
    """
    Print the number of records for each level as a table.

    Parameters
    ----------
    counts : dict[str, int]
        Level -> number of records.

    Returns
    -------
    None
    """
    # The first column must fit the header and the longest level name
    width = max([len(HEADER_LEVEL)] + [len(level) for level in counts])

    print(f"{HEADER_LEVEL:<{width}} | {HEADER_COUNT}")
    print(f"{'-' * width}-|-{'-' * len(HEADER_COUNT)}")

    # One print per row: autoreset restores the color only after print()
    for level, count in counts.items():
        color = LEVEL_COLORS.get(level, "")
        print(f"{color}{level:<{width}} | {count}")


def main() -> None:
    """Show log statistics and, optionally, records of one level."""
    init(autoreset=True)

    # sys.argv: script name, log file path, optional logging level
    if len(sys.argv) not in (2, 3):
        print("Usage: python task_3.py <log_file> [log_level]")
        sys.exit(1)

    logs = load_logs(sys.argv[1])
    if not logs:
        print("No log records to analyze.")
        sys.exit(1)

    display_log_counts(count_logs_by_level(logs))

    if len(sys.argv) == 3:
        level = sys.argv[2].upper()
        filtered_logs = filter_logs_by_level(logs, level)

        if not filtered_logs:
            print(f"\nNo records with level '{level}'.")
            return

        print(f"\nLog details for level '{level}':")
        for log in filtered_logs:
            print(f"{log['date']} {log['time']} "
                  f"{log['level']} {log['message']}")


if __name__ == "__main__":
    main()