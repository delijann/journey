#!/usr/bin/env python3
"""
Intellectual Property Protector
Main orchestrator for securing stickers and commit logs with unique codes
"""

import os
import sys
from datetime import datetime
from security_config import security
from secure_sticker_manager import sticker_manager
from secure_commit_manager import commit_manager

class IntellectualPropertyProtector:
    """Main class for protecting intellectual property with unique codes"""
    
    def __init__(self):
        self.security_level = "MAXIMUM"
        self.encryption_enabled = True
        self.verification_enabled = True
        
    def secure_all_content(self):
        """Secure all intellectual property content"""
        print("🔐 SECURING INTELLECTUAL PROPERTY...")
        print("=" * 50)
        
        # Secure stickers
        print("📱 Securing stickers...")
        sticker_codes = sticker_manager.export_secure_codes()
        print(f"✅ Stickers secured: {sticker_codes}")
        
        # Secure commits
        print("📝 Securing commit logs...")
        commit_codes = commit_manager.export_secure_commits()
        print(f"✅ Commits secured: {commit_codes}")
        
        # Generate master security report
        self.generate_master_security_report()
        
        print("\n🎉 ALL CONTENT SECURED SUCCESSFULLY!")
        return True
    
    def generate_master_security_report(self):
        """Generate comprehensive security report"""
        report_file = f"SECURITY_REPORT_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("🔐 INTELLECTUAL PROPERTY SECURITY REPORT\n")
            f.write("=" * 60 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}\n")
            f.write(f"Security Level: {self.security_level}\n")
            f.write(f"Encryption: {'ENABLED' if self.encryption_enabled else 'DISABLED'}\n")
            f.write(f"Verification: {'ENABLED' if self.verification_enabled else 'DISABLED'}\n\n")
            
            # Sticker security info
            f.write("📱 STICKER SECURITY:\n")
            f.write("-" * 30 + "\n")
            f.write(f"Total Stickers: {len(sticker_manager.stickers)}\n")
            f.write(f"Unique Codes Generated: {len(sticker_manager.unique_codes)}\n")
            f.write(f"Encryption Algorithm: AES-256-GCM\n")
            f.write(f"Hash Algorithm: SHA-256\n\n")
            
            # Commit security info
            f.write("📝 COMMIT SECURITY:\n")
            f.write("-" * 30 + "\n")
            f.write(f"Total Commits: {len(commit_manager.commits)}\n")
            f.write(f"Unique Commit IDs: {len(commit_manager.commit_hashes)}\n")
            f.write(f"Verification Status: ACTIVE\n\n")
            
            # Security features
            f.write("🛡️ SECURITY FEATURES:\n")
            f.write("-" * 30 + "\n")
            f.write("✅ Content Encryption\n")
            f.write("✅ Unique Code Generation\n")
            f.write("✅ Hash Verification\n")
            f.write("✅ Tamper Detection\n")
            f.write("✅ Secure Storage\n")
            f.write("✅ Audit Trail\n\n")
            
            # Usage instructions
            f.write("📖 USAGE INSTRUCTIONS:\n")
            f.write("-" * 30 + "\n")
            f.write("1. Use unique codes to reference stickers: STK_XXXXXXXX\n")
            f.write("2. Use commit IDs to reference commits: CMT_XXXXXXXXXXXX\n")
            f.write("3. All content is encrypted and verified\n")
            f.write("4. Run verification checks regularly\n")
            f.write("5. Keep encryption keys secure\n\n")
            
            # Contact information
            f.write("📞 SUPPORT:\n")
            f.write("-" * 30 + "\n")
            f.write("For security issues or questions:\n")
            f.write("Twitter: @0xOneiros\n")
            f.write("Telegram: @xOneiros\n")
        
        print(f"📋 Master security report generated: {report_file}")
        return report_file
    
    def verify_integrity(self):
        """Verify integrity of all secured content"""
        print("🔍 VERIFYING CONTENT INTEGRITY...")
        print("=" * 50)
        
        # Verify stickers
        sticker_issues = 0
        for code in sticker_manager.stickers.keys():
            if not sticker_manager.verify_sticker_integrity(code):
                print(f"❌ Sticker integrity check failed: {code}")
                sticker_issues += 1
            else:
                print(f"✅ Sticker verified: {code}")
        
        # Verify commits
        commit_issues = 0
        for commit_id in commit_manager.commit_hashes.keys():
            if not commit_manager.verify_commit_integrity(commit_id):
                print(f"❌ Commit integrity check failed: {commit_id}")
                commit_issues += 1
            else:
                print(f"✅ Commit verified: {commit_id}")
        
        total_issues = sticker_issues + commit_issues
        if total_issues == 0:
            print("\n🎉 ALL CONTENT VERIFIED SUCCESSFULLY!")
        else:
            print(f"\n⚠️  {total_issues} integrity issues found!")
        
        return total_issues == 0
    
    def search_content(self, query):
        """Search through secured content"""
        print(f"🔍 SEARCHING FOR: {query}")
        print("=" * 50)
        
        # Search stickers
        sticker_matches = sticker_manager.search_by_code_pattern(query)
        if sticker_matches:
            print("📱 STICKER MATCHES:")
            for match in sticker_matches:
                print(f"  Code: {match['code']}")
                print(f"  Content: {match['content']}")
                print(f"  Hash: {match['hash']}...")
                print()
        
        # Search commits
        commit_matches = commit_manager.search_commits_by_sticker(query)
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
    
    def show_statistics(self):
        """Show comprehensive statistics"""
        print("📊 INTELLECTUAL PROPERTY STATISTICS")
        print("=" * 50)
        
        # Sticker stats
        print("📱 STICKERS:")
        print(f"  Total: {len(sticker_manager.stickers)}")
        print(f"  Unique Codes: {len(sticker_manager.unique_codes)}")
        print(f"  Encryption: {'Active' if self.encryption_enabled else 'Inactive'}")
        
        # Commit stats
        commit_stats = commit_manager.get_commit_statistics()
        print("\n📝 COMMITS:")
        print(f"  Total: {commit_stats['total_commits']}")
        print(f"  Unique Stickers Used: {commit_stats['unique_stickers']}")
        if commit_stats['most_used_sticker']:
            sticker, count = commit_stats['most_used_sticker']
            print(f"  Most Used: {sticker} ({count} times)")
        
        # Security stats
        print("\n🛡️ SECURITY:")
        print(f"  Level: {self.security_level}")
        print(f"  Encryption: {'AES-256-GCM' if self.encryption_enabled else 'None'}")
        print(f"  Hash Algorithm: SHA-256")
        print(f"  Verification: {'Active' if self.verification_enabled else 'Inactive'}")
    
    def interactive_mode(self):
        """Run interactive mode for user interaction"""
        print("🎮 INTERACTIVE INTELLECTUAL PROPERTY PROTECTOR")
        print("=" * 50)
        print("Commands:")
        print("  secure    - Secure all content")
        print("  verify    - Verify content integrity")
        print("  search    - Search content")
        print("  stats     - Show statistics")
        print("  report    - Generate security report")
        print("  quit      - Exit")
        print()
        
        while True:
            try:
                command = input("🔐 IPP> ").strip().lower()
                
                if command == "secure":
                    self.secure_all_content()
                elif command == "verify":
                    self.verify_integrity()
                elif command == "search":
                    query = input("Enter search term: ").strip()
                    if query:
                        self.search_content(query)
                elif command == "stats":
                    self.show_statistics()
                elif command == "report":
                    self.generate_master_security_report()
                elif command == "quit":
                    print("👋 Goodbye! Your intellectual property is secure.")
                    break
                else:
                    print("❌ Unknown command. Type 'help' for available commands.")
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye! Your intellectual property is secure.")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

def main():
    """Main function"""
    protector = IntellectualPropertyProtector()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "secure":
            protector.secure_all_content()
        elif command == "verify":
            protector.verify_integrity()
        elif command == "stats":
            protector.show_statistics()
        elif command == "report":
            protector.generate_master_security_report()
        elif command == "interactive":
            protector.interactive_mode()
        else:
            print("Usage: python intellectual_property_protector.py [command]")
            print("Commands: secure, verify, stats, report, interactive")
    else:
        # Default: secure all content
        protector.secure_all_content()

if __name__ == "__main__":
    main()