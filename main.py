"""Starter skeleton for Bubble Sort practice."""


def bubble_sort(values: list[int]) -> list[int]:
	"""Return a sorted copy of values using Bubble Sort.

	TODO:
	1) Copy the input list so the original is not modified.
	2) Use nested loops to compare neighbors.
	3) Swap when the left item is greater than the right item.
	4) (Optional) Add an early-exit flag when no swaps happen.
	"""
	sorted_values = values[:]  # Keep original input unchanged.

	# TODO: implement bubble sort passes here.

	return sorted_values


def main() -> None:
	sample_data = [5, 1, 4, 2, 8]
	result = bubble_sort(sample_data)

	print("Original:", sample_data)
	print("Sorted:", result)


if __name__ == "__main__":
	main()
