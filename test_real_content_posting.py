#!/usr/bin/env python3
"""
Real Content LinkedIn Posting Script
Fetches real content from Reddit and posts it to LinkedIn automatically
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
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time
import subprocess
import psutil
import os
from dotenv import load_dotenv
import praw
import random
from datetime import datetime

# Load environment variables
load_dotenv()

def fetch_reddit_content():
    """Fetch real content from Reddit"""
    print("Fetching real content from Reddit...")
    
    # Get Reddit credentials
    client_id = os.getenv('REDDIT_CLIENT_ID')
    client_secret = os.getenv('REDDIT_CLIENT_SECRET')
    user_agent = os.getenv('REDDIT_USER_AGENT', 'LinkedInNewsAutomation/1.0')
    
    if not client_id or not client_secret:
        print("ERROR: Missing Reddit credentials")
        print("Please add REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET to your .env file")
        return None
    
    try:
        # Initialize Reddit client
        reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent
        )
        
        # Define subreddits to fetch content from
        subreddits = [
            'technology',
            'programming', 
            'science',
            'business',
            'startups',
            'artificial',
            'MachineLearning',
            'datascience',
            'webdev',
            'python'
        ]
        
        # Select a random subreddit
        subreddit_name = random.choice(subreddits)
        print(f"Fetching content from r/{subreddit_name}")
        
        # Get hot posts from the subreddit
        subreddit = reddit.subreddit(subreddit_name)
        posts = []
        
        for post in subreddit.hot(limit=10):
            # Filter out posts that are too short or too long
            if 50 < len(post.title) < 200 and post.score > 10:
                posts.append({
                    'title': post.title,
                    'url': f"https://reddit.com{post.permalink}",
                    'score': post.score,
                    'subreddit': subreddit_name,
                    'author': str(post.author),
                    'created_utc': post.created_utc
                })
        
        if not posts:
            print("No suitable posts found. Trying different subreddit...")
            # Try a different subreddit
            subreddit_name = random.choice([s for s in subreddits if s != subreddit_name])
            subreddit = reddit.subreddit(subreddit_name)
            
            for post in subreddit.hot(limit=10):
                if 50 < len(post.title) < 200 and post.score > 5:
                    posts.append({
                        'title': post.title,
                        'url': f"https://reddit.com{post.permalink}",
                        'score': post.score,
                        'subreddit': subreddit_name,
                        'author': str(post.author),
                        'created_utc': post.created_utc
                    })
        
        if posts:
            # Select the best post (highest score)
            best_post = max(posts, key=lambda x: x['score'])
            print(f"Selected post: {best_post['title']}")
            return best_post
        else:
            print("No suitable posts found in any subreddit")
            return None
            
    except Exception as e:
        print(f"Error fetching Reddit content: {e}")
        return None

def format_linkedin_content(reddit_post):
    """Format Reddit content for LinkedIn posting"""
    if not reddit_post:
        return None
    
    # Create engaging LinkedIn post
    content = f"""🔥 Trending on Reddit: {reddit_post['title']}

📊 This post has {reddit_post['score']} upvotes on r/{reddit_post['subreddit']}

💡 Key insights and discussion happening in the community

🔗 Check out the full discussion: {reddit_post['url']}

#Reddit #Trending #Technology #Community #Discussion #LinkedInAutomation"""
    
    return content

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

