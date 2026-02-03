import pytest
from src.order_system import create_order


@pytest.mark.sanity
def test_order_creation_sanity():
    assert create_order(500) is True
    assert create_order(-100) is False