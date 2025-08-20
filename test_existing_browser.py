#!/usr/bin/env python3
"""
LinkedIn posting script using existing browser session
Connects to your already-open Chrome browser to avoid login issues
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
import time
import subprocess
import psutil

def find_chrome_debug_port():
    """Find Chrome processes with debug port enabled"""
    debug_ports = []
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            if proc.info['name'] and 'chrome' in proc.info['name'].lower():
                cmdline = proc.info['cmdline']
                if cmdline:
                    for arg in cmdline:
                        if '--remote-debugging-port=' in str(arg):
                            port = str(arg).split('=')[1]
                            debug_ports.append(int(port))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return debug_ports

def start_chrome_with_debug():
    """Start Chrome with remote debugging enabled"""
    debug_port = 9222
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    
    # Alternative Chrome paths
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Users\{}\AppData\Local\Google\Chrome\Application\chrome.exe".format(os.getenv('USERNAME', 'User'))
    ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            chrome_path = path
            break
    
    try:
        # Start Chrome with debugging
        subprocess.Popen([
            chrome_path,
            f"--remote-debugging-port={debug_port}",
            "--user-data-dir=" + os.path.join(os.getenv('TEMP', '.'), 'chrome_debug'),
            "https://www.linkedin.com/feed/"
        ])
        
        print(f"🌐 Started Chrome with debug port {debug_port}")
        print("📋 Please log into LinkedIn manually in the browser that just opened")
        input("Press Enter when you're logged into LinkedIn and on the feed page...")
        
        return debug_port
    except Exception as e:
        print(f"❌ Failed to start Chrome: {e}")
        return None

def test_existing_browser():
    """Test LinkedIn posting using existing browser session"""
    print("🚀 LinkedIn Posting with Existing Browser")
    print("=" * 50)
    
    # Check for existing Chrome debug sessions
    debug_ports = find_chrome_debug_port()
    
    if not debug_ports:
        print("🌐 No Chrome debug session found. Starting new one...")
        debug_port = start_chrome_with_debug()
        if not debug_port:
            print("❌ Failed to start Chrome with debugging. Please start Chrome manually with:")
            print("chrome.exe --remote-debugging-port=9222")
            return
    else:
        debug_port = debug_ports[0]
        print(f"✅ Found existing Chrome debug session on port {debug_port}")
    
    try:
        # Connect to existing Chrome instance
        chrome_options = Options()
        chrome_options.add_experimental_option("debuggerAddress", f"127.0.0.1:{debug_port}")
        
        print(f"🔗 Connecting to Chrome on port {debug_port}...")
        driver = webdriver.Chrome(options=chrome_options)
        
        print("✅ Connected to existing browser!")
        print(f"📍 Current URL: {driver.current_url}")
        
        # Check if we're on LinkedIn
        if "linkedin.com" not in driver.current_url:
            print("🔄 Navigating to LinkedIn...")
            driver.get("https://www.linkedin.com/feed/")
            time.sleep(3)
        
        # Generate test content (without emojis)
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        test_content = f"""LinkedIn Automation Test Post

Posted at: {timestamp}

This post was created using the LinkedIn News Automation system with an existing browser session.

Features tested:
- Existing browser connection
- No login required
- No session timeout
- Real-time posting

#AI #Automation #LinkedIn #TechNews #Testing

