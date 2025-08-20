#!/usr/bin/env python3
"""
LinkedIn API Direct Posting Script
Uses LinkedIn's API directly for guaranteed real-time posting
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

import requests
import json
import time
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_linkedin_access_token():
    """Get LinkedIn access token using credentials"""
    email = os.getenv('LINKEDIN_EMAIL')
    password = os.getenv('LINKEDIN_PASSWORD')
    
    if not email or not password:
        print("ERROR: Missing LinkedIn credentials in .env file")
        print("Please add LINKEDIN_EMAIL and LINKEDIN_PASSWORD to your .env file")
        return None
    
    # LinkedIn OAuth endpoints
    auth_url = "https://www.linkedin.com/oauth/v2/authorization"
    token_url = "https://www.linkedin.com/oauth/v2/accessToken"
    
    # You'll need to register your app with LinkedIn to get these
    client_id = os.getenv('LINKEDIN_CLIENT_ID')
    client_secret = os.getenv('LINKEDIN_CLIENT_SECRET')
    
    if not client_id or not client_secret:
        print("ERROR: Missing LinkedIn API credentials")
        print("Please add LINKEDIN_CLIENT_ID and LINKEDIN_CLIENT_SECRET to your .env file")
        print("You need to register your app at: https://www.linkedin.com/developers/")
        return None
    
    try:
        # Step 1: Get authorization code
        auth_params = {
            'response_type': 'code',
            'client_id': client_id,
            'redirect_uri': 'http://localhost:8000/callback',
            'scope': 'w_member_social',
            'state': 'random_state_string'
        }
        
        print("Please visit this URL to authorize the app:")
        auth_url_with_params = f"{auth_url}?{'&'.join([f'{k}={v}' for k, v in auth_params.items()])}"
        print(auth_url_with_params)
        
        auth_code = input("Enter the authorization code from the redirect URL: ")
        
        # Step 2: Exchange authorization code for access token
        token_data = {
            'grant_type': 'authorization_code',
            'code': auth_code,
            'client_id': client_id,
            'client_secret': client_secret,
            'redirect_uri': 'http://localhost:8000/callback'
        }
        
        response = requests.post(token_url, data=token_data)
        
        if response.status_code == 200:
            token_info = response.json()
            return token_info.get('access_token')
        else:
            print(f"Error getting access token: {response.status_code} - {response.text}")
            return None
            
    except Exception as e:
        print(f"Error in OAuth process: {e}")
        return None

def post_to_linkedin_api(content, access_token):
    """Post content to LinkedIn using the API"""
    if not access_token:
        print("ERROR: No access token available")
        return False
    
    # LinkedIn API endpoint for posting
    api_url = "https://api.linkedin.com/v2/ugcPosts"
    
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json',
        'X-Restli-Protocol-Version': '2.0.0'
    }
    
    # Get user profile first
    try:
        profile_response = requests.get(
            "https://api.linkedin.com/v2/me",
            headers=headers
        )
        
        if profile_response.status_code != 200:
            print(f"Error getting profile: {profile_response.status_code}")
            return False
        
        profile_data = profile_response.json()
        author_urn = f"urn:li:person:{profile_data['id']}"
        
    except Exception as e:
        print(f"Error getting user profile: {e}")
        return False
    
    # Prepare post data
    post_data = {
        "author": author_urn,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {
                    "text": content
                },
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }
    
    try:
        response = requests.post(api_url, headers=headers, json=post_data)
        
        if response.status_code in [200, 201]:
            print("SUCCESS! Post published via LinkedIn API!")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"Error posting via API: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"Error in API posting: {e}")
        return False

def test_api_posting():
    """Test LinkedIn API posting"""
    print("LinkedIn API Direct Posting Test")
    print("=" * 50)
    
    # Get access token
    print("Getting LinkedIn access token...")
    access_token = get_linkedin_access_token()
    
    if not access_token:
        print("Failed to get access token. Trying alternative method...")
        return False
    
    # Generate test content
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    test_content = f"""LinkedIn API Direct Posting Test

Posted at: {timestamp}

This post was created using LinkedIn's official API for guaranteed real-time posting.

Features:
- Direct API integration
- Guaranteed posting
- Real-time publication
- No browser automation needed
- Reliable and fast

#LinkedInAPI #DirectPosting #RealTime #Automation #Success"""
    
    print("")
    print("Content to post:")
    print("-" * 50)
    print(test_content)
    print("-" * 50)
    print("")
    
    # Post via API
    print("Posting via LinkedIn API...")
    success = post_to_linkedin_api(test_content, access_token)
    
    if success:
        print("🎉 API POSTING COMPLETED SUCCESSFULLY!")
        print("🔍 Check your LinkedIn feed to see the post!")
    else:
        print("❌ API posting failed")
    
    return success

def test_alternative_methods():
    """Test alternative posting methods if API fails"""
    print("Testing alternative posting methods...")
    
    # Method 1: Try with linkedin-api library
    try:
        from linkedin_api import Linkedin
        
        email = os.getenv('LINKEDIN_EMAIL')
        password = os.getenv('LINKEDIN_PASSWORD')
        
        if email and password:
            print("Trying linkedin-api library...")
            api = Linkedin(email, password)
            
            # Note: linkedin-api library doesn't support posting directly
            # This is just to test connection
            profile = api.get_profile()
            print(f"Connected as: {profile.get('firstName')} {profile.get('lastName')}")
            print("Note: linkedin-api library is read-only for posting")
            
    except Exception as e:
        print(f"linkedin-api library error: {e}")
    
    # Method 2: Try with selenium as fallback
    print("Trying Selenium as fallback...")
    try:
        from selenium import webdriver
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.chrome.options import Options
        import time
        
        # Setup Chrome
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        driver = webdriver.Chrome(options=chrome_options)
        
        # Navigate to LinkedIn
        driver.get("https://www.linkedin.com/login")
        
        # Login
        email_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "username"))
        )
        email_field.send_keys(os.getenv('LINKEDIN_EMAIL', ''))
        
        password_field = driver.find_element(By.ID, "password")
        password_field.send_keys(os.getenv('LINKEDIN_PASSWORD', ''))
        
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()
        
        # Wait for login and navigate to feed
        time.sleep(5)
        driver.get("https://www.linkedin.com/feed/")
        time.sleep(3)
        
        print("Selenium setup completed successfully!")
        print("You can now use the real-time posting script")
        
        driver.quit()
        
    except Exception as e:
        print(f"Selenium setup error: {e}")

def main():
    """Main function"""
    print("LinkedIn API Direct Posting")
    print("=" * 50)
    
    # Check if we have the required credentials
    email = os.getenv('LINKEDIN_EMAIL')
    password = os.getenv('LINKEDIN_PASSWORD')
    
    if not email or not password:
        print("ERROR: Missing LinkedIn credentials")
        print("Please add to your .env file:")
        print("LINKEDIN_EMAIL=your_email@example.com")
        print("LINKEDIN_PASSWORD=your_password")
        return
    
    # Try API posting first
    print("Attempting API posting...")
    success = test_api_posting()
    
    if not success:
        print("API posting failed. Testing alternative methods...")
        test_alternative_methods()
    
    print("")
    print("Testing completed!")

if __name__ == "__main__":
    main()
