import praw
from typing import List, Optional
import logging
from ..models.post import RedditPost

class RedditClient:
    """Client for interacting with Reddit API"""
    
    def __init__(self, client_id: str, client_secret: str, user_agent: str):
        self.logger = logging.getLogger(__name__)
        self.reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent
        )
        self.logger.info("Reddit client initialized successfully")
    
    def get_top_posts(self, subreddit: str, time_filter: str = 'day', 
                     limit: int = 20, min_score: int = 50) -> List[RedditPost]:
        """
        Get top posts from a subreddit with optional filtering
        
        Args:
            subreddit: Subreddit name
            time_filter: Time filter for posts (hour, day, week, month, year, all)
            limit: Maximum number of posts to fetch
            min_score: Minimum score threshold for posts
            
        Returns:
            List of RedditPost objects
        """
        try:
            posts = []
            subreddit_obj = self.reddit.subreddit(subreddit)
            
            self.logger.info(f"Fetching top posts from r/{subreddit}")
            
            for post in subreddit_obj.top(time_filter=time_filter, limit=limit):
                if post.score < min_score:
                    continue
                    
                posts.append(RedditPost(
                    title=post.title,
                    url=f"https://reddit.com{post.permalink}",
                    score=post.score,
                    num_comments=post.num_comments,
                    created_utc=post.created_utc,
                    selftext=post.selftext[:500] if post.selftext else ''
                ))
            
            self.logger.info(f"Fetched {len(posts)} posts from r/{subreddit}")
            return posts
            
        except Exception as e:
            self.logger.error(f"Error fetching Reddit posts: {e}")
            return []