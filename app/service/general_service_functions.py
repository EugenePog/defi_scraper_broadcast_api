import hmac
import hashlib
import time
import os
import json
from cryptography.fernet import Fernet
from app import logger

# Security configuration
API_KEYS = {
    os.getenv("DEPOSIT_API_KEY"): os.getenv("DEPOSIT_API_SECRET")
}
ENCRYPTION_KEY = os.getenv("DEPOSIT_ENCRYPTION_KEY")
cipher = Fernet(ENCRYPTION_KEY.encode()) if ENCRYPTION_KEY else None

def verify_signature(api_key: str, signature: str, timestamp: str, body: bytes) -> bool:
    """Verify HMAC signature for authentication"""
    if api_key not in API_KEYS:
        logger.warning(f"Invalid API key attempted: {api_key}")
        return False
    
    secret = API_KEYS[api_key]
    
    # Prevent replay attacks - reject requests older than 5 minutes
    current_time = int(time.time())
    try:
        request_time = int(timestamp)
    except ValueError:
        logger.warning("Invalid timestamp format")
        return False
    
    if abs(current_time - request_time) > 300:
        logger.warning(f"Request too old: {current_time - request_time} seconds")
        return False
    
    # Parse JSON and re-serialize with sort_keys=True to have the same attribute order
    try:
        body_dict = json.loads(body.decode('utf-8'))
        body_json = json.dumps(body_dict, sort_keys=True)
    except json.JSONDecodeError:
        logger.warning("Invalid JSON in body")
        return False

    # Recreate the signature
    message = f"{timestamp}{body_json}"

    expected_signature = hmac.new(
        secret.encode('utf-8'),
        message.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

    # Constant-time comparison to prevent timing attacks
    return hmac.compare_digest(signature, expected_signature)


def decrypt_field(encrypted_value: str) -> str:
    """Decrypt encrypted field"""
    if not cipher:
        raise ValueError("Encryption key not configured")
    try:
        return cipher.decrypt(encrypted_value.encode()).decode()
    except Exception as e:
        logger.error(f"Decryption failed: {e}")
        raise ValueError("Invalid encrypted data")