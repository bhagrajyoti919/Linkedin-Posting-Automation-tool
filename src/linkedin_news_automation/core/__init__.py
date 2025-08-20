"""
Core functionality for LinkedIn News Automation.

This module contains the main business logic components:
- LinkedInClient: Handles LinkedIn API interactions
- RedditClient: Handles Reddit API interactions  
- ContentSelector: Analyzes and selects the best content to post
"""

from .linkedin_client import LinkedInClient
from .reddit_client import RedditClient
from .content_selector import ContentSelector

__all__ = [
    "LinkedInClient",
    "RedditClient",
    "ContentSelector"
]
