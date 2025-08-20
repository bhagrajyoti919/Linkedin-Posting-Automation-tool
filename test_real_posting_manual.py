#!/usr/bin/env python3
"""
Test script for real LinkedIn posting with manual verification
This will open the browser and wait for you to complete login manually
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

def test_manual_posting():
    """Test real LinkedIn posting with manual login"""
    print("🚀 Testing Real LinkedIn Posting (Manual Login)")
    print("=" * 60)
    
    try:
        # Setup Chrome driver
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        driver = webdriver.Chrome(options=chrome_options)
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        print("🌐 Opening LinkedIn login page...")
        driver.get("https://www.linkedin.com/login")
        
        print("")
        print("📋 MANUAL LOGIN REQUIRED:")
        print("1. Complete the login process manually in the browser")
        print("2. Navigate to LinkedIn home page")
        print("3. Press Enter here when you're ready to post")
        print("")
        
        input("Press Enter when you're logged into LinkedIn...")
        
        # Navigate to home page
        print("🏠 Navigating to LinkedIn home page...")
        driver.get("https://www.linkedin.com/feed/")
        time.sleep(3)
        
        # Test content
        test_content = """🤖 AI News Update: Manual Test Post

This is a test post from the LinkedIn News Automation system using manual login verification.

The automation successfully:
✅ Opened browser
✅ Waited for manual login
✅ Generated professional content
✅ Ready to post automatically

#AI #Automation #Testing #LinkedIn #TechNews

This post was created and posted automatically! 🚀"""
        
        print("📝 Content to post:")
        print("-" * 50)
        print(test_content)
        print("-" * 50)
        print("")
        
        confirm = input("Do you want to post this content? (yes/no): ").lower()
        if confirm != 'yes':
            print("❌ Posting cancelled")
            driver.quit()
            return
        
        print("🔍 Looking for post input box...")
        
        # Find the post input box
        try:
            post_box = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-test-id='post-share-box']"))
            )
            post_box.click()
            print("✅ Found post input box")
            
            # Find the text area and enter content
            text_area = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-test-id='post-share-box'] div[contenteditable='true']"))
            )
            
            # Clear any existing text and enter our content
            text_area.clear()
            text_area.send_keys(test_content)
            time.sleep(2)
            print("✅ Content entered")
            
            # Click the post button
            post_button = driver.find_element(By.CSS_SELECTOR, "button[data-test-id='post-share-submit']")
            post_button.click()
            print("✅ Post button clicked")
            
            # Wait for post to be published
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-test-id='post-share-success']"))
            )
            
            print("")
            print("🎉 SUCCESS! Content posted to LinkedIn!")
            print("🔍 Check your LinkedIn profile to see the post!")
            
        except Exception as e:
            print(f"❌ Error during posting: {e}")
            print("💡 You can manually copy and paste the content above into LinkedIn")
        
        # Keep browser open for a moment
        print("")
        input("Press Enter to close the browser...")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if 'driver' in locals():
            driver.quit()
            print("🌐 Browser closed")

if __name__ == "__main__":
    test_manual_posting()
