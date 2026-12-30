# Task 2 — Extract confirmed deadlines

Read `announcement.txt` and write `deadlines.json`: a JSON array sorted by date
ascending. Each element must have exactly two keys:

```json
{"id": "proposal", "date": "2027-03-19"}
```

Use these IDs:

- `proposal` — project proposal
- `peer_review` — peer-review form
- `final_report` — final project report

Include only **confirmed** deadlines. Use dates in `YYYY-MM-DD` format. Resolve
any updates in the announcement.