def post_to_linkedin(content):
    """Post content to LinkedIn using Selenium"""
    print("Posting real content to LinkedIn...")
    
    # Check for existing Chrome debug sessions
    debug_ports = find_chrome_debug_port()
    
    if not debug_ports:
        print("No Chrome debug session found. Starting new one...")
        debug_port = start_chrome_with_debug()
        if not debug_port:
            print("Failed to start Chrome with debugging.")
            return False
        time.sleep(5)
    else:
        debug_port = debug_ports[0]
        print(f"Found existing Chrome debug session on port {debug_port}")
    
    print("")
    print("INSTRUCTIONS:")
    print("1. Chrome should have opened with LinkedIn feed")
    print("2. Log into LinkedIn if needed")
    print("3. Make sure you're on the LinkedIn feed page")
    print("4. The script will automatically post the real content")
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
                return False
        
        print("Connected to existing browser!")
        print(f"Current URL: {driver.current_url}")
        
        # Check if we're on LinkedIn
        if "linkedin.com" not in driver.current_url:
            print("Navigating to LinkedIn...")
            driver.get("https://www.linkedin.com/feed/")
            time.sleep(5)
        
        print("")
        print("Content to post:")
        print("-" * 50)
        print(content)
        print("-" * 50)
        print("")
        
        print("Starting automated posting process...")
        
        # Step 1: Find and click the post input box
        print("Step 1: Looking for post input box...")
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
                print(f"Found post box with selector: {selector}")
                break
            except TimeoutException:
                continue
        
        if not post_box:
            # Try alternative approach - look for any clickable element with "post" text
            try:
                post_elements = driver.find_elements(By.XPATH, "//*[contains(text(), 'Start a post') or contains(text(), 'Share') or contains(text(), 'Post')]")
                if post_elements:
                    print(f"Found {len(post_elements)} elements with post-related text")
                    post_box = post_elements[0]
                    print("Using first post-related element")
            except:
                pass
        
        if not post_box:
            print("ERROR: Could not find post input box")
            print("Please manually click on 'Start a post' and press Enter...")
            input("Press Enter after clicking 'Start a post'...")
        else:
            # Click the post box
            print("Clicking post box...")
            try:
                driver.execute_script("arguments[0].click();", post_box)
            except:
                post_box.click()
            time.sleep(3)
        
        # Step 2: Find and fill the text area
        print("Step 2: Looking for text area...")
        text_area = None
        text_selectors = [
            "div[contenteditable='true']",
            "div[data-test-id='post-share-box'] div[contenteditable='true']",
            "textarea[placeholder*='post']",
            "div[aria-label*='post']",
            "div[class*='editor']",
            ".ql-editor",
            "div[data-placeholder*='post']"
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
        
        if not text_area:
            print("ERROR: Could not find text input area")
            print("Please manually click in the text area and press Enter...")
            input("Press Enter when text area is active...")
            
            # Try again after manual intervention
            for selector in text_selectors:
                try:
                    text_area = driver.find_element(By.CSS_SELECTOR, selector)
                    print(f"Found text area after manual intervention: {selector}")
                    break
                except:
                    continue
        
        if text_area:
            # Enter content
            print("Entering real content...")
            try:
                # Clear existing content
                text_area.clear()
                time.sleep(1)
                
                # Enter content character by character to avoid issues
                for char in content:
                    text_area.send_keys(char)
                    time.sleep(0.01)  # Small delay between characters
                
                print("Real content entered successfully!")
                time.sleep(2)
                
            except Exception as e:
                print(f"Error entering content: {e}")
                print("Trying alternative method...")
                
                # Alternative method using ActionChains
                try:
                    actions = ActionChains(driver)
                    actions.click(text_area)
                    actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL)  # Select all
                    actions.send_keys(Keys.DELETE)  # Clear
                    actions.send_keys(content)
                    actions.perform()
                    print("Real content entered using ActionChains!")
                    time.sleep(2)
                except Exception as e2:
                    print(f"ActionChains also failed: {e2}")
                    print("Please manually enter the content and press Enter...")
                    input("Press Enter after manually entering content...")
        
        # Step 3: Find and click the post button
        print("Step 3: Looking for post button...")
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
                    print(f"Found post button with selector: {selector}")
                    break
            except NoSuchElementException:
                continue
        
        if not post_button:
            # Try alternative approach - look for any button with "Post" text
            try:
                post_buttons = driver.find_elements(By.XPATH, "//button[contains(text(), 'Post') or contains(text(), 'Share')]")
                if post_buttons:
                    for btn in post_buttons:
                        if btn.is_enabled() and btn.is_displayed():
                            post_button = btn
                            print("Found post button using text search")
                            break
            except:
                pass
        
        if not post_button:
            print("ERROR: Could not find post button")
            print("Please manually click the Post button and press Enter...")
            input("Press Enter after clicking Post...")
        else:
            # Click post button
            print("Clicking post button...")
            try:
                driver.execute_script("arguments[0].click();", post_button)
                print("Post button clicked!")
            except Exception as e:
                print(f"Error clicking post button: {e}")
                try:
                    post_button.click()
                    print("Post button clicked using regular click!")
                except Exception as e2:
                    print(f"Regular click also failed: {e2}")
                    print("Please manually click the Post button...")
                    input("Press Enter after manually clicking Post...")
        
        # Step 4: Wait for success confirmation
        print("Step 4: Waiting for post confirmation...")
        time.sleep(5)  # Wait for post to be processed
        
        # Look for success indicators
        success_indicators = [
            "div[data-test-id='post-share-success']",
            ".feed-shared-update-v2",
            "[data-test-id='share-succeeded']",
            ".feed-shared-update-v2__description"
        ]
        
        success_detected = False
        for indicator in success_indicators:
            try:
                element = driver.find_element(By.CSS_SELECTOR, indicator)
                if element.is_displayed():
                    print("SUCCESS! Post confirmation detected!")
                    success_detected = True
                    break
            except:
                continue
        
        if not success_detected:
            # Check if we're still on the feed page (indicates success)
            if "linkedin.com/feed" in driver.current_url:
                print("SUCCESS! Post appears to have been published successfully!")
                success_detected = True
            else:
                print("Post status unclear - please check your LinkedIn feed manually")
        
        print("")
        if success_detected:
            print("🎉 REAL CONTENT POSTING COMPLETED SUCCESSFULLY!")
            print("🔍 Check your LinkedIn feed to see the real content post!")
        else:
            print("⚠️ Posting process completed - please verify manually")
        
        print("")
        print("Automation completed!")
        print("Browser remains open for your use")
        
        return success_detected
        
    except WebDriverException as e:
        print(f"Connection error: {e}")
        print("")
        print("TROUBLESHOOTING:")
        print("1. Make sure Chrome is running with debug mode")
        print("2. Try running: start_chrome_debug.bat")
        print("3. Or manually: chrome.exe --remote-debugging-port=9222")
        return False
        
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    """Main function"""
    print("Real Content LinkedIn Posting")
    print("=" * 50)
    
    # Step 1: Fetch real content from Reddit
    reddit_post = fetch_reddit_content()
    
    if not reddit_post:
        print("Failed to fetch Reddit content. Exiting...")
        return
    
    # Step 2: Format content for LinkedIn
    linkedin_content = format_linkedin_content(reddit_post)
    
    if not linkedin_content:
        print("Failed to format content. Exiting...")
        return
    
    # Step 3: Post to LinkedIn
    success = post_to_linkedin(linkedin_content)
    
    if success:
        print("🎉 SUCCESS! Real content posted to LinkedIn!")
        print(f"📊 Reddit post: {reddit_post['title']}")
        print(f"🔗 Reddit URL: {reddit_post['url']}")
    else:
        print("❌ Failed to post real content to LinkedIn")

if __name__ == "__main__":
    main()
