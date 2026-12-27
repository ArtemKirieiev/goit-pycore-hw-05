"""Homework 5, task 2: sum real numbers found in a text by a generator."""

import re
from collections.abc import Callable, Generator

# \b is a word boundary: the number must not touch letters, digits or '_'
NUMBER_PATTERN = r"\b\d+\.\d+\b"


def generate_numbers(text: str) -> Generator[float, None, None]:
    """
    Yield all separate real numbers found in the text.

    Only numbers with a fractional part are matched, e.g. '324.00'.
    Integers ('500') and numbers joined with letters ('20.2and',
    'id45.55') are ignored.

    Parameters
    ----------
    text : str
        Text to search for numbers.

    Yields
    ------
    float
        Next number found in the text.
    """
    # finditer returns matches one by one, without building a full list
    for match in re.finditer(NUMBER_PATTERN, text):
        yield float(match.group())


def sum_profit(
    text: str,
    func: Callable[[str], Generator[float, None, None]],
) -> float:
    """
    Calculate the sum of all numbers that `func` extracts from the text.

    Parameters
    ----------
    text : str
        Text containing numbers.
    func : Callable[[str], Generator[float, None, None]]
        Generator function that yields numbers from the text.

    Returns
    -------
    float
        Sum of all numbers, 0 if there are none.
    """
    return sum(func(text))


def main() -> None:
    """Run a demo of sum_profit on the text with edge cases."""
    # Valid: 20.12, 12.28, 2.9, 0.2, 5.5 (followed by a full stop)
    # Invalid: '20.2and', '333.', '2', 'or4.4'
    text = (
        "20.12 or 20.2and 12.28 . 333. and 2.9 or 0.2 "
        "and 2 or4.4 and 5.5."
    )

    total_income = sum_profit(text, generate_numbers)
    print(f"Total income: {total_income}")


if __name__ == "__main__":
    main()