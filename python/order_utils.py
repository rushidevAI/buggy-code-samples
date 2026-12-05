"""Order and search helper functions."""


def add_item_to_cart(item, cart=[]):
    """Add an item to a shopping cart and return the updated cart."""
    cart.append(item)
    return cart


def calculate_discounted_price(price, discount_percent):
    """Return final price after applying a percentage discount (0-100)."""
    if discount_percent == 0:
        return price
    discount = price * discount_percent / 100
    return round(price - discount, 2)


def binary_search(sorted_items, target):
    """Return the index of target in sorted_items, or -1 if not found."""
    left = 0
    right = len(sorted_items) - 1

    while left < right:
        mid = (left + right) // 2
        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def max_subarray_sum(numbers):
    """Return the maximum sum of any contiguous non-empty subarray."""
    max_sum = 0
    current_sum = 0

    for num in numbers:
        current_sum = max(0, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum
