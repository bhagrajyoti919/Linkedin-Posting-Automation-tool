#!/usr/bin/env python3
"""
Basic functionality test for LinkedIn News Automation
Tests core components without requiring real API credentials
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

from linkedin_news_automation.models.post import RedditPost, LinkedInPost
from linkedin_news_automation.utils.helpers import generate_linkedin_content
from linkedin_news_automation.core.content_selector import ContentSelector
import json

def test_post_models():
    """Test the post data models"""
    print("🧪 Testing Post Models...")
    
    # Test RedditPost
    reddit_post = RedditPost(
        title="Test AI News: Breakthrough in Machine Learning",
        url="https://reddit.com/r/artificial/comments/test",
        score=150,
        num_comments=25,
        created_utc=1640995200.0,
        selftext="This is a test post about AI breakthroughs."
    )
    
    print(f"✅ RedditPost created: {reddit_post.title}")
    print(f"   Engagement Score: {reddit_post.engagement_score}")
    
    # Test LinkedInPost
    linkedin_post = LinkedInPost(
        content="🚀 Exciting AI news! [Test content]",
        reddit_post=reddit_post
    )
    
    print(f"✅ LinkedInPost created: {linkedin_post.content[:50]}...")
    
    return reddit_post, linkedin_post

def test_content_generation():
    """Test content generation functionality"""
    print("\n🧪 Testing Content Generation...")
    
    reddit_post = RedditPost(
        title="Revolutionary AI Algorithm Achieves 99% Accuracy",
        url="https://reddit.com/r/artificial/comments/revolutionary",
        score=500,
        num_comments=100,
        created_utc=1640995200.0,
        selftext="Scientists have developed a new AI algorithm that achieves unprecedented accuracy in image recognition tasks."
    )
    
    try:
        content = generate_linkedin_content(reddit_post)
        print("✅ Content generation successful!")
        print(f"📝 Generated content preview: {content[:100]}...")
        return True
    except Exception as e:
        print(f"❌ Content generation failed: {e}")
        return False

def test_content_selection():
    """Test content selection logic"""
    print("\n🧪 Testing Content Selection...")
    
    # Create sample posts
    posts = [
        RedditPost(
            title="AI Breakthrough 1",
            url="https://reddit.com/1",
            score=100,
            num_comments=20,
            created_utc=1640995200.0,
            selftext="First breakthrough"
        ),
        RedditPost(
            title="AI Breakthrough 2",
            url="https://reddit.com/2",
            score=200,
            num_comments=50,
            created_utc=1640995200.0,
            selftext="Second breakthrough"
        ),
        RedditPost(
            title="AI Breakthrough 3",
            url="https://reddit.com/3",
            score=50,
            num_comments=10,
            created_utc=1640995200.0,
            selftext="Third breakthrough"
        )
    ]
    
    try:
        selector = ContentSelector()
        best_post = selector.select_best_post(posts)
        
        if best_post:
            print("✅ Content selection successful!")
            print(f"🏆 Best post: {best_post.title} (Score: {best_post.final_score})")
            return True
        else:
            print("❌ No post selected")
            return False
    except Exception as e:
        print(f"❌ Content selection failed: {e}")
        return False

def test_json_files():
    """Test JSON file structure"""
    print("\n🧪 Testing JSON Files...")
    
    # Define paths relative to the project root
    project_root = os.path.dirname(os.path.dirname(__file__))
    posted_history_path = os.path.join(project_root, 'data', 'posted_history.json')
    automation_history_path = os.path.join(project_root, 'data', 'automation_history.json')

    # Test posted_history.json
    try:
        with open(posted_history_path, 'r') as f:
            posted_history = json.load(f)
        
        print("✅ posted_history.json is valid JSON")
        print(f"   Contains {len(posted_history['posts'])} posts")
        
    except Exception as e:
        print(f"❌ posted_history.json error: {e}")
        return False
    
    # Test automation_history.json
    try:
        with open(automation_history_path, 'r') as f:
            automation_history = json.load(f)
        
        print("✅ automation_history.json is valid JSON")
        print(f"   Contains {len(automation_history['automation_runs'])} runs")
        
        return True
    except Exception as e:
        print(f"❌ automation_history.json error: {e}")
        return False

def main():
    """Run all basic tests"""
    print("🚀 LinkedIn News Automation - Basic Functionality Test")
    print("=" * 60)
    
    tests = [
        ("Post Models", test_post_models),
        ("Content Generation", test_content_generation),
        ("Content Selection", test_content_selection),
        ("JSON Files", test_json_files)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {e}")
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Basic functionality is working.")
        return True
    else:
        print("⚠️  Some tests failed. Check the output above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
