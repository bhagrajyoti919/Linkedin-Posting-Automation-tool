from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class RedditPost:
    """Data class representing a Reddit post"""
    title: str
    url: str
    score: int
    num_comments: int
    created_utc: float
    selftext: str
    engagement_score: float = 0.0
    final_score: float = 0.0
    
    def __post_init__(self):
        """Calculate engagement score after initialization"""
        self.engagement_score = self.score + (self.num_comments * 2)

@dataclass
class LinkedInPost:
    """Data class representing a LinkedIn post"""
    content: str
    reddit_post: Optional[RedditPost] = None
    posted_at: Optional[datetime] = None
    success: bool = False