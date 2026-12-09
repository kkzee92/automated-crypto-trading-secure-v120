"""
Security Utilities
Encryption, key handling stubs, audit logging with HMAC.
Never store real keys here.
"""
from cryptography.fernet import Fernet
import os
import logging
from datetime import datetime
import hmac
import hashlib
import json

logger = logging.getLogger(__name__)

class SecureVault:
    def __init__(self):
        key = os.getenv("VAULT_KEY")
        if not key:
            logger.warning("No VAULT_KEY set - using demo mode only")
            self.fernet = None
        else:
            self.fernet = Fernet(key.encode())

    def encrypt(self, data: str) -> str:
        if not self.fernet:
            return data  # demo
        return self.fernet.encrypt(data.encode()).decode()

    def decrypt(self, token: str) -> str:
        if not self.fernet:
            return token
        return self.fernet.decrypt(token.encode()).decode()

class AuditLogger:
    def __init__(self, log_path="audit.log", secret_key=None):
        self.log_path = log_path
        self.secret_key = secret_key or os.getenv("AUDIT_SECRET", "demo_secret").encode()

    def log_event(self, event: str, details: dict):
        # Redact secrets
        redacted = {k: "[REDACTED]" if "key" in k.lower() or "secret" in k.lower() or "token" in k.lower() else v for k, v in details.items()}
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event": event,
            "details": redacted
        }
        entry_str = json.dumps(entry, sort_keys=True)
        signature = hmac.new(self.secret_key, entry_str.encode(), hashlib.sha256).hexdigest()
        signed_entry = f"{entry_str}|sig:{signature}"
        with open(self.log_path, "a") as f:
            f.write(signed_entry + "\n")
        logger.info(f"AUDIT: {event}")
