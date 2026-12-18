
import pytest

from backend.app.services.refund_service import (
    check_refund_eligibility,
)


def test_valid_refund():
    result = check_refund_eligibility("ORD002")

    assert result["eligible"] is True
    assert result["reason"] == (
        "Order is within the 7-day refund window."
    )


def test_invalid_order():
    result = check_refund_eligibility("ORD999")

    assert result["eligible"] is False
    assert result["reason"] == "Order not found."


def test_refund_for_undelivered_order():
    result = check_refund_eligibility("ORD001")

    assert result["eligible"] is False
    assert result["reason"] == (
        "Only delivered orders can be refunded."
    )
