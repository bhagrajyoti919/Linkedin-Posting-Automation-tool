import logging
from ..core.reddit_client import RedditClient
from ..core.content_selector import ContentSelector
from ..utils.config_loader import ConfigLoader
from ..utils.helpers import generate_linkedin_content
from ..utils.logger import setup_logger

def test_content_selection():
    """Test content selection without posting to LinkedIn"""
    logger = setup_logger(__name__)
    
    try:
        config_loader = ConfigLoader()
        reddit_config = config_loader.get_reddit_config()
        automation_config = config_loader.get_automation_config()
        
        # Initialize clients
        reddit_client = RedditClient(**reddit_config)
        content_selector = ContentSelector()
        
        logger.info("Testing content selection...")
        
        # Fetch posts
        posts = reddit_client.get_top_posts(
            subreddit=automation_config['subreddit'],
            min_score=automation_config['minimum_score']
        )
        
        if not posts:
            logger.warning("No posts found")
            return
        
        # Select best post
        selected_post = content_selector.select_best_post(posts)
        if not selected_post:
            logger.warning("No post selected")
            return
        
        # Generate content
        linkedin_content = generate_linkedin_content(selected_post)
        
        # Display results
        print("\n" + "="*60)
        print("📊 CONTENT SELECTION TEST RESULTS")
        print("="*60)
        print(f"📰 Title: {selected_post.title}")
        print(f"🔗 URL: {selected_post.url}")
        print(f"👍 Score: {selected_post.score}")
        print(f"💬 Comments: {selected_post.num_comments}")
        print(f"📈 Engagement Score: {selected_post.engagement_score}")
        print(f"⭐ Final Score: {selected_post.final_score}")
        
        print("\n" + "="*60)
        print("📝 GENERATED LINKEDIN CONTENT")
        print("="*60)
        print(linkedin_content)
        
        print("\n" + "="*60)
        print("✅ Content selection test completed successfully!")
        
    except Exception as e:
        logger.error(f"Content test failed: {e}")
        raise

if __name__ == "__main__":
    test_content_selection()