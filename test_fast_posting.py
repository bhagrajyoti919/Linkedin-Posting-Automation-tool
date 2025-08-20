#!/usr/bin/env python3
"""
Fast LinkedIn posting script - automated login and posting
Optimized for speed to avoid session timeouts
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_fast_posting():
    """Fast LinkedIn posting with automated login"""
    print("🚀 FAST LinkedIn Posting Test")
    print("=" * 50)
    
    # Get credentials from environment
    email = os.getenv('LINKEDIN_EMAIL')
    password = os.getenv('LINKEDIN_PASSWORD')
    
    if not email or not password:
        print("❌ Missing LinkedIn credentials in .env file")
        print("Please add LINKEDIN_EMAIL and LINKEDIN_PASSWORD to your .env file")
        return
    
    try:
        # Setup Chrome driver with optimized settings
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-images")  # Faster loading
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Add user agent
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
        
        print("🌐 Starting Chrome browser...")
        driver = webdriver.Chrome(options=chrome_options)
        
        print("🔐 Attempting automated login...")
        
        # Navigate to LinkedIn login page
        driver.get("https://www.linkedin.com/login")
        time.sleep(2)
        
        # Enter email
        email_field = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "username"))
        )
        email_field.send_keys(email)
        
        # Enter password
        password_field = driver.find_element(By.ID, "password")
        password_field.send_keys(password)
        
        # Click login button
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()
        
        print("⏳ Waiting for login to complete...")
        
        # Wait for login to complete (shorter timeout)
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-test-id='post-share-box']"))
            )
            print("✅ Login successful!")
        except TimeoutException:
            print("⚠️ Login timeout - checking if we're logged in anyway...")
            # Check if we're on the feed page
            if "feed" in driver.current_url:
                print("✅ Appears to be logged in, continuing...")
            else:
                print("❌ Login failed")
                driver.quit()
                return
        
        # Navigate to home page quickly
        print("🏠 Navigating to LinkedIn feed...")
        driver.get("https://www.linkedin.com/feed/")
        time.sleep(2)
        
        # Generate test content (without emojis to avoid ChromeDriver issues)
        test_content = """AI News Update: Fast Test Post

This is a test post from the LinkedIn News Automation system.

- Automated login successful
- Fast posting enabled
- Real-time automation working

#AI #Automation #LinkedIn #TechNews

Posted automatically!"""
        
        print("📝 Content to post:")
        print("-" * 40)
        print(test_content)
        print("-" * 40)
        print("")
        
        print("🔍 Looking for post input box...")
        
        # Find the post input box with multiple selectors
        post_box = None
        selectors = [
            "div[data-test-id='post-share-box']",
            "button[data-test-id='post-share-box']",
            "div[aria-label='Start a post']",
            "button[aria-label='Start a post']",
            "div[class*='share-box']",
            "button[class*='share-box']"
        ]
        
        for selector in selectors:
            try:
                post_box = WebDriverWait(driver, 3).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                )
                print(f"✅ Found post box with selector: {selector}")
                break
            except TimeoutException:
                continue
        
        if not post_box:
            print("❌ Could not find post input box")
            print("💡 Current page URL:", driver.current_url)
            driver.quit()
            return
        
        # Click the post box
        post_box.click()
        time.sleep(1)
        
        # Find the text area with multiple selectors
        text_area = None
        text_selectors = [
            "div[data-test-id='post-share-box'] div[contenteditable='true']",
            "div[contenteditable='true']",
            "textarea[placeholder*='post']",
            "div[aria-label*='post']",
            "div[class*='editor']"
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
        
        if not text_area:
            print("❌ Could not find text input area")
            driver.quit()
            return
        
        # Enter content
        text_area.clear()
        text_area.send_keys(test_content)
        time.sleep(1)
        print("✅ Content entered")
        
        # Find and click post button
        post_button = None
        button_selectors = [
            "button[data-test-id='post-share-submit']",
            "button[aria-label*='Post']",
            "button[class*='share']",
            "button:contains('Post')",
            "button[type='submit']"
        ]
        
        for selector in button_selectors:
            try:
                post_button = driver.find_element(By.CSS_SELECTOR, selector)
                if post_button.is_enabled():
                    print(f"✅ Found post button with selector: {selector}")
                    break
            except NoSuchElementException:
                continue
        
        if not post_button:
            print("❌ Could not find post button")
            driver.quit()
            return
        
        # Click post button
        post_button.click()
        print("✅ Post button clicked")
        
        # Wait for success (shorter timeout)
        try:
            WebDriverWait(driver, 8).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-test-id='post-share-success']"))
            )
            print("")
            print("🎉 SUCCESS! Content posted to LinkedIn!")
            print("🔍 Check your LinkedIn profile to see the post!")
        except TimeoutException:
            print("")
            print("⚠️ Post may have been successful but confirmation not detected")
            print("🔍 Please check your LinkedIn profile to confirm")
        
        # Keep browser open briefly
        print("")
        print("⏳ Keeping browser open for 5 seconds...")
        time.sleep(5)
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if 'driver' in locals():
            driver.quit()
            print("🌐 Browser closed")

if __name__ == "__main__":
    test_fast_posting()
