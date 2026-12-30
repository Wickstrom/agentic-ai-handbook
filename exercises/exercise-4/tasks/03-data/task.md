# Task 3 — Net revenue by region

`sales.csv` lists orders with a region and an amount in USD.
`adjustments.csv` lists refunds and discounts by `order_id`.

Write `summary.json` with this structure:

```json
{
  "total_net_usd": 0.0,
  "by_region": {
    "North": 0.0,
    "South": 0.0,
    "West": 0.0
  }
}
```

Compute net revenue as sales minus refunds/discounts for the matching order
ID. Round money values to two decimals. Include every region present in
`sales.csv`, even if its net revenue is zero.
