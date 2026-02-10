from datetime import datetime, timezone
from config import validate_credentials
from api import get_account_balance, get_message_logs


def print_report():
    """Generate and print the Plivo Account Health Report."""
    validate_credentials()

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    print("=" * 50)
    print("   PLIVO ACCOUNT HEALTH REPORT")
    print(f"   Generated: {now}")
    print("=" * 50)

    # --- Account Balance ---
    print("\n[ Account Balance ]")
    balance_data = get_account_balance()
    if balance_data["success"]:
        print(f"  Account Name : {balance_data['name']}")
        print(f"  Account Type : {balance_data['account_type']}")
        print(f"  Balance      : ${balance_data['balance']}")
    else:
        print(f"  ERROR: {balance_data['error']}")

    # --- Message Logs ---
    print("\n[ Messages Today ]")
    msg_data = get_message_logs()
    if msg_data["success"]:
        print(f"  Total Sent   : {msg_data['total_today']}")
        print(f"  Failed       : {msg_data['failed_count']}")

        if msg_data["failed_messages"]:
            print("\n  Failed Message Details:")
            for i, fail in enumerate(msg_data["failed_messages"], 1):
                print(f"    {i}. To: {fail['to']} | Error: {fail['error']} | Time: {fail['time']}")
    else:
        print(f"  ERROR: {msg_data['error']}")

    print("\n" + "=" * 50)

    # Quick health summary
    if balance_data["success"] and msg_data["success"]:
        issues = []
        if float(balance_data["balance"]) < 1.0:
            issues.append("Low balance (< $1.00)")
        if msg_data["failed_count"] > 0:
            issues.append(f"{msg_data['failed_count']} failed message(s)")

        if issues:
            print("  STATUS: WARNINGS")
            for issue in issues:
                print(f"    - {issue}")
        else:
            print("  STATUS: HEALTHY")
    else:
        print("  STATUS: ERROR - Could not complete health check")

    print("=" * 50)


if __name__ == "__main__":
    print_report()
