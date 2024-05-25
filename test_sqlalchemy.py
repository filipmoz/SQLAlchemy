"""Basic SQLAlchemy tests."""
import pytest
from sqlalchemy import create_engine


def test_create_engine():
    engine = create_engine("sqlite:///:memory:")
    assert engine is not None
