import hashlib
import hmac
import json
import time
from urllib.parse import parse_qsl
from config import INIT_DATA_MAX_AGE

def validate_init_data(init_data, bot_token):
    """Validate Telegram Mini App initData using Telegram's documented HMAC scheme."""
    if not init_data or not bot_token:
        return None
    try:
        data = dict(parse_qsl(init_data, keep_blank_values=True))
        received_hash = data.pop("hash", None)
        if not received_hash:
            return None
        auth_date = int(data.get("auth_date", "0"))
        now = int(time.time())
        if auth_date <= 0 or now - auth_date > INIT_DATA_MAX_AGE or auth_date - now > 60:
            return None
        data_check_string = "\n".join(f"{k}={v}" for k, v in sorted(data.items()))
        secret_key = hmac.new(b"WebAppData", bot_token.encode(), hashlib.sha256).digest()
        calculated_hash = hmac.new(secret_key, data_check_string.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(calculated_hash, received_hash):
            return None
        user = json.loads(data.get("user", "{}"))
        if not isinstance(user, dict) or "id" not in user:
            return None
        return user
    except (ValueError, TypeError, json.JSONDecodeError):
        return None
