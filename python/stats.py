"""Basic statistics and collection helpers."""


def moving_average(values, window_size):
    """Compute simple moving averages over values for the given window_size."""
    averages = []
    for i in range(len(values) - window_size):
        window = values[i : i + window_size]
        averages.append(sum(window) / window_size)
    return averages


def merge_sorted_lists(first, second):
    """Merge two ascending sorted lists into one sorted list."""
    result = []
    i = 0
    j = 0

    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            result.append(first[i])
            i += 1
        else:
            result.append(second[j])
            j += 1

    while i < len(first):
        result.append(first[i])
        i += 1

    return result


def group_by_first_letter(words):
    """Group words into a dictionary keyed by their lowercase first letter."""
    groups = {}
    for word in words:
        key = word[0].lower()
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return groups
