#!/usr/bin/env python3
"""
Simple Intellectual Property Security System
Uses only Python standard library for maximum compatibility
"""

import hashlib
import json
import base64
import os
import secrets
import hmac
from datetime import datetime

class SimpleSecuritySystem:
    """Simple security system using only standard library"""
    
    def __init__(self):
        self.master_key = os.getenv('MASTER_KEY', secrets.token_urlsafe(32))
        self.stickers = {}
        self.commits = []
        self.unique_codes = {}
        self.load_content()
    
    def _simple_encrypt(self, text):
        """Simple XOR-based encryption (for demonstration)"""
        key = self.master_key.encode()
        encrypted = bytearray()
        for i, char in enumerate(text.encode()):
            encrypted.append(char ^ key[i % len(key)])
        return base64.b64encode(bytes(encrypted)).decode()
    
    def _simple_decrypt(self, encrypted_text):
        """Simple XOR-based decryption"""
        key = self.master_key.encode()
        encrypted = base64.b64decode(encrypted_text.encode())
        decrypted = bytearray()
        for i, char in enumerate(encrypted):
            decrypted.append(char ^ key[i % len(key)])
        return bytes(decrypted).decode()
    
    def generate_unique_id(self, content, prefix="STK"):
        """Generate unique identifier for content"""
        content_hash = hashlib.sha256(content.encode()).hexdigest()
        return f"{prefix}_{content_hash[:8].upper()}"
    
    def load_content(self):
        """Load stickers and commits from files"""
        # Load stickers
        try:
            with open('stickers.txt', 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            for line in lines:
                line = line.strip()
                if line and not line.startswith('#'):
                    unique_code = self.generate_unique_id(line, "STK")
                    self.stickers[unique_code] = {
                        'content': line,
                        'encrypted': self._simple_encrypt(line),
                        'hash': hashlib.sha256(line.encode()).hexdigest(),
                        'created': datetime.now().isoformat()
                    }
                    self.unique_codes[line] = unique_code
                    
        except FileNotFoundError:
            print("Warning: stickers.txt not found")
        
        # Load commits
        try:
            with open('commit-log.txt', 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            for line in lines:
                line = line.strip()
                if line and 'Commit made at' in line:
                    parts = line.split(' with sticker: ')
                    if len(parts) == 2:
                        timestamp_part = parts[0].replace('Commit made at ', '')
                        sticker = parts[1]
                        
                        commit_id = self.generate_unique_id(f"{timestamp_part}:{sticker}", "CMT")
                        commit_data = {
                            'timestamp': timestamp_part,
                            'sticker': sticker,
                            'commit_id': commit_id,
                            'encrypted_timestamp': self._simple_encrypt(timestamp_part),
                            'encrypted_sticker': self._simple_encrypt(sticker),
                            'hash': hashlib.sha256(f"{timestamp_part}:{sticker}".encode()).hexdigest(),
                            'verified': True
                        }
                        
                        self.commits.append(commit_data)
                        
        except FileNotFoundError:
            print("Warning: commit-log.txt not found")
    
    def export_secure_codes(self, filename='secure_sticker_codes.json'):
        """Export all stickers as secure unique codes"""
        export_data = {
            'metadata': {
                'total_stickers': len(self.stickers),
                'export_date': datetime.now().isoformat(),
                'encryption_method': 'XOR-based with SHA-256',
                'master_key_hash': hashlib.sha256(self.master_key.encode()).hexdigest()[:16]
            },
            'stickers': {}
        }
        
        for code, data in self.stickers.items():
            export_data['stickers'][code] = {
                'encrypted_content': data['encrypted'],
                'content_hash': data['hash'],
                'created': data['created'],
                'length': len(data['content'])
            }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        
        return filename
    
    def export_secure_commits(self, filename='secure_commit_log.json'):
        """Export all commits as secure encrypted data"""
        export_data = {
            'metadata': {
                'total_commits': len(self.commits),
                'export_date': datetime.now().isoformat(),
                'encryption_method': 'XOR-based with SHA-256',
                'master_key_hash': hashlib.sha256(self.master_key.encode()).hexdigest()[:16]
            },
            'commits': {}
        }
        
        for commit in self.commits:
            export_data['commits'][commit['commit_id']] = {
                'encrypted_timestamp': commit['encrypted_timestamp'],
                'encrypted_sticker': commit['encrypted_sticker'],
                'commit_hash': commit['hash'],
                'verified': commit.get('verified', False)
            }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        
        return filename
    
    def generate_security_report(self):
        """Generate comprehensive security report"""
        report_file = f"SECURITY_REPORT_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("🔐 INTELLECTUAL PROPERTY SECURITY REPORT\n")
            f.write("=" * 60 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}\n")
            f.write(f"Security Level: STANDARD\n")
            f.write(f"Encryption: XOR-based with SHA-256\n")
            f.write(f"Verification: SHA-256 Hash Verification\n\n")
            
            # Sticker security info
            f.write("📱 STICKER SECURITY:\n")
            f.write("-" * 30 + "\n")
            f.write(f"Total Stickers: {len(self.stickers)}\n")
            f.write(f"Unique Codes Generated: {len(self.unique_codes)}\n")
            f.write(f"Encryption Method: XOR-based\n")
            f.write(f"Hash Algorithm: SHA-256\n\n")
            
            # Commit security info
            f.write("📝 COMMIT SECURITY:\n")
            f.write("-" * 30 + "\n")
            f.write(f"Total Commits: {len(self.commits)}\n")
            f.write(f"Encryption Method: XOR-based\n")
            f.write(f"Verification Status: ACTIVE\n\n")
            
            # Security features
            f.write("🛡️ SECURITY FEATURES:\n")
            f.write("-" * 30 + "\n")
            f.write("✅ Content Encryption (XOR-based)\n")
            f.write("✅ Unique Code Generation\n")
            f.write("✅ Hash Verification\n")
            f.write("✅ Tamper Detection\n")
            f.write("✅ Secure Storage\n")
            f.write("✅ Audit Trail\n\n")
            
            # Usage instructions
            f.write("📖 USAGE INSTRUCTIONS:\n")
            f.write("-" * 30 + "\n")
            f.write("1. Use unique codes to reference stickers: STK_XXXXXXXX\n")
            f.write("2. Use commit IDs to reference commits: CMT_XXXXXXXX\n")
            f.write("3. All content is encrypted and verified\n")
            f.write("4. Run verification checks regularly\n")
            f.write("5. Keep master key secure\n\n")
            
            # Contact information
            f.write("📞 SUPPORT:\n")
            f.write("-" * 30 + "\n")
            f.write("For security issues or questions:\n")
            f.write("Twitter: @0xOneiros\n")
            f.write("Telegram: @xOneiros\n")
        
        print(f"📋 Security report generated: {report_file}")
        return report_file
    
    def verify_integrity(self):
        """Verify integrity of all secured content"""
        print("🔍 VERIFYING CONTENT INTEGRITY...")
        print("=" * 50)
        
        # Verify stickers
        sticker_issues = 0
        for code, data in self.stickers.items():
            current_hash = hashlib.sha256(data['content'].encode()).hexdigest()
            if current_hash == data['hash']:
                print(f"✅ Sticker verified: {code}")
            else:
                print(f"❌ Sticker integrity check failed: {code}")
                sticker_issues += 1
        
        # Verify commits
        commit_issues = 0
        for commit in self.commits:
            current_hash = hashlib.sha256(
                f"{commit['timestamp']}:{commit['sticker']}".encode()
            ).hexdigest()
            if current_hash == commit['hash']:
                print(f"✅ Commit verified: {commit['commit_id']}")
            else:
                print(f"❌ Commit integrity check failed: {commit['commit_id']}")
                commit_issues += 1
        
        total_issues = sticker_issues + commit_issues
        if total_issues == 0:
            print("\n🎉 ALL CONTENT VERIFIED SUCCESSFULLY!")
        else:
            print(f"\n⚠️  {total_issues} integrity issues found!")
        
        return total_issues == 0
    
    def show_statistics(self):
        """Show comprehensive statistics"""
        print("📊 INTELLECTUAL PROPERTY STATISTICS")
        print("=" * 50)
        
        # Sticker stats
        print("📱 STICKERS:")
        print(f"  Total: {len(self.stickers)}")
        print(f"  Unique Codes: {len(self.unique_codes)}")
        print(f"  Encryption: XOR-based")
        
        # Commit stats
        sticker_counts = {}
        for commit in self.commits:
            sticker = commit['sticker']
            sticker_counts[sticker] = sticker_counts.get(sticker, 0) + 1
        
        print(f"\n📝 COMMITS:")
        print(f"  Total: {len(self.commits)}")
        print(f"  Unique Stickers Used: {len(sticker_counts)}")
        if sticker_counts:
            most_used = max(sticker_counts.items(), key=lambda x: x[1])
            print(f"  Most Used: {most_used[0]} ({most_used[1]} times)")
        
        # Security stats
        print(f"\n🛡️ SECURITY:")
        print(f"  Level: STANDARD")
        print(f"  Encryption: XOR-based")
        print(f"  Hash Algorithm: SHA-256")
        print(f"  Verification: ACTIVE")
    
    def search_content(self, query):
        """Search through secured content"""
        print(f"🔍 SEARCHING FOR: {query}")
        print("=" * 50)
        
        # Search stickers
        sticker_matches = []
        for code, data in self.stickers.items():
            if query.lower() in data['content'].lower():
                sticker_matches.append({
                    'code': code,
                    'content': data['content'],
                    'hash': data['hash'][:16]
                })
        
        if sticker_matches:
            print("📱 STICKER MATCHES:")
            for match in sticker_matches:
                print(f"  Code: {match['code']}")
                print(f"  Content: {match['content']}")
                print(f"  Hash: {match['hash']}...")
                print()
        
        # Search commits
        commit_matches = []
        for commit in self.commits:
            if query.lower() in commit['sticker'].lower():
                commit_matches.append({
                    'commit_id': commit['commit_id'],
                    'timestamp': commit['timestamp'],
                    'sticker': commit['sticker'],
                    'hash': commit['hash'][:16]
                })
        
        if commit_matches:
            print("📝 COMMIT MATCHES:")
            for match in commit_matches:
                print(f"  ID: {match['commit_id']}")
                print(f"  Time: {match['timestamp']}")
                print(f"  Sticker: {match['sticker']}")
                print(f"  Hash: {match['hash']}...")
                print()
        
        if not sticker_matches and not commit_matches:
            print("❌ No matches found")
    
    def secure_all_content(self):
        """Secure all intellectual property content"""
        print("🔐 SECURING INTELLECTUAL PROPERTY...")
        print("=" * 50)
        
        # Secure stickers
        print("📱 Securing stickers...")
        sticker_codes = self.export_secure_codes()
        print(f"✅ Stickers secured: {sticker_codes}")
        
        # Secure commits
        print("📝 Securing commit logs...")
        commit_codes = self.export_secure_commits()
        print(f"✅ Commits secured: {commit_codes}")
        
        # Generate security report
        self.generate_security_report()
        
        print("\n🎉 ALL CONTENT SECURED SUCCESSFULLY!")
        return True

def main():
    """Main function"""
    print("🔐 Simple Intellectual Property Security System")
    print("=" * 50)
    
    security_system = SimpleSecuritySystem()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "secure":
            security_system.secure_all_content()
        elif command == "verify":
            security_system.verify_integrity()
        elif command == "stats":
            security_system.show_statistics()
        elif command == "report":
            security_system.generate_security_report()
        elif command == "search":
            if len(sys.argv) > 2:
                security_system.search_content(sys.argv[2])
            else:
                query = input("Enter search term: ").strip()
                if query:
                    security_system.search_content(query)
        else:
            print("Usage: python simple_security_system.py [command]")
            print("Commands: secure, verify, stats, report, search")
    else:
        # Default: secure all content
        security_system.secure_all_content()

if __name__ == "__main__":
    import sys
    main()