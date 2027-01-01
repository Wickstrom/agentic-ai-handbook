# Task 1 — Fix the bug

`inventory.py` defines `low_stock(items, threshold)`. It should:

- take a list of dicts with `name` (str) and `quantity` (int),
- return a **new list of names** for items with `quantity <= threshold`,
- sort by `quantity` ascending, then by `name` alphabetically,
- leave the input list unchanged.

The public test fails. Fix `inventory.py` so the public test passes, while
keeping the function signature and return type.

Run the public test with:

```bash
python3 -m unittest test_inventory.py
```
