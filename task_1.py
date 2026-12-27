"""Homework 5, task 1: Fibonacci numbers with a cache kept in a closure."""

from collections.abc import Callable


def caching_fibonacci() -> Callable[[int], int]:
    """
    Create a recursive Fibonacci function with memoization.

    The returned function is a closure: it keeps a reference to the
    ``cache`` dictionary created here, so computed values are remembered
    between calls.

    Returns
    -------
    Callable[[int], int]
        Function ``fibonacci(n)`` that returns the n-th Fibonacci number.
    """
    # Lives as long as the returned function: n -> F(n)
    cache: dict[int, int] = {}

    def fibonacci(n: int) -> int:
        """
        Return the n-th Fibonacci number, using the cache when possible.

        Parameters
        ----------
        n : int
            Index of the Fibonacci number. Values ``n <= 0`` give 0.

        Returns
        -------
        int
            The n-th Fibonacci number.
        """
        # Base cases: they stop the recursion
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # Already computed: return it without any recursive calls
        if n in cache:
            return cache[n]

        # Compute recursively and remember the result for future calls.
        # cache is only modified, not reassigned, so nonlocal isn't needed
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


def main() -> None:
    """Run a demo of caching_fibonacci."""
    fib = caching_fibonacci()

    print(fib(10))  # 55
    print(fib(15))  # 610: F(2)..F(10) are taken from the cache
    print(fib(15))  # 610: returned straight from the cache


if __name__ == "__main__":
    main()