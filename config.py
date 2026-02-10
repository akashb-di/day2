import os
import sys
from dotenv import load_dotenv

load_dotenv()

PLIVO_AUTH_ID = os.getenv("PLIVO_AUTH_ID")
PLIVO_AUTH_TOKEN = os.getenv("PLIVO_AUTH_TOKEN")


def validate_credentials():
    """Check that credentials exist and aren't placeholder values."""
    if not PLIVO_AUTH_ID or not PLIVO_AUTH_TOKEN:
        print("ERROR: PLIVO_AUTH_ID and PLIVO_AUTH_TOKEN must be set in .env file")
        sys.exit(1)

    if PLIVO_AUTH_ID == "your_auth_id_here" or PLIVO_AUTH_TOKEN == "your_auth_token_here":
        print("ERROR: Replace placeholder values in .env with your real Plivo credentials")
        sys.exit(1)
