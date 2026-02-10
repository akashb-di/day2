import plivo
from datetime import datetime, timezone
from config import PLIVO_AUTH_ID, PLIVO_AUTH_TOKEN


def get_client():
    """Create and return a Plivo client."""
    return plivo.RestClient(auth_id=PLIVO_AUTH_ID, auth_token=PLIVO_AUTH_TOKEN)


def get_account_balance():
    """Fetch current account balance from Plivo."""
    try:
        client = get_client()
        account = client.account.get()
        return {
            "success": True,
            "balance": account.cash_credits,
            "account_type": account.account_type,
            "name": account.name,
        }
    except plivo.exceptions.AuthenticationError:
        return {"success": False, "error": "Invalid credentials - check your AUTH_ID and AUTH_TOKEN"}
    except plivo.exceptions.PlivoRestError as e:
        return {"success": False, "error": f"Plivo API error: {e}"}
    except Exception as e:
        return {"success": False, "error": f"Connection error: {e}"}


def get_message_logs():
    """Fetch today's message logs from Plivo."""
    try:
        client = get_client()
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

        response = client.messages.list(
            message_time__gte=f"{today} 00:00:00",
            limit=100,
        )

        messages = response.objects if hasattr(response, "objects") else []

        total_sent = len(messages)
        failed = [m for m in messages if getattr(m, "message_state", "") == "failed"]

        return {
            "success": True,
            "total_today": total_sent,
            "failed_count": len(failed),
            "failed_messages": [
                {
                    "to": getattr(m, "to_number", "N/A"),
                    "error": getattr(m, "error_code", "N/A"),
                    "time": getattr(m, "message_time", "N/A"),
                }
                for m in failed
            ],
        }
    except plivo.exceptions.AuthenticationError:
        return {"success": False, "error": "Invalid credentials - check your AUTH_ID and AUTH_TOKEN"}
    except plivo.exceptions.PlivoRestError as e:
        return {"success": False, "error": f"Plivo API error: {e}"}
    except Exception as e:
        return {"success": False, "error": f"Connection error: {e}"}
