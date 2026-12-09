from contextlib import closing

import pytest

from ledger.store import Record, add_record, connect, list_all, list_recent


@pytest.fixture
def conn(tmp_path):
    with closing(connect(tmp_path / "test.db")) as connection:
        yield connection


def test_add_record_returns_record_with_id(conn):
    record = add_record(conn, 1250, "午饭", "餐饮", "2026-12-01")
    assert record == Record(1, 1250, "午饭", "餐饮", "2026-12-01")


def test_ids_increase(conn):
    first = add_record(conn, 100, "a", "其他", "2026-12-01")
    second = add_record(conn, 200, "b", "其他", "2026-12-01")
    assert second.id == first.id + 1


def test_records_survive_reopen(tmp_path):
    path = tmp_path / "test.db"
    with closing(connect(path)) as first:
        add_record(first, 1250, "午饭", "餐饮", "2026-12-01")
    with closing(connect(path)) as second:
        assert [r.note for r in list_all(second)] == ["午饭"]


def test_list_recent_is_newest_first(conn):
    add_record(conn, 100, "早", "餐饮", "2026-12-01")
    add_record(conn, 200, "晚", "餐饮", "2026-12-03")
    add_record(conn, 300, "中", "餐饮", "2026-12-02")
    assert [r.note for r in list_recent(conn)] == ["晚", "中", "早"]


def test_list_recent_same_day_later_entry_first(conn):
    add_record(conn, 100, "先记的", "餐饮", "2026-12-01")
    add_record(conn, 200, "后记的", "餐饮", "2026-12-01")
    assert [r.note for r in list_recent(conn)] == ["后记的", "先记的"]


def test_list_recent_respects_limit(conn):
    for day in range(1, 6):
        add_record(conn, 100, f"第{day}笔", "其他", f"2026-12-0{day}")
    assert len(list_recent(conn, limit=2)) == 2


def test_list_all_is_oldest_first(conn):
    add_record(conn, 200, "晚", "餐饮", "2026-12-03")
    add_record(conn, 100, "早", "餐饮", "2026-12-01")
    assert [r.note for r in list_all(conn)] == ["早", "晚"]


def test_empty_database(conn):
    assert list_recent(conn) == []
    assert list_all(conn) == []
