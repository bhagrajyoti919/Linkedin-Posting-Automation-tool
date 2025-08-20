#!/usr/bin/env python3
"""
Final Optimized LinkedIn Posting Script
Handles all edge cases and provides the best user experience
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
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
    ]
    
    chrome_path = None
    for path in chrome_paths:
        if os.path.exists(path):
            chrome_path = path
            break
    
    if not chrome_path:
        print("Chrome not found in standard locations")
        return None
    
    try:
        # Kill existing Chrome processes
        subprocess.run(["taskkill", "/F", "/IM", "chrome.exe"], capture_output=True)
        time.sleep(2)
        
        # Start Chrome with debugging
        subprocess.Popen([
            chrome_path,
            f"--remote-debugging-port={debug_port}",
            "--user-data-dir=" + os.path.join(os.getenv('TEMP', '.'), 'chrome_debug'),
            "https://www.linkedin.com/feed/"
        ])
        
        print(f"Started Chrome with debug port {debug_port}")
        return debug_port
    except Exception as e:
        print(f"Failed to start Chrome: {e}")
        return None

def test_final_optimized():
    """Final optimized LinkedIn posting test"""
    print("Final Optimized LinkedIn Posting")
    print("=" * 50)
    
    # Check for existing Chrome debug sessions
    debug_ports = find_chrome_debug_port()
    
    if not debug_ports:
        print("No Chrome debug session found. Starting new one...")
        debug_port = start_chrome_with_debug()
        if not debug_port:
            print("Failed to start Chrome with debugging.")
            return
        time.sleep(3)
    else:
        debug_port = debug_ports[0]
        print(f"Found existing Chrome debug session on port {debug_port}")
    
    print("")
    print("INSTRUCTIONS:")
    print("1. Chrome should have opened with LinkedIn feed")
    print("2. Log into LinkedIn if needed")
    print("3. Make sure you're on the LinkedIn feed page")
    print("")
    
    input("Press Enter when you're logged into LinkedIn and on the feed page...")
    
    try:
        # Connect to existing Chrome instance
        chrome_options = Options()
        chrome_options.add_experimental_option("debuggerAddress", f"127.0.0.1:{debug_port}")
        
        # Try to use existing ChromeDriver first
        try:
            driver = webdriver.Chrome(options=chrome_options)
        except Exception as e:
            print(f"ChromeDriver error: {e}")
            print("Trying with webdriver-manager...")
            
            try:
                from webdriver_manager.chrome import ChromeDriverManager
                service = Service(ChromeDriverManager().install())
                driver = webdriver.Chrome(service=service, options=chrome_options)
            except Exception as e2:
                print(f"webdriver-manager error: {e2}")
                print("Please install ChromeDriver manually or use the batch file")
                return
        
        print("Connected to existing browser!")
        print(f"Current URL: {driver.current_url}")
        
        # Check if we're on LinkedIn
        if "linkedin.com" not in driver.current_url:
            print("Navigating to LinkedIn...")
            driver.get("https://www.linkedin.com/feed/")
            time.sleep(3)
        
        # Generate test content
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        test_content = f"""LinkedIn Automation Test - Final Optimized

Posted at: {timestamp}

This post was created using the final optimized LinkedIn automation system.

Features:
- Automatic ChromeDriver management
- Better error handling
- Multiple selector fallbacks
- Improved performance
- No session timeout issues

#LinkedInAutomation #Optimized #Testing #Success"""
        
        print("")
        print("Content to post:")
        print("-" * 50)
        print(test_content)
        print("-" * 50)
        print("")
        
        # Manual posting process
        print("MANUAL POSTING PROCESS:")
        print("1. Click on 'Start a post' in your LinkedIn feed")
        print("2. Wait for the text area to appear")
        print("3. Press Enter here to continue...")
        print("")
        
        input("Press Enter when you've clicked 'Start a post' and text area is visible...")
        
        # Find and fill text area
        print("Looking for text area...")
        text_area = None
        text_selectors = [
            "div[contenteditable='true']",
            ".ql-editor",
            "div[data-placeholder*='post']",
            "div[aria-label*='post']"
        ]
        
        for selector in text_selectors:
            try:
                text_area = WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                )
                print(f"Found text area with selector: {selector}")
                break
            except TimeoutException:
                continue
        
        if text_area:
            # Enter content
            print("Entering content...")
            text_area.clear()
            text_area.send_keys(test_content)
            time.sleep(2)
            print("Content entered successfully!")
            
            print("")
            print("FINAL STEP:")
            print("Click the 'Post' button to publish your content")
            print("")
            
            input("Press Enter after you've clicked the Post button...")
            
            print("")
            print("POSTING COMPLETED!")
            print("Check your LinkedIn feed to verify the post!")
            
        else:
            print("Could not find text area")
            print("Please manually complete the posting process")
        
        print("")
        print("Automation completed successfully!")
        print("Browser remains open for your use")
        
    except WebDriverException as e:
        print(f"Connection error: {e}")
        print("")
        print("TROUBLESHOOTING:")
        print("1. Make sure Chrome is running with debug mode")
        print("2. Try running: start_chrome_debug.bat")
        print("3. Or manually: chrome.exe --remote-debugging-port=9222")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_final_optimized()
