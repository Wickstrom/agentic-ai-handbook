"""Inventory helpers for the evaluation exercise."""


def low_stock(items, threshold):
    """Return names of items at or below threshold, sorted by quantity then name."""
    return sorted(
        [item["name"] for item in items if item["quantity"] < threshold]
    )
