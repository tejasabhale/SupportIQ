
from backend.app.tools.refund_tools import check_refund_status


def main():
    result = check_refund_status.invoke(
        {"order_id": "ORD002"}
    )

    print("\nRefund Eligibility:")
    print(result)


if __name__ == "__main__":
    main()
