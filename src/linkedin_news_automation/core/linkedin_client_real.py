from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
import logging
import time
from typing import Optional, Dict, Any
from ..models.post import LinkedInPost

class LinkedInClientReal:
    """Optimized real LinkedIn client using Selenium for actual posting"""
    
    def __init__(self, email: str, password: str, headless: bool = False, use_existing_browser: bool = False):
        self.logger = logging.getLogger(__name__)
        self.email = email
        self.password = password
        self.headless = headless
        self.use_existing_browser = use_existing_browser
        self.driver = None
        self._setup_driver()
        if not use_existing_browser:
            self._login()
    
    def _setup_driver(self) -> None:
        """Setup Chrome WebDriver with optimized options"""
        chrome_options = Options()
        
        if self.headless:
            chrome_options.add_argument("--headless")
        
        # Performance optimizations
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-images")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Add user agent
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
        
        if self.use_existing_browser:
            # Connect to existing browser
            chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
        
        try:
            # Use webdriver-manager for automatic ChromeDriver management
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            if not self.use_existing_browser:
                self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            self.logger.info("Chrome WebDriver setup completed")
        except Exception as e:
            self.logger.error(f"Failed to setup Chrome WebDriver: {e}")
            raise
    
    def _login(self) -> None:
        """Login to LinkedIn with improved error handling"""
        try:
            self.logger.info("Logging into LinkedIn...")
            
            # Navigate to LinkedIn login page
            self.driver.get("https://www.linkedin.com/login")
            time.sleep(3)
            
            # Enter email
            email_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            email_field.send_keys(self.email)
            
            # Enter password
            password_field = self.driver.find_element(By.ID, "password")
            password_field.send_keys(self.password)
            
            # Click login button
            login_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            login_button.click()
            
            # Wait for login to complete with multiple success indicators
            success_selectors = [
                "div[data-test-id='post-share-box']",
                ".feed-shared-update-v2",
                ".global-nav"
            ]
            
            for selector in success_selectors:
                try:
                    WebDriverWait(self.driver, 5).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    self.logger.info("Successfully logged into LinkedIn")
                    return
                except TimeoutException:
                    continue
            
            self.logger.warning("Login may not have completed successfully")
            
        except TimeoutException:
            self.logger.error("Login timeout - check credentials or 2FA")
            raise
        except Exception as e:
            self.logger.error(f"Login failed: {e}")
            raise
    
    def post_content(self, content: str) -> LinkedInPost:
        """
        Post content to LinkedIn using Selenium with improved selectors
        
        Args:
            content: Content to post
            
        Returns:
            LinkedInPost object with result
        """
        linkedin_post = LinkedInPost(content=content)
        
        try:
            self.logger.info("Starting LinkedIn post...")
            
            # Navigate to LinkedIn home page
            self.driver.get("https://www.linkedin.com/feed/")
            time.sleep(3)
            
            # Find the post input box with multiple selectors
            post_box = None
            selectors = [
                "button[aria-label*='Start a post']",
                "div[aria-label*='Start a post']", 
                "button[data-test-id='post-share-box']",
                "div[data-test-id='post-share-box']",
                "div[class*='share-box']",
                "button[class*='share-box']"
            ]
            
            for selector in selectors:
                try:
                    post_box = WebDriverWait(self.driver, 3).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                    )
                    self.logger.info(f"Found post box with selector: {selector}")
                    break
                except TimeoutException:
                    continue
            
            if not post_box:
                raise Exception("Could not find post input box")
            
            # Click the post box
            post_box.click()
            time.sleep(2)
            
            # Find the text area with multiple selectors
            text_area = None
            text_selectors = [
                "div[contenteditable='true']",
                "div[data-test-id='post-share-box'] div[contenteditable='true']",
                "textarea[placeholder*='post']",
                "div[aria-label*='post']",
                "div[class*='editor']"
            ]
            
            for selector in text_selectors:
                try:
                    text_area = WebDriverWait(self.driver, 5).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    self.logger.info(f"Found text area with selector: {selector}")
                    break
                except TimeoutException:
                    continue
            
            if not text_area:
                raise Exception("Could not find text input area")
            
            # Clear and enter content
            text_area.clear()
            text_area.send_keys(content)
            time.sleep(2)
            
            # Find and click post button
            post_button = None
            button_selectors = [
                "button[aria-label*='Post']",
                "button[data-test-id='post-share-submit']",
                "button[class*='share-actions__primary-button']",
                "button[class*='share']"
            ]
            
            for selector in button_selectors:
                try:
                    post_button = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if post_button.is_enabled() and post_button.is_displayed():
                        self.logger.info(f"Found post button with selector: {selector}")
                        break
                except NoSuchElementException:
                    continue
            
            if not post_button:
                raise Exception("Could not find post button")
            
            # Click post button
            post_button.click()
            
            # Wait for success
            time.sleep(3)
            
            linkedin_post.success = True
            linkedin_post.posted_at = datetime.now()
            self.logger.info("Successfully posted to LinkedIn!")
            
        except Exception as e:
            self.logger.error(f"Failed to post to LinkedIn: {e}")
            linkedin_post.success = False
        
        return linkedin_post
    
    def close(self) -> None:
        """Close the browser"""
        if self.driver:
            self.driver.quit()
            self.logger.info("Browser closed")
    
    def __del__(self):
        """Cleanup when object is destroyed"""
        self.close()
