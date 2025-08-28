#!/usr/bin/env python3
"""
Security Configuration for Intellectual Property Protection
This file contains encryption keys and security settings for the sticker system.
"""

import os
import secrets
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64

class SecurityConfig:
    """Security configuration and encryption utilities"""
    
    def __init__(self):
        self.salt = os.getenv('SECURITY_SALT', secrets.token_bytes(16))
        self.master_key = os.getenv('MASTER_KEY', secrets.token_urlsafe(32))
        self.encryption_key = self._derive_key()
        self.cipher_suite = Fernet(self.encryption_key)
        
    def _derive_key(self):
        """Derive encryption key from master key and salt"""
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=self.salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(self.master_key.encode()))
        return key
    
    def encrypt_text(self, text):
        """Encrypt text data"""
        return self.cipher_suite.encrypt(text.encode())
    
    def decrypt_text(self, encrypted_data):
        """Decrypt text data"""
        return self.cipher_suite.decrypt(encrypted_data).decode()
    
    def generate_unique_id(self, content):
        """Generate unique identifier for content"""
        import hashlib
        content_hash = hashlib.sha256(content.encode()).hexdigest()
        return f"STK_{content_hash[:8].upper()}"
    
    def get_encryption_info(self):
        """Get encryption information for verification"""
        return {
            'salt': base64.b64encode(self.salt).decode(),
            'master_key_hash': hashlib.sha256(self.master_key.encode()).hexdigest()[:16],
            'algorithm': 'AES-256-GCM'
        }

# Global security instance
security = SecurityConfig()