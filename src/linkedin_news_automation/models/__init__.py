"""
Data models for LinkedIn News Automation.

This module contains the data structures used throughout the application:
- LinkedInPost: Represents a LinkedIn post with metadata
- RedditPost: Represents a Reddit post with metadata
"""

from .post import LinkedInPost, RedditPost

__all__ = [
    "LinkedInPost",
    "RedditPost"
]
