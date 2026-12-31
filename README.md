# ticket-trends

A Python and SQL tool that turns a list of support tickets into three answers a support team can act on.

**[Try it in your browser](https://shubhamheerekar.github.io/demo.html#ticket-trends)**

![Output from the sample data](docs/output.png)

## Contents

- [The problem](#the-problem)
- [How it works](#how-it-works)
- [Run it](#run-it)
- [Limits](#limits)
- [Tests](#tests)

## The problem

I worked in SaaS product support for two years. I think every support team should be able to answer these from its own ticket export:

| Question | Why it matters |
|---|---|
| What do people keep asking about? | Those topics need a help article |
| How much longer does an escalated ticket take? | It shows what passing a ticket on costs |
| Which open tickets are oldest? | Those customers have waited longest |

## How it works

1. Python loads the ticket file (CSV) into a small SQLite database.
2. Each question is answered by a plain SQL file in `queries/`.
3. The answers are printed as tables.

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
