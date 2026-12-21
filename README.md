# ticket-trends

I worked in SaaS product support for two years. These are three questions I think every support
team should be able to answer from its own ticket export:

1. What do people keep asking about? Those topics need a help article.
2. How much longer does an escalated ticket take?
3. Which open tickets are oldest?

Python loads the CSV into SQLite, and each answer is a plain SQL file in `queries/`.

## Run it

Needs Python 3.9 or later and nothing else.

```bash
python ticket_trends.py sample/tickets.csv --today 2026-12-21
```

Sample output:

```text
What do people keep asking about?
  topic          tickets  customers  pct_of_all
  app login      14       10         35.0
  parcel locker  9        8          22.5
  door access    8        6          20.0
  guest pass     5        4          12.5
  payment query  3        3          7.5

What does an escalation cost in time?
  route          closed_tickets  avg_hours
  not escalated  25              11.8
  escalated      8               52.1

Which open tickets are oldest?
  id    customer  topic          opened               days_open
  T006  flat-07   guest pass     2026-11-06 16:00:00  44
  T012  flat-23   parcel locker  2026-11-13 21:00:00  37
  T013  flat-10   app login      2026-11-14 17:00:00  36
  T021  flat-18   parcel locker  2026-11-20 08:00:00  30
  T026  flat-19   app login      2026-11-26 06:00:00  24
```

## Limits

- It expects one topic per ticket, chosen by a person. It doesn't read the ticket text.
- Times are clock hours, so nights and weekends count.

The sample tickets are made up. None of them come from an employer or a customer.

## Tests

```bash
pip install pytest
python -m pytest
```
