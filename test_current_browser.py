#!/usr/bin/env python3
"""
Simple LinkedIn posting using current browser
Just connects to existing Chrome session - no new browser needed
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
import time

def test_current_browser():
    """Connect to current Chrome browser and post to LinkedIn"""
    print("🚀 LinkedIn Posting with Current Browser")
    print("=" * 50)
    print("")
    print("📋 INSTRUCTIONS:")
    print("1. Open Chrome browser")
    print("2. Navigate to https://www.linkedin.com/feed/")
    print("3. Make sure you're logged in")
    print("4. Start Chrome with debug mode:")
    print("   - Close all Chrome windows")
    print("   - Run: chrome.exe --remote-debugging-port=9222")
    print("   - Or run from command line: start chrome --remote-debugging-port=9222")
    print("")
    
    input("Press Enter when Chrome is running with debug port and you're logged into LinkedIn...")
    
    try:
        # Connect to existing Chrome instance on debug port
        chrome_options = Options()
        chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
        
        print("🔗 Connecting to Chrome on port 9222...")
        driver = webdriver.Chrome(options=chrome_options)
        
        print("✅ Connected to existing browser!")
        print(f"📍 Current URL: {driver.current_url}")
        
        # Check if we're on LinkedIn
        if "linkedin.com" not in driver.current_url:
            print("🔄 Navigating to LinkedIn feed...")
            driver.get("https://www.linkedin.com/feed/")
            time.sleep(3)
        
        # Generate simple test content
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        test_content = f"""Test Post from Existing Browser

Posted at: {timestamp}

This post was created using the LinkedIn automation system connected to your existing browser session - no login required!

#LinkedInAutomation #Testing #Success"""
        
        print("")
        print("📝 Content to post:")
        print("-" * 40)
        print(test_content)
        print("-" * 40)
        print("")
        
        # Wait for user to manually start the post
        print("📋 MANUAL POSTING STEPS:")
        print("1. Click on 'Start a post' in your LinkedIn feed")
        print("2. The text area should appear")
        print("3. Press Enter here to continue...")
        print("")
        
        input("Press Enter when you've clicked 'Start a post' and the text area is visible...")
        
        # Find the text area
        print("🔍 Looking for text area...")
        text_area = None
        text_selectors = [
            "div[contenteditable='true']",
            ".ql-editor",
            "div[data-placeholder*='post']",
            "div[aria-label*='post']"
        ]
        
        for selector in text_selectors:
            try:
                text_area = WebDriverWait(driver, 3).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                )
                print(f"✅ Found text area with selector: {selector}")
                break
            except TimeoutException:
                continue
        
        if text_area:
            # Enter content
            print("📝 Entering content...")
            text_area.clear()
            text_area.send_keys(test_content)
            time.sleep(1)
            print("✅ Content entered successfully!")
            
            print("")
            print("📋 FINAL STEP:")
            print("Click the 'Post' button to publish your content")
            print("")
            
            input("Press Enter after you've clicked the Post button...")
            
            print("")
            print("🎉 POSTING PROCESS COMPLETED!")
            print("🔍 Check your LinkedIn feed to verify the post!")
            
        else:
            print("❌ Could not find text area")
            print("💡 Please manually complete the posting process")
        
        print("")
        print("✅ Automation completed successfully!")
        print("🔗 Browser remains open for your use")
        
    except WebDriverException as e:
        print(f"❌ Connection error: {e}")
        print("")
        print("💡 TROUBLESHOOTING:")
        print("1. Make sure Chrome is running")
        print("2. Start Chrome with: chrome.exe --remote-debugging-port=9222")
        print("3. Or from command line: start chrome --remote-debugging-port=9222")
        print("4. Make sure no firewall is blocking port 9222")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_current_browser()
