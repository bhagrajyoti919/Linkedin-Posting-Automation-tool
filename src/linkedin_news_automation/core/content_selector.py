import time
from typing import List, Optional
import logging
from ..models.post import RedditPost

class ContentSelector:
    """Selects the most engaging content from Reddit posts"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.exciting_keywords = [
            'breakthrough', 'revolutionary', 'game-changing', 'major', 'significant',
            'announcement', 'launch', 'release', 'update', 'innovation', 'discovery',
            'partnership', 'acquisition', 'funding', 'investment', 'milestone',
            'gpt', 'openai', 'anthropic', 'google', 'microsoft', 'meta', 'apple',
            'ai', 'artificial intelligence', 'machine learning', 'deep learning',
            'startup', 'unicorn', 'billion', 'million'
        ]
    
    def select_best_post(self, posts: List[RedditPost], top_n: int = 10) -> Optional[RedditPost]:
        """
        Select the best post based on engagement and content quality
        
        Args:
            posts: List of RedditPost objects
            top_n: Number of top posts to consider
            
        Returns:
            Selected RedditPost or None if no suitable post found
        """
        if not posts:
            self.logger.warning("No posts provided for selection")
            return None
        
        # Sort by engagement score first
        posts.sort(key=lambda x: x.engagement_score, reverse=True)
        
        # Score top posts
        for post in posts[:top_n]:
            post.final_score = self._calculate_post_score(post)
        
        # Sort by final score and return the best
        posts.sort(key=lambda x: x.final_score, reverse=True)
        
        selected_post = posts[0]
        self.logger.info(f"Selected post: {selected_post.title} (score: {selected_post.final_score})")
        
        return selected_post
    
    def _calculate_post_score(self, post: RedditPost) -> float:
        """
        Calculate a final score for a post
        
        Args:
            post: RedditPost to score
            
        Returns:
            Final score
        """
        score = post.engagement_score
        
        # Bonus points for exciting keywords
        title_lower = post.title.lower()
        for keyword in self.exciting_keywords:
            if keyword in title_lower:
                score += 100
        
        # Bonus for recent posts (within last 12 hours)
        hours_old = (time.time() - post.created_utc) / 3600
        if hours_old < 12:
            score += 50
        
        return score