Successfully posted from existing session!"""
        
        print("📝 Content to post:")
        print("-" * 40)
        print(test_content)
        print("-" * 40)
        print("")
        
        print("🔍 Looking for post input box...")
        
        # Find the post input box with multiple selectors
        post_box = None
        selectors = [
            "button[aria-label*='Start a post']",
            "div[aria-label*='Start a post']", 
            "button[data-test-id='post-share-box']",
            "div[data-test-id='post-share-box']",
            "div[class*='share-box']",
            "button[class*='share-box']",
            ".share-box-feed-entry__trigger",
            ".artdeco-button--tertiary"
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
            print("💡 Current page source (first 500 chars):")
            print(driver.page_source[:500])
            print("...")
            
            # Try to find any clickable elements with 'post' in text
            try:
                post_elements = driver.find_elements(By.XPATH, "//*[contains(text(), 'Start a post') or contains(text(), 'Share') or contains(text(), 'Post')]")
                if post_elements:
                    print(f"🔍 Found {len(post_elements)} elements with post-related text")
                    post_box = post_elements[0]
                    print("✅ Using first post-related element")
            except:
                pass
        
        if not post_box:
            print("❌ Still cannot find post box. Manual intervention needed.")
            input("Please click on the 'Start a post' area and press Enter...")
        else:
            # Click the post box
            print("🖱️ Clicking post box...")
            driver.execute_script("arguments[0].click();", post_box)
            time.sleep(2)
        
        # Find the text area with multiple selectors
        text_area = None
        text_selectors = [
            "div[contenteditable='true']",
            "div[data-test-id='post-share-box'] div[contenteditable='true']",
            "textarea[placeholder*='post']",
            "div[aria-label*='post']",
            "div[class*='editor']",
            ".ql-editor"
        ]
        
        for selector in text_selectors:
            try:
                text_area = WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                )
                print(f"✅ Found text area with selector: {selector}")
                break
            except TimeoutException:
                continue
        
        if not text_area:
            print("❌ Could not find text input area")
            print("💡 Please manually click in the text area and press Enter...")
            input("Press Enter when text area is active...")
            
            # Try again after manual intervention
            for selector in text_selectors:
                try:
                    text_area = driver.find_element(By.CSS_SELECTOR, selector)
                    print(f"✅ Found text area after manual intervention: {selector}")
                    break
                except:
                    continue
        
        if text_area:
            # Clear and enter content
            print("📝 Entering content...")
            text_area.clear()
            text_area.send_keys(test_content)
            time.sleep(2)
            print("✅ Content entered")
        
        # Find and click post button
        post_button = None
        button_selectors = [
            "button[aria-label*='Post']",
            "button[data-test-id='post-share-submit']",
            "button[class*='share-actions__primary-button']",
            "button[class*='share']",
            "button:contains('Post')",
            "button[type='submit']",
            ".share-actions__primary-button"
        ]
        
        for selector in button_selectors:
            try:
                post_button = driver.find_element(By.CSS_SELECTOR, selector)
                if post_button.is_enabled() and post_button.is_displayed():
                    print(f"✅ Found post button with selector: {selector}")
                    break
            except NoSuchElementException:
                continue
        
        if not post_button:
            print("❌ Could not find post button")
            print("💡 Please manually click the Post button...")
            input("Press Enter after you've clicked Post...")
        else:
            # Click post button
            print("🖱️ Clicking post button...")
            driver.execute_script("arguments[0].click();", post_button)
            print("✅ Post button clicked")
            
            # Wait for success
            try:
                # Look for various success indicators
                success_selectors = [
                    "div[data-test-id='post-share-success']",
                    ".feed-shared-update-v2",
                    "[data-test-id='share-succeeded']"
                ]
                
                for selector in success_selectors:
                    try:
                        WebDriverWait(driver, 5).until(
                            EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                        )
                        print("🎉 SUCCESS! Post confirmation detected!")
                        break
                    except TimeoutException:
                        continue
                else:
                    print("⚠️ Post submitted but confirmation not detected")
                    
            except Exception as e:
                print(f"⚠️ Post may have been successful: {e}")
        
        print("")
        print("🎉 POSTING COMPLETED!")
        print("🔍 Check your LinkedIn feed to see the post!")
        print("")
        print("⏳ Keeping browser connection open...")
        print("💡 The browser will remain open for you to verify the post")
        
        # Don't close the browser - let user verify
        input("Press Enter when you're done verifying the post...")
        
    except WebDriverException as e:
        print(f"❌ Browser connection error: {e}")
        print("💡 Make sure Chrome is running with --remote-debugging-port=9222")
        print("💡 You can start it manually with: chrome.exe --remote-debugging-port=9222")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        print("🔗 Browser connection closed (browser remains open)")

if __name__ == "__main__":
    test_existing_browser()
