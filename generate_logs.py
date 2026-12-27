"""Generate test log files for homework 5, task 3."""

SAMPLE_LOG = """\
2024-01-22 08:30:01 INFO User logged in successfully.
2024-01-22 08:45:23 DEBUG Attempting to connect to the database.
2024-01-22 09:00:45 ERROR Database connection failed.
2024-01-22 09:15:10 INFO Data export completed.
2024-01-22 10:30:55 WARNING Disk usage above 80%.
2024-01-22 11:05:00 DEBUG Starting data backup process.
2024-01-22 11:30:15 ERROR Backup process failed.
2024-01-22 12:00:00 INFO User logged out.
2024-01-22 12:45:05 DEBUG Checking system health.
2024-01-22 13:30:30 INFO Scheduled maintenance.
"""

# An empty line, a line without a level and a non-standard level
BROKEN_LOG = """\
2024-01-22 08:30:01 INFO User logged in successfully.

broken line
2024-01-22 09:00:45 CRITICAL Server is down.
"""


def write_file(file_path: str, content: str) -> None:
    """
    Write text to a UTF-8 file.

    Parameters
    ----------
    file_path : str
        Path to the file to create. An existing file is overwritten.
    content : str
        Text to write.

    Returns
    -------
    None
    """
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)
    print(f"{file_path} created.")


def main() -> None:
    """Create the sample log file and a file with invalid lines."""
    write_file("logfile.log", SAMPLE_LOG)
    write_file("broken.log", BROKEN_LOG)


if __name__ == "__main__":
    main()