"""Basic SQLAlchemy tests."""
import pytest
from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    Integer,
    String,
    insert,
    select,
)


def test_create_engine():
    engine = create_engine("sqlite:///:memory:")
    assert engine is not None


def test_metadata_table():
    metadata = MetaData()
    t = Table(
        "users",
        metadata,
        Column("id", Integer, primary_key=True),
        Column("name", String(50)),
    )
    assert t.name == "users"
    assert len(t.c) == 2


def test_create_all_insert():
    engine = create_engine("sqlite:///:memory:")
    metadata = MetaData()
    users = Table(
        "users",
        metadata,
        Column("id", Integer, primary_key=True),
        Column("name", String(50)),
    )
    metadata.create_all(engine)
    with engine.connect() as conn:
        conn.execute(insert(users), {"id": 1, "name": "alice"})
        conn.commit()


def test_select():
    engine = create_engine("sqlite:///:memory:")
    metadata = MetaData()
    users = Table(
        "users",
        metadata,
        Column("id", Integer, primary_key=True),
        Column("name", String(50)),
    )
    metadata.create_all(engine)
    with engine.connect() as conn:
        conn.execute(insert(users), [{"id": 1, "name": "alice"}, {"id": 2, "name": "bob"}])
        conn.commit()
        result = conn.execute(select(users))
        rows = result.fetchall()
    assert len(rows) == 2
    assert rows[0].name == "alice"
    assert rows[1].name == "bob"
