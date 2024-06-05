"""Basic SQLAlchemy tests."""
import pytest
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String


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
