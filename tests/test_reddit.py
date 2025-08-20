import unittest
from unittest.mock import Mock, patch
from src.linkedin_news_automation.core.reddit_client import RedditClient
from src.linkedin_news_automation.models.post import RedditPost

class TestRedditClient(unittest.TestCase):
    
    @patch('praw.Reddit')
    def test_get_top_posts(self, mock_reddit):
        # Mock Reddit response
        mock_post = Mock()
        mock_post.title = "Test Post"
        mock_post.permalink = "/r/test/comments/123"
        mock_post.score = 100
        mock_post.num_comments = 25
        mock_post.created_utc = 1234567890
        mock_post.selftext = "Test content"
        
        mock_subreddit = Mock()
        mock_subreddit.top.return_value = [mock_post]
        mock_reddit.return_value.subreddit.return_value = mock_subreddit
        
        # Test client
        client = RedditClient("test_id", "test_secret", "test_agent")
        client.reddit = mock_reddit.return_value
        
        posts = client.get_top_posts("test", min_score=50)
        
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0].title, "Test Post")
        self.assertEqual(posts[0].engagement_score, 150)  # 100 + (25 * 2)

if __name__ == '__main__':
    unittest.main()