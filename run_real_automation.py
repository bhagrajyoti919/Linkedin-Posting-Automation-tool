#!/usr/bin/env python3
"""
Run Real LinkedIn Automation
Uses the existing automation system to post real content from Reddit
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from linkedin_news_automation.scripts.automation_runner import LinkedInNewsAutomation
from linkedin_news_automation.utils.config_loader import ConfigLoader
from linkedin_news_automation.utils.logger import setup_logger
import time
from datetime import datetime

def main():
    """Run the real LinkedIn automation with actual content"""
    print("LinkedIn News Automation - Real Content Posting")
    print("=" * 60)
    
    # Setup logging
    logger = setup_logger()
    logger.info("Starting real LinkedIn automation")
    
    try:
        # Load configuration
        config = ConfigLoader()
        
        # Check if we have the required credentials
        if not config.linkedin_email or not config.linkedin_password:
            print("ERROR: Missing LinkedIn credentials")
            print("Please add to your .env file:")
            print("LINKEDIN_EMAIL=your_email@example.com")
            print("LINKEDIN_PASSWORD=your_password")
            return
        
        if not config.reddit_client_id or not config.reddit_client_secret:
            print("ERROR: Missing Reddit credentials")
            print("Please add to your .env file:")
            print("REDDIT_CLIENT_ID=your_reddit_client_id")
            print("REDDIT_CLIENT_SECRET=your_reddit_client_secret")
            return
        
        print("✅ Configuration loaded successfully")
        print(f"📧 LinkedIn Email: {config.linkedin_email}")
        print(f"🔑 Reddit Client ID: {config.reddit_client_id}")
        
        # Create automation instance
        automation = LinkedInNewsAutomation(
            linkedin_email=config.linkedin_email,
            linkedin_password=config.linkedin_password,
            reddit_client_id=config.reddit_client_id,
            reddit_client_secret=config.reddit_client_secret,
            reddit_user_agent=config.reddit_user_agent
        )
        
        print("")
        print("🚀 Starting automation with REAL content posting...")
        print("This will:")
        print("1. Fetch trending content from Reddit")
        print("2. Format it for LinkedIn")
        print("3. Post it to your LinkedIn profile")
        print("4. Use REAL posting (not simulation)")
        print("")
        
        # Confirm before proceeding
        confirm = input("Do you want to proceed with REAL posting? (yes/no): ").lower()
        if confirm not in ['yes', 'y']:
            print("Automation cancelled by user")
            return
        
        # Run automation with real posting enabled
        print("")
        print("🔄 Running automation...")
        start_time = time.time()
        
        success = automation.run_automation(use_real_posting=True)
        
        end_time = time.time()
        duration = end_time - start_time
        
        print("")
        print("=" * 60)
        print("AUTOMATION COMPLETED")
        print("=" * 60)
        print(f"⏱️ Duration: {duration:.2f} seconds")
        
        if success:
            print("✅ SUCCESS! Real content posted to LinkedIn!")
            print("🔍 Check your LinkedIn feed to see the posts!")
        else:
            print("❌ Automation completed but some issues occurred")
            print("Check the logs above for details")
        
        print("")
        print("📊 Summary:")
        print(f"- Content fetched from Reddit: {len(automation.content_selector.reddit_posts) if hasattr(automation, 'content_selector') else 'Unknown'}")
        print(f"- Posts attempted: {len(automation.linkedin_posts) if hasattr(automation, 'linkedin_posts') else 'Unknown'}")
        print(f"- Successful posts: {len([p for p in automation.linkedin_posts if p.success]) if hasattr(automation, 'linkedin_posts') else 'Unknown'}")
        
    except Exception as e:
        print(f"❌ Error running automation: {e}")
        logger.error(f"Automation failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n❌ Automation failed. Please check the errors above.")
        sys.exit(1)
    else:
        print("\n🎉 Automation completed successfully!")
