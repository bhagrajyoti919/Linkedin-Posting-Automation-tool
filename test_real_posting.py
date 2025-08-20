#!/usr/bin/env python3
"""
Test script for real LinkedIn posting using Selenium
This will actually post content to your LinkedIn profile
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from linkedin_news_automation.core.linkedin_client import LinkedInClient
from linkedin_news_automation.utils.config_loader import ConfigLoader

def test_real_posting():
    """Test real LinkedIn posting"""
    print("🚀 Testing Real LinkedIn Posting")
    print("=" * 50)
    
    try:
        # Load configuration
        config_loader = ConfigLoader()
        linkedin_config = config_loader.get_linkedin_config()
        
        print(f"📧 Using email: {linkedin_config['email']}")
        print("⚠️  WARNING: This will post REAL content to your LinkedIn profile!")
        print("")
        
        # Ask for confirmation
        confirm = input("Do you want to proceed with real posting? (yes/no): ").lower()
        if confirm != 'yes':
            print("❌ Real posting cancelled")
            return
        
        # Create LinkedIn client
        client = LinkedInClient(**linkedin_config)
        
        # Test content
        test_content = """🤖 AI News Update: Testing Real LinkedIn Posting

This is a test post from the LinkedIn News Automation system to verify that real posting is working correctly.

The automation successfully:
✅ Fetches AI news from Reddit
✅ Selects the best content
✅ Generates professional LinkedIn posts
✅ Posts directly to your profile

#AI #Automation #Testing #LinkedIn #TechNews

This post was created and posted automatically! 🚀"""
        
        print("📝 Posting content to LinkedIn...")
        print("Content preview:")
        print("-" * 40)
        print(test_content[:200] + "...")
        print("-" * 40)
        print("")
        
        # Post with real posting enabled
        result = client.post_content(test_content, use_real_posting=True)
        
        if result.success:
            print("✅ SUCCESS! Content posted to LinkedIn!")
            print(f"📅 Posted at: {result.posted_at}")
            print("")
            print("🔍 Check your LinkedIn profile to see the post!")
        else:
            print("❌ Failed to post to LinkedIn")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("")
        print("💡 Troubleshooting tips:")
        print("1. Make sure Chrome browser is installed")
        print("2. Check your LinkedIn credentials in .env file")
        print("3. Ensure 2FA is disabled or use app passwords")
        print("4. Check your internet connection")

if __name__ == "__main__":
    test_real_posting()
