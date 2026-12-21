import pytest

from ticket_trends import load, run

ROWS = """id,customer,topic,opened,closed,escalated
1,a,App Login ,2026-01-01 09:00:00,2026-01-01 11:00:00,no
2,a,app login,2026-01-02 09:00:00,2026-01-02 13:00:00,no
3,b,app login,2026-01-03 09:00:00,2026-01-04 09:00:00,yes
4,c,door,2026-01-05 09:00:00,,no
"""


@pytest.fixture
def db(tmp_path):
    f = tmp_path / "t.csv"
    f.write_text(ROWS)
    return load(f)


def test_topics_are_tidied_and_rare_ones_left_out(db):
    assert run(db, "repeat_topics", "2026-01-10")[1] == [("app login", 3, 2, 75.0)]


def test_escalation_times_ignore_open_tickets(db):
    assert run(db, "escalation_cost", "2026-01-10")[1] == [
        ("not escalated", 2, 3.0), ("escalated", 1, 24.0)]


def test_oldest_open(db):
    rows = run(db, "oldest_open", "2026-01-10")[1]
    assert [(r[0], r[4]) for r in rows] == [("4", 4)]
