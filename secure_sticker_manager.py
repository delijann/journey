#!/usr/bin/env python3
"""
Secure Sticker Manager
Converts stickers to encrypted unique codes and manages secure storage
"""

import json
import hashlib
from datetime import datetime
from security_config import security
import base64

class SecureStickerManager:
    """Manages secure storage and retrieval of stickers with unique codes"""
    
    def __init__(self):
        self.stickers = {}
        self.unique_codes = {}
        self.encrypted_storage = {}
        self.load_stickers()
    
    def load_stickers(self):
        """Load stickers from the stickers.txt file"""
        try:
            with open('stickers.txt', 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            for line in lines:
                line = line.strip()
                if line and not line.startswith('#'):
                    # Generate unique code for each sticker
                    unique_code = security.generate_unique_id(line)
                    self.stickers[unique_code] = line
                    self.unique_codes[line] = unique_code
                    
                    # Encrypt the sticker content
                    encrypted_content = security.encrypt_text(line)
                    self.encrypted_storage[unique_code] = {
                        'encrypted': base64.b64encode(encrypted_content).decode(),
                        'hash': hashlib.sha256(line.encode()).hexdigest(),
                        'created': datetime.now().isoformat()
                    }
                    
        except FileNotFoundError:
            print("Warning: stickers.txt not found")
    
    def get_sticker_by_code(self, unique_code):
        """Retrieve sticker content by unique code"""
        if unique_code in self.stickers:
            return self.stickers[unique_code]
        return None
    
    def get_code_by_sticker(self, sticker_text):
        """Get unique code for a specific sticker"""
        return self.unique_codes.get(sticker_text)
    
    def verify_sticker_integrity(self, unique_code):
        """Verify that a sticker hasn't been tampered with"""
        if unique_code not in self.encrypted_storage:
            return False
            
        stored_data = self.encrypted_storage[unique_code]
        current_sticker = self.stickers[unique_code]
        current_hash = hashlib.sha256(current_sticker.encode()).hexdigest()
        
        return current_hash == stored_data['hash']
    
    def export_secure_codes(self, filename='secure_sticker_codes.json'):
        """Export all stickers as secure unique codes"""
        export_data = {
            'metadata': {
                'total_stickers': len(self.stickers),
                'export_date': datetime.now().isoformat(),
                'encryption_info': security.get_encryption_info()
            },
            'stickers': {}
        }
        
        for code, sticker in self.stickers.items():
            export_data['stickers'][code] = {
                'encrypted_content': self.encrypted_storage[code]['encrypted'],
                'content_hash': self.encrypted_storage[code]['hash'],
                'created': self.encrypted_storage[code]['created'],
                'length': len(sticker)
            }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        
        return filename
    
    def generate_code_report(self):
        """Generate a human-readable report of all unique codes"""
        report = []
        report.append("🔐 SECURE STICKER CODES REPORT")
        report.append("=" * 50)
        report.append(f"Total Stickers: {len(self.stickers)}")
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("")
        
        for code, sticker in self.stickers.items():
            report.append(f"Code: {code}")
            report.append(f"Content: {sticker}")
            report.append(f"Hash: {self.encrypted_storage[code]['hash'][:16]}...")
            report.append(f"Created: {self.encrypted_storage[code]['created']}")
            report.append("-" * 30)
        
        return "\n".join(report)
    
    def search_by_code_pattern(self, pattern):
        """Search stickers by code pattern"""
        matches = []
        for code in self.stickers.keys():
            if pattern.upper() in code:
                matches.append({
                    'code': code,
                    'content': self.stickers[code],
                    'hash': self.encrypted_storage[code]['hash'][:16]
                })
        return matches

# Global instance
sticker_manager = SecureStickerManager()

if __name__ == "__main__":
    # Export secure codes
    export_file = sticker_manager.export_secure_codes()
    print(f"✅ Secure sticker codes exported to: {export_file}")
    
    # Generate report
    report = sticker_manager.generate_code_report()
    print("\n" + report)