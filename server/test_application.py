"""Unit tests for server/application.py."""

from application import TestMe


def test_server():
    """Verify take_five returns 5."""
    assert TestMe().take_five() == 5


def test_port():
    """Verify port returns 8000."""
    assert TestMe().port() == 8000
