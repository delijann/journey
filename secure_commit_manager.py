#!/usr/bin/env python3
"""
Secure Commit Manager
Secures commit logs with encryption and unique identifiers
"""

import json
import hashlib
import hmac
from datetime import datetime
from security_config import security
import base64

class SecureCommitManager:
    """Manages secure commit logs with encryption and verification"""
    
    def __init__(self):
        self.commits = []
        self.commit_hashes = {}
        self.load_commits()
    
    def load_commits(self):
        """Load and parse existing commit log"""
        try:
            with open('commit-log.txt', 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            for line in lines:
                line = line.strip()
                if line and 'Commit made at' in line:
                    # Parse commit line
                    parts = line.split(' with sticker: ')
                    if len(parts) == 2:
                        timestamp_part = parts[0].replace('Commit made at ', '')
                        sticker = parts[1]
                        
                        # Generate unique commit ID
                        commit_id = self._generate_commit_id(timestamp_part, sticker)
                        
                        # Encrypt commit data
                        commit_data = {
                            'timestamp': timestamp_part,
                            'sticker': sticker,
                            'commit_id': commit_id,
                            'encrypted_timestamp': base64.b64encode(
                                security.encrypt_text(timestamp_part)
                            ).decode(),
                            'encrypted_sticker': base64.b64encode(
                                security.encrypt_text(sticker)
                            ).decode(),
                            'hash': hashlib.sha256(f"{timestamp_part}:{sticker}".encode()).hexdigest()
                        }
                        
                        self.commits.append(commit_data)
                        self.commit_hashes[commit_id] = commit_data
                        
        except FileNotFoundError:
            print("Warning: commit-log.txt not found")
    
    def _generate_commit_id(self, timestamp, sticker):
        """Generate unique commit identifier"""
        content = f"{timestamp}:{sticker}"
        content_hash = hashlib.sha256(content.encode()).hexdigest()
        return f"CMT_{content_hash[:12].upper()}"
    
    def add_commit(self, sticker):
        """Add a new secure commit"""
        timestamp = datetime.now().strftime('%a %b %d %H:%M:%S UTC %Y')
        commit_id = self._generate_commit_id(timestamp, sticker)
        
        commit_data = {
            'timestamp': timestamp,
            'sticker': sticker,
            'commit_id': commit_id,
            'encrypted_timestamp': base64.b64encode(
                security.encrypt_text(timestamp)
            ).decode(),
            'encrypted_sticker': base64.b64encode(
                security.encrypt_text(sticker)
            ).decode(),
            'hash': hashlib.sha256(f"{timestamp}:{sticker}".encode()).hexdigest(),
            'verified': True
        }
        
        self.commits.append(commit_data)
        self.commit_hashes[commit_id] = commit_data
        
        return commit_id
    
    def verify_commit_integrity(self, commit_id):
        """Verify that a commit hasn't been tampered with"""
        if commit_id not in self.commit_hashes:
            return False
            
        commit_data = self.commit_hashes[commit_id]
        current_hash = hashlib.sha256(
            f"{commit_data['timestamp']}:{commit_data['sticker']}".encode()
        ).hexdigest()
        
        return current_hash == commit_data['hash']
    
    def export_secure_commits(self, filename='secure_commit_log.json'):
        """Export all commits as secure encrypted data"""
        export_data = {
            'metadata': {
                'total_commits': len(self.commits),
                'export_date': datetime.now().isoformat(),
                'encryption_info': security.get_encryption_info()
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
    
    def generate_commit_report(self):
        """Generate a human-readable report of all secure commits"""
        report = []
        report.append("🔐 SECURE COMMIT LOG REPORT")
        report.append("=" * 50)
        report.append(f"Total Commits: {len(self.commits)}")
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("")
        
        for commit in self.commits:
            report.append(f"Commit ID: {commit['commit_id']}")
            report.append(f"Timestamp: {commit['timestamp']}")
            report.append(f"Sticker: {commit['sticker']}")
            report.append(f"Hash: {commit['hash'][:16]}...")
            report.append(f"Verified: {'✅' if commit.get('verified', False) else '❌'}")
            report.append("-" * 30)
        
        return "\n".join(report)
    
    def search_commits_by_sticker(self, sticker_text):
        """Search commits by sticker content"""
        matches = []
        for commit in self.commits:
            if sticker_text.lower() in commit['sticker'].lower():
                matches.append({
                    'commit_id': commit['commit_id'],
                    'timestamp': commit['timestamp'],
                    'sticker': commit['sticker'],
                    'hash': commit['hash'][:16]
                })
        return matches
    
    def get_commit_statistics(self):
        """Get statistics about commits"""
        sticker_counts = {}
        for commit in self.commits:
            sticker = commit['sticker']
            sticker_counts[sticker] = sticker_counts.get(sticker, 0) + 1
        
        return {
            'total_commits': len(self.commits),
            'unique_stickers': len(sticker_counts),
            'most_used_sticker': max(sticker_counts.items(), key=lambda x: x[1]) if sticker_counts else None,
            'sticker_frequency': sticker_counts
        }

# Global instance
commit_manager = SecureCommitManager()

if __name__ == "__main__":
    # Export secure commits
    export_file = commit_manager.export_secure_commits()
    print(f"✅ Secure commit log exported to: {export_file}")
    
    # Generate report
    report = commit_manager.generate_commit_report()
    print("\n" + report)
    
    # Show statistics
    stats = commit_manager.get_commit_statistics()
    print(f"\n📊 COMMIT STATISTICS:")
    print(f"Total Commits: {stats['total_commits']}")
    print(f"Unique Stickers: {stats['unique_stickers']}")
    if stats['most_used_sticker']:
        print(f"Most Used: {stats['most_used_sticker'][0]} ({stats['most_used_sticker'][1]} times)")