"""Small collection of basic list-processing functions."""


def bubble_sort(values):
    """Sort a list in ascending order using the bubble sort algorithm.

    Args:
        values: The list of comparable values to sort in place.

    Returns:
        The sorted list.
    """
    for i in range(len(values) - 1):
        swapped = False

        for j in range(len(values) - 1 - i):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the provided numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)